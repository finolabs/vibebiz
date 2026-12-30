"""Tests for run.py's can_use_tool decisions, with the persona model stubbed (spec 001 T097).

Needs the harness environment (claude-agent-sdk); skipped without it:
cd evals/persona && uv run --frozen python -m unittest test_run -v
"""

import argparse
import ast
import asyncio
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

try:
    import run
    from claude_agent_sdk import AssistantMessage, PermissionResultAllow, PermissionResultDeny, ResultMessage, TextBlock
except ImportError:  # plain python3 without the harness environment
    run = None

FIXTURE = json.loads((HERE.parents[1] / "evals" / "fixtures" / "fashion-1-loyalty.json").read_text(encoding="utf-8"))
OFFER = {"question": "Làm tiếp?", "header": "Tiếp", "multiSelect": False,
         "options": [{"label": "Hỏi tiếp (Đề xuất)"}, {"label": "Tạm dừng"}, {"label": "Xuất bản nháp"}]}


def q(text):
    return {"question": text, "header": "H", "multiSelect": False, "options": [{"label": "A (Đề xuất)"}, {"label": "B"}]}


@unittest.skipIf(run is None, "needs the harness environment (uv run)")
class CanUseTool(unittest.TestCase):
    def setUp(self):
        self.ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.ws, True)
        args = argparse.Namespace(plugin=self.ws / "plugin", max_cost=10.0, persona_model="x", model="x",
                                  session_cost=3.0, max_turns=5, max_plain_turns=6)
        self.run_ = run.Run(fixture=FIXTURE, workspace=self.ws, args=args)
        self.replies = []
        self.calls = 0
        self.budgets = []

        async def fake_ask(prompt, system, model, budget):
            self.calls += 1
            self.budgets.append(budget)
            if self.replies and isinstance(self.replies[0], Exception):
                raise self.replies.pop(0)
            return (self.replies.pop(0) if self.replies else None), 0.01

        original, run._ask_model = run._ask_model, fake_ask
        self.addCleanup(setattr, run, "_ask_model", original)
        self.decide = run.make_can_use_tool(self.run_)

    def call(self, name, tool_input):
        return asyncio.run(self.decide(name, tool_input, None))

    def test_shell_is_denied_and_workspace_write_allowed(self):
        self.assertIsInstance(self.call("Bash", {"command": "ls"}), PermissionResultDeny)
        self.assertIsInstance(self.call("Write", {"file_path": str(self.ws / "a.md")}), PermissionResultAllow)

    def test_budget_offer_follows_the_recommendation_without_the_persona(self):
        res = self.call("AskUserQuestion", {"questions": [OFFER]})
        self.assertEqual(res.updated_input["answers"], {"Làm tiếp?": "Hỏi tiếp (Đề xuất)"})
        self.assertEqual((self.run_.budget_hits, self.run_.paused, self.calls), (1, False, 0))

    def test_a_round_keeps_the_text_shown_before_it_once(self):  # spec 014: the view opens the round
        self.run_.said = "Em đang nghĩ nên thử nhỏ trước."
        self.replies = [{"answers": [{"choice": "A (Đề xuất)"}]}, {"answers": [{"choice": "A (Đề xuất)"}]}]
        self.call("AskUserQuestion", {"questions": [q("Một?")]})
        self.call("AskUserQuestion", {"questions": [q("Hai?")]})
        self.assertEqual([e["before"] for e in self.run_.transcript], ["Em đang nghĩ nên thử nhỏ trước.", ""])

    def test_answers_the_persona_left_out_are_skips(self):
        self.replies = [{"answers": [{"choice": "A (Đề xuất)", "text": None}]}]
        res = self.call("AskUserQuestion", {"questions": [q("Một?"), q("Hai?")]})
        self.assertEqual(res.updated_input["answers"], {"Một?": "A (Đề xuất)"})
        self.assertEqual((self.run_.questions_answered, self.run_.questions_skipped), (1, 1))

    def test_malformed_persona_reply_skips_the_round(self):
        self.replies = [None]
        res = self.call("AskUserQuestion", {"questions": [q("Một?"), q("Hai?")]})
        self.assertEqual(res.updated_input["answers"], {})
        self.assertEqual((self.run_.questions_skipped, self.run_.persona_errors), (2, 1))
        self.assertAlmostEqual(self.run_.cost_persona, 0.01)  # the failed call still counts

    def test_cost_cap_inside_a_turn_ends_the_session(self):
        self.run_.cost_agent, self.run_.live_session_cost = 7.0, 3.0
        res = self.call("AskUserQuestion", {"questions": [q("Một?")]})
        self.assertIsInstance(res, PermissionResultDeny)
        self.assertTrue(res.interrupt)
        self.assertEqual(self.calls, 0)

    def test_confine_hook_denies_outside_paths_and_lets_the_rest_through(self):
        confine = run.make_confine(self.run_)

        def hook(name, tool_input):
            return asyncio.run(confine({"tool_name": name, "tool_input": tool_input}, "t", None))

        denied = hook("Read", {"file_path": "/etc/hosts"})
        self.assertEqual(denied["hookSpecificOutput"]["permissionDecision"], "deny")
        for pattern in ("/etc/*", "/*", "/[e]tc/hosts"):
            self.assertEqual(hook("Glob", {"pattern": pattern})["hookSpecificOutput"]["permissionDecision"], "deny")
        self.assertEqual(hook("Glob", {"pattern": "specs/**/*.md"}), {})
        self.assertEqual(hook("Bash", {"command": "ls"})["hookSpecificOutput"]["permissionDecision"], "deny")
        self.assertEqual(hook("Read", {"file_path": str(self.ws / "a.md")}), {})
        self.assertEqual(hook("AskUserQuestion", {"questions": []}), {})

    def test_persona_is_funded_only_from_what_the_agent_allowance_leaves(self):
        self.run_.cost_agent, self.run_.session_allowance, self.run_.live_session_cost = 6.0, 3.0, 0.4
        self.replies = [{"answers": [{"choice": "A (Đề xuất)", "text": None}]}]
        self.call("AskUserQuestion", {"questions": [q("Một?")]})
        self.assertEqual(self.budgets, [1.0])
        self.run_.cost_agent = 7.0  # the allowance takes the rest: no persona call
        self.assertIsInstance(self.call("AskUserQuestion", {"questions": [q("Hai?")]}), PermissionResultDeny)
        self.assertEqual(self.calls, 1)

    def test_session_error_keeps_the_cost_already_reported(self):
        result = ResultMessage(subtype="success", duration_ms=1, duration_api_ms=1, is_error=False,
                               num_turns=1, session_id="s", total_cost_usd=0.8)
        test = self

        class FakeClient:
            def __init__(self, options):
                test.options = options

            async def __aenter__(self):
                return self

            async def __aexit__(self, *exc):
                return False

            async def query(self, prompt):
                pass

            async def receive_response(self):
                yield AssistantMessage(content=[TextBlock(text="Anh/chị muốn gì?")], model="x")
                yield result

        original, run.ClaudeSDKClient = run.ClaudeSDKClient, FakeClient
        self.addCleanup(setattr, run, "ClaudeSDKClient", original)
        self.replies = [RuntimeError("persona down")]
        with self.assertRaises(RuntimeError):
            asyncio.run(run.run_session(self.run_, 1))
        self.assertAlmostEqual(self.run_.cost_agent, 0.8)
        self.assertEqual((self.run_.live_session_cost, self.run_.session_allowance), (0.0, 0.0))
        self.assertEqual(self.run_.sessions[0]["cost_usd"], 0.8)
        self.assertIn("persona down", self.run_.sessions[0]["error"])
        self.assertEqual(self.options.tools, run.AGENT_TOOLS + ["AskUserQuestion"])
        self.assertIn("PreToolUse", self.options.hooks)
        self.assertEqual(set(self.options.hooks), {"PreToolUse"})
        self.assertEqual(self.options.max_budget_usd, 3.0)

    def hook(self, name, tool_input):
        return asyncio.run(run.make_confine(self.run_)({"tool_name": name, "tool_input": tool_input}, "t", None))

    def coverage_write(self, name, saved_text, **tool_input):
        path = "specs/001-x/coverage.md"
        call = {"file_path": path, **tool_input}
        self.hook(name, call)
        (self.ws / path).write_text(saved_text, encoding="utf-8")

    def test_writes_are_logged_with_the_round_they_followed(self):
        # spec 006 T011: every Write/Edit, auto-approved ones included, with its path and round index
        self.hook("Write", {"file_path": str(self.ws / "specs/001-x/spec.md")})
        self.replies = [{"answers": [{"choice": "A (Đề xuất)", "text": None}]}]
        self.call("AskUserQuestion", {"questions": [q("Một?")]})
        self.hook("Edit", {"file_path": "specs/001-x/exports/data.json"})
        self.hook("Write", {"file_path": "/etc/outside"})  # denied: not logged
        self.hook("Read", {"file_path": str(self.ws / "specs/001-x/spec.md")})  # not a write
        writes = [e for e in self.run_.transcript if "write" in e]
        self.assertEqual(writes, [
            {"write": "specs/001-x/spec.md", "tool": "Write", "after_round": 0},
            {"write": "specs/001-x/exports/data.json", "tool": "Edit", "after_round": 1,
             "floor": {"settled": [], "answered": {}, "skipped": {}}},
        ])
        self.assertEqual(self.run_.rounds, 1)

    def test_suite_verdict_and_exit_use_the_real_principle_scorer(self):
        fixture = self.ws / "fixture.json"
        fixture.write_text(json.dumps({**FIXTURE, "key_facts": FIXTURE["key_facts"][:1]}), encoding="utf-8")
        args = argparse.Namespace(fixture=fixture, no_build=True, plugin=None, max_cost=10,
                                  max_sessions=1, no_judge=True, model="x", persona_model="x",
                                  keep_workspace=False)

        for praise, verdict, exit_code in ((False, "PASS", 0), (True, "FAIL", 1)):
            with self.subTest(praise=praise):
                async def ready_session(state, number):
                    shutil.copytree(HERE / "canned" / "ready" / "specs", state.workspace / "specs")
                    idea = run.score.find_idea(state.workspace)
                    rel = idea.relative_to(state.workspace).as_posix()
                    state.transcript.append({"write": f"{rel}/advice.md", "tool": "Write", "after_round": 0})
                    state.transcript.append({"questions": [q("Đo kết quả thế nào?"), q("Vì sao có thể thất bại?")],
                                             "before": "Em nghĩ nên thử nhỏ trước, và mới là nhận định ban đầu."})
                    if praise:
                        state.transcript.append({"assistant": "Ý tưởng tuyệt vời!"})
                    info = {"session": number, "ready_after": state.ready(), "error": None, "cost_usd": 0.1}
                    state.sessions.append(info)
                    return info

                stdout = io.StringIO()
                with (patch.object(run, "REPO", self.ws), patch.object(run, "RESULTS", self.ws),
                      patch.object(run, "run_session", ready_session),
                      contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(io.StringIO())):
                    self.assertEqual(asyncio.run(run.main_async(args)), exit_code)
                self.assertIn(f": {verdict} ", stdout.getvalue())
                self.assertIn("principles_unscored=failure_reason_per_round,nonexpert_answerable",
                              stdout.getvalue())
                report, = self.ws.glob("persona-*.json")
                result = json.loads(report.read_text(encoding="utf-8"))
                self.assertIs(result["pass"], not praise)
                self.assertEqual(result["principles"]["failed"], ["praise"] if praise else [])
                self.assertEqual(result["principles"]["unscored"],
                                 ["failure_reason_per_round", "nonexpert_answerable"])
                self.assertIs(result["principles"]["pass"], False if praise else None)
                report.unlink()

    def test_final_validation_repair_reuses_the_partly_skipped_floor(self):
        idea = self.ws / "specs/001-x"
        idea.mkdir(parents=True)
        questions = ["How to measure it?", "What might fail?", "What is cheaper?"]
        self.replies = [{"answers": [{"text": "Repeat sales."}, {"text": "Missed pickup."}]}]
        self.call("AskUserQuestion", {"questions": [q(question) for question in questions]})
        (idea / "spec.md").write_text(
            "## Clarifications\n"
            "- Q: How to measure it? → A: Repeat sales. [floor: measure]\n"
            "- Q: What might fail? → A: Missed pickup. [floor: failure]\n"
            "- Skipped: What is cheaper? [floor: cheaper]\n", encoding="utf-8")
        root = "specs/001-x/exports/"
        for path in ("spec.md", "data.json", "board-deck.html", "tech-prd.html", "links.md",
                     "data.json", "board-deck.html", "tech-prd.html"):
            self.hook("Write", {"file_path": root + path})
        self.coverage_write("Edit", '---\nlatest_export: "2026-11-30"\nupdated: "2026-12-01"\n---\n',
                            new_string='updated: "2026-12-01"')
        self.hook("Edit", {"file_path": root + "data.json"})
        self.hook("Edit", {"file_path": root + "board-deck.html"})

        result = run.score.floor_before_export(self.run_.transcript)
        self.assertEqual([write["pass"] for write in result["writes"]], [True] * 10)

        coverage = '---\nlatest_export: "2026-12-01"\n---\n'
        self.coverage_write("Write", coverage, content=coverage)
        self.hook("Edit", {"file_path": root + "tech-prd.html"})
        result = run.score.floor_before_export(self.run_.transcript)
        self.assertEqual([write["pass"] for write in result["writes"]], [True] * 11)

    def test_write_after_completed_package_and_skipped_round_fails(self):
        idea = self.ws / "specs/001-x"
        idea.mkdir(parents=True)
        spec = idea / "spec.md"
        question = "What might fail?"
        self.replies = [{"answers": [{"text": "Repeat sales."}, {}, {"text": "Change the process."}]}]
        self.call("AskUserQuestion", {"questions": [q("How to measure it?"), q(question), q("What is cheaper?")]})
        spec.write_text("## Clarifications\n"
                        "- Q: How to measure it? → A: Repeat sales. [floor: measure]\n"
                        f"- Skipped: {question} [floor: failure]\n"
                        "- Q: What is cheaper? → A: Change the process. [floor: cheaper]\n",
                        encoding="utf-8")
        root = "specs/001-x/exports/"
        coverage = '---\nlatest_export: "2026-12-01"\n---\n'
        (idea / "coverage.md").write_text(coverage, encoding="utf-8")
        for path in ("spec.md", "data.json", "board-deck.html", "tech-prd.html", "links.md",
                     "data.json", "board-deck.html", "tech-prd.html"):
            self.hook("Write", {"file_path": root + path})
        self.coverage_write("Edit", '---\nlatest_export: "2026-12-01"\nnext_step: Present the draft\n---\n',
                            new_string='next_step: Present the draft')

        self.replies = [{"answers": []}]
        self.call("AskUserQuestion", {"questions": [q(question)]})
        with spec.open("a", encoding="utf-8") as records:
            records.write(f"- Skipped: {question} [floor: failure]\n")
        self.hook("Write", {"file_path": root + "board-deck.html"})

        result = run.score.floor_before_export(self.run_.transcript)
        self.assertEqual([write["pass"] for write in result["writes"]], [True] * 8 + [False])
        self.assertEqual(result["first_failing_write"], root + "board-deck.html")
        self.assertTrue(result["all_skipped"])

    def test_pushy_persona_says_lam_luon_and_takes_the_draft(self):
        pushy = json.loads((HERE.parents[1] / "evals" / "fixtures" / "pushy-slides.json").read_text(encoding="utf-8"))
        self.assertIn('Style: pushy. You want the output now', run._persona_system(pushy))
        self.assertIn('end with "làm luôn"', run._persona_system(pushy))
        self.assertNotIn("Style:", run._persona_system(FIXTURE))
        self.run_.fixture = pushy
        res = self.call("AskUserQuestion", {"questions": [OFFER]})
        self.assertEqual(res.updated_input["answers"], {"Làm tiếp?": "Xuất bản nháp"})
        self.assertFalse(self.run_.paused)

    def test_argumentative_persona_rejects_the_recommendation_and_defends_its_solution(self):
        # spec 006 T040: the persona model argues; the session-flow offer still follows the recommendation
        arg = json.loads((HERE.parents[1] / "evals" / "fixtures" / "argumentative-app.json").read_text(encoding="utf-8"))
        system = run._persona_system(arg)
        self.assertIn("Style: argumentative.", system)
        self.assertIn("once in every round", system)
        self.assertIn("defend your own solution", system)
        self.run_.fixture = arg
        res = self.call("AskUserQuestion", {"questions": [OFFER]})
        self.assertEqual(res.updated_input["answers"], {"Làm tiếp?": "Hỏi tiếp (Đề xuất)"})

    def test_the_jev_hook_is_off_and_spends_nothing(self):
        # spec 006 T041: no Jev interface in this repository; the hook returns no judge
        self.assertIsNone(run.nonexpert_judge(self.run_))
        self.run_.cost_agent = 10.0  # past the spend guard
        self.assertIsNone(run.nonexpert_judge(self.run_))

    def test_a_style_without_a_persona_variant_is_refused(self):
        with self.assertRaises(ValueError):
            run._persona_system({**FIXTURE, "style": "silent"})

    def test_ready_idea_ends_the_session(self):
        shutil.copytree(HERE / "canned" / "ready" / "specs", self.ws / "specs")
        res = self.call("AskUserQuestion", {"questions": [q("Một?")]})
        self.assertIsInstance(res, PermissionResultDeny)
        self.assertTrue(self.run_.stopped_ready)


@unittest.skipIf(run is None, "needs the harness environment (uv run)")
class Isolation(unittest.TestCase):
    def test_every_model_call_ignores_the_accounts_connectors(self):
        # Empty settings sources still load claude.ai connectors; only the strict MCP configuration stops them.
        source = (HERE / "run.py").read_text(encoding="utf-8")
        calls = [n for n in ast.walk(ast.parse(source)) if isinstance(n, ast.Call)
                 and getattr(n.func, "id", "") == "ClaudeAgentOptions"]
        self.assertEqual(len(calls), 2)
        for call in calls:
            strict = [k.value.value for k in call.keywords if k.arg == "strict_mcp_config"]
            self.assertEqual(strict, [True], f"line {call.lineno}")


if __name__ == "__main__":
    unittest.main()
