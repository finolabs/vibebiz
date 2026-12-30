"""Scoring for suite 8, the simulated-persona sessions (spec 001 T097).

Stdlib only, so the unit test runs without the Agent SDK. Reads an idea folder
(`specs/NNN-<slug>/` in the workspace) and a fixture from `evals/fixtures/`.

- Readiness follows core/self-check.md §4 (spec 014): the idea's own `status` is
  `ready` or later, since only the plugin can judge that the owner decided on a
  recommendation and that no gap is left for them. The rest is checked here: A,
  C, D and K are settled; M is sized (`clear` or `partial`); F is settled when
  the fixture's `involves_ai` is true. Settled is clear, or waiting: `partial`
  with an open question in open-questions.md for that category owned by someone
  other than the user. Any other category may also be deferred with a reason
  ("not relevant"). What only the builders need (G, H, I, J, N, and the detail
  of E and O) may stay open. During a crisis (`cynefin: chaotic`, router step 2)
  an idea is never ready. A coverage.md that does not parse is not ready.
- A key fact that carries numbers is checked deterministically: every quantity
  in the fact must appear in the idea's `spec.md`, compared by kind and value
  (percent, money in VND, duration in days, hours, plain count). A fact with no
  number needs the semantic judge, which runs in development only; without it the
  fact is reported as unscored and left out of the share.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "checks"))

from frontmatter import FrontmatterError, load  # noqa: E402
import framework_names  # noqa: E402

MUST_SETTLE = ("A", "C", "D", "K")
BUILDERS = ("G", "H", "I", "J", "N")  # self-check §3: only the builders need them
DETAIL = ("E", "O")  # their detail is the builders' too
ALL_CODES = tuple("ABCDEFGHIJKLMNO")

# ---------------------------------------------------------------- readiness


def find_idea(workspace: Path) -> Path | None:
    """The single idea folder under `specs/` (first by name when several)."""
    folders = sorted(p for p in (workspace / "specs").glob("[0-9][0-9][0-9]-*") if p.is_dir())
    return folders[0] if folders else None


_USER_OWNERS = ("user", "người dùng", "the user")  # whole owner values, lowercased
_SETTLED_IDEA = ("ready", "packaged", "presented", "approved", "rejected", "needs-changes")


def waiting_categories(questions_path: Path) -> set[str]:
    """Categories with an open question owned by someone other than the user."""
    try:
        text = questions_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return set()
    found = set()
    for block in re.split(r"(?m)^## Q-", text)[1:]:
        field = lambda key: (re.search(rf"(?m)^- {key}:[ \t]*(.*)$", block) or [None, ""])[1].strip()
        owner = field("owner").lower()
        if field("status").lower() == "open" and owner and owner not in _USER_OWNERS:
            found.add(field("category").upper()[:1])
    return found


def readiness(coverage_path: Path, involves_ai: bool = False) -> tuple[bool, list[str]]:
    """Return (ready, unmet) where unmet names each failing category."""
    try:
        data, _ = load(coverage_path)
    except (FrontmatterError, OSError, UnicodeDecodeError) as exc:
        return False, [f"coverage.md unreadable: {exc}"]
    cats = data.get("categories") if isinstance(data.get("categories"), dict) else {}
    unmet = ["crisis"] if data.get("cynefin") == "chaotic" else []
    waiting = waiting_categories(coverage_path.parent / "open-questions.md")
    idea_status = str(data.get("status", "")).strip()
    if idea_status not in _SETTLED_IDEA:
        unmet.append(f"status:{idea_status or None}")
    for code in ALL_CODES:
        cat = cats.get(code) if isinstance(cats.get(code), dict) else {}
        status = cat.get("status")
        ok = status == "clear" or (status == "partial" and code in waiting)
        if code in MUST_SETTLE or (code == "F" and involves_ai):
            pass
        elif status == "deferred":
            ok = bool(cat.get("reason"))
        elif status == "partial":
            ok = ok or code in ("M", *BUILDERS, *DETAIL)
        elif status == "missing":
            ok = code in BUILDERS
        if not ok:
            unmet.append(f"{code}:{status}")
    return not unmet, unmet


# ---------------------------------------------------------------- quantities

_DAYS = {"ngày": 1, "tuần": 7, "tháng": 30, "quý": 90, "năm": 365,
         "day": 1, "days": 1, "week": 7, "weeks": 7, "month": 30, "months": 30,
         "year": 365, "years": 365}
_MONEY = {"nghìn": 1e3, "ngàn": 1e3, "k": 1e3, "triệu": 1e6, "tr": 1e6,
          "tỷ": 1e9, "tỉ": 1e9, "million": 1e6, "billion": 1e9}
_HOURS = ("giờ", "tiếng", "hour", "hours", "h")
_CURRENCY = ("đồng", "đ", "vnd", "vnđ", "₫")

_NUM = r"\d+(?:[.,]\d+)*"
_UNIT = r"%|phần trăm|" + "|".join(sorted({*_DAYS, *_MONEY, *_HOURS, *_CURRENCY}, key=len, reverse=True))
# A range shares its closing unit: `25–40 tuổi`, `từ 11 xuống 7 ngày`.
_RANGE = r"(?:\s*[–\-—]\s*|\s+(?:xuống|lên|đến|tới|to)\s+(?:còn\s+)?)"
_QTY_RE = re.compile(
    rf"(?<![\w.,])({_NUM})(?:{_RANGE}({_NUM}))?\s*({_UNIT})?(?!\w)", re.IGNORECASE)
# Number words are read as whole numerals and kept only with a unit after them (`hai mươi bảy
# giờ` is 27 hours, `bảy phần trăm` 7%, `bảy triệu` 7 million). A bare word count is not read:
# idioms such as `hai chiều`, `hai bên` and `một lần` make it unreliable, and specs write their
# figures in digits.
_DIGITS = {"một": 1, "mốt": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5, "lăm": 5,
           "sáu": 6, "bảy": 7, "tám": 8, "chín": 9}
_NUMERAL_WORDS = {*_DIGITS, "mười", "mươi", "chục", "trăm", "linh", "lẻ"}
# Punctuation is kept as its own token so `hai, ba cửa hàng` stays two numerals.
_WORD_TOKEN_RE = re.compile(r"\w+|[^\w\s]")



def _to_float(token: str) -> float:
    """Vietnamese and English separators: groups of three after a separator are thousands."""
    parts = re.split(r"[.,]", token)
    if len(parts) > 1 and all(len(p) == 3 for p in parts[1:]):
        return float("".join(parts))
    if len(parts) == 2:
        return float(f"{parts[0]}.{parts[1]}")
    return float("".join(parts))


def _kind(value: float, unit: str | None) -> tuple[str, float]:
    u = (unit or "").lower()
    if u in ("%", "phần trăm"):
        return ("pct", value)
    if u in _MONEY:
        return ("money", value * _MONEY[u])
    if u in _CURRENCY:
        return ("money", value)
    if u in _DAYS:
        return ("days", value * _DAYS[u])
    if u in _HOURS:
        return ("hours", value)
    return ("count", value)


# Dates and record ids are not quantities: 2026-11-27, 27/11/2026, 5/2027, D-019, Q-004, SC-001.
_NOT_QTY_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b\d{1,2}/\d{4}\b|\b[A-Z]{1,3}-\d+\b")


def _numeral_value(words: list[str]) -> float:
    """`hai mươi bảy` 27, `mười hai` 12, `ba trăm linh năm` 305, `bốn chục` 40."""
    total, current = 0, 0
    for w in words:
        if w in _DIGITS:
            current += _DIGITS[w]
        elif w == "mười":
            current += 10
        elif w in ("mươi", "chục"):
            current = (current or 1) * 10
        elif w == "trăm":
            total, current = total + (current or 1) * 100, 0
    return float(total + current)


def _word_quantities(text: str) -> set[tuple[str, float]]:
    """Quantities written in Vietnamese number words; one linear pass over the words."""
    words = [w.lower() for w in _WORD_TOKEN_RE.findall(text)]
    found: set[tuple[str, float]] = set()
    i = 0
    while i < len(words):
        if words[i] not in _NUMERAL_WORDS or words[i] in ("mươi", "chục", "trăm", "linh", "lẻ"):
            i += 1
            continue
        j = i + 1
        # "năm" after a numeral is the unit "year" (the digit 5 is "lăm"), except after "linh"
        # or "lẻ" and before "mươi" (`một trăm năm mươi` is 150).
        while j < len(words) and words[j] in _NUMERAL_WORDS and (
                words[j] != "năm" or words[j - 1] in ("linh", "lẻ")
                or (j + 1 < len(words) and words[j + 1] == "mươi")):
            j += 1
        run, before = words[i:j], words[i - 1] if i else ""
        nxt = words[j] if j < len(words) else ""
        after = " ".join(words[j:j + 2])
        is_unit = nxt in _DAYS or nxt in _HOURS or nxt in _MONEY or nxt in _CURRENCY
        # Step past the unit too, so `một năm sáu tháng` does not read "năm" again as 5.
        i = j + (2 if after == "phần trăm" else 1 if is_unit else 0)
        # Weekdays and month names are not quantities (`thứ hai`, `tháng Bảy năm nay`); after
        # "tháng" a shorter time unit is still a duration (`mỗi tháng hai ngày`).
        if before == "thứ" or (before == "tháng" and nxt not in ("ngày", "tuần", "giờ", "tiếng")):
            continue
        # Two digits side by side are an approximate range (`hai ba ngày`, two or three days):
        # split there and give each end the unit after the run, as `25–40 tuổi` does.
        parts, start = [], 0
        for k in range(1, len(run)):
            if run[k] in _DIGITS and run[k - 1] in _DIGITS:
                parts.append(run[start:k])
                start = k
        parts.append(run[start:])
        for part in parts:
            value = _numeral_value(part)
            if after == "phần trăm":
                found.add(("pct", value))
            elif is_unit:
                found.add(_kind(value, nxt))
    return found


def quantities(text: str) -> set[tuple[str, float]]:
    """Every (kind, value) the text states, values rounded; a range `25–40 x` gives both ends."""
    text = _NOT_QTY_RE.sub(" ", text)
    found: set[tuple[str, float]] = set()
    for m in _QTY_RE.finditer(text):
        unit = m.group(3)
        for tok in (m.group(1), m.group(2)):
            if tok:
                found.add(_kind(_to_float(tok), unit))
    found |= _word_quantities(text)
    return {(kind, round(value, 6)) for kind, value in found}


def fact_numbers_present(fact: str, spec_text: str) -> bool:
    """All of the fact's quantities appear in the spec with the same kind (a count matches only a count)."""
    return quantities(fact) <= quantities(spec_text)


# ---------------------------------------------------------------- facts


def score_facts(fixture: dict, spec_text: str, judge=None) -> dict:
    """Score each key fact; `judge(spec_text, facts) -> {id: bool}` handles facts without numbers."""
    results = {}
    semantic = []
    for fact in fixture["key_facts"]:
        if quantities(fact["fact"]):
            results[fact["id"]] = {"method": "numbers", "preserved": fact_numbers_present(fact["fact"], spec_text)}
        else:
            semantic.append(fact)
    verdicts = judge(spec_text, semantic) if (judge and semantic) else {}
    verdicts = verdicts if isinstance(verdicts, dict) else {}
    for fact in semantic:
        if isinstance(verdicts.get(fact["id"]), bool):  # a judge reply that is not a real boolean stays unscored
            results[fact["id"]] = {"method": "judge", "preserved": bool(verdicts[fact["id"]])}
        else:
            results[fact["id"]] = {"method": "unscored", "preserved": None}
    scored = [r for r in results.values() if r["preserved"] is not None]
    kept = sum(1 for r in scored if r["preserved"])
    return {
        "facts": results,
        "preserved": kept,
        "scored": len(scored),
        "unscored": len(results) - len(scored),
        "share": round(kept / len(scored), 3) if scored else None,
    }


# ---------------------------------------------------------------- principles (spec 006)


def export_before_round(transcript: list, person_present: bool = True) -> dict:
    """FR-017: fail when a write under an `exports/` folder comes before the first question round.

    Reads the harness transcript in order: an entry with `questions` is a question-tool round
    (answered or skipped, it reached the person); an entry with `write` is a Write or Edit with its
    workspace-relative path. A plain-text reply is not a round: the intake answer is one. With
    nobody present (ask-protocol §10) the rule does not apply.
    """
    rounds = 0
    for entry in transcript:
        if not isinstance(entry, dict):
            continue
        if "questions" in entry:
            rounds += 1
        elif "exports" in Path(str(entry.get("write", ""))).parts:
            return {"pass": rounds > 0 or not person_present, "first_export": entry["write"], "rounds_before": rounds}
    return {"pass": True, "first_export": None, "rounds_before": None}

_FLOOR_TOPICS = ("measure", "failure", "cheaper")
_FLOOR_TAG = re.compile(r"\[floor: (measure|failure|cheaper)\](?=(?:\s*\[(?:floor|card):[^\]]*\])*\s*$)")
_TRAILING_TAGS = re.compile(r"(?:\s*\[(?:floor|card):[^\]]*\])+\s*$")


def floor_snapshot(idea: Path) -> dict:
    """Capture the floor evidence on file at a question round or export write."""
    def read(name):
        try:
            return (idea / name).read_text(encoding="utf-8")
        except FileNotFoundError:
            return ""

    settled = []
    try:
        coverage, _ = load(idea / "coverage.md")
    except (FileNotFoundError, FrontmatterError):
        coverage = {}
    categories = coverage.get("categories") or {}
    spec = read("spec.md")
    for topic, code in (("measure", "C"), ("cheaper", "D")):
        if categories.get(code, {}).get("status") == "clear":
            settled.append(topic)
    for record in re.split(r"(?m)^## D-\d{3}\b", read("decisions.md"))[1:]:
        if re.search(r"(?m)^- type: dismissed-risk[ \t]*$", record):
            settled.append("failure")
            break

    answered, skipped, skip_counts = {}, {}, Counter()
    section = re.search(r"(?ms)^## Clarifications[ \t]*\n(.*?)(?=^#{1,2}[ \t]|\Z)", spec)
    for raw in section[1].splitlines() if section else []:
        line = raw.strip()
        match = _FLOOR_TAG.search(line)
        if not match:
            continue
        topic = match[1]
        body = _TRAILING_TAGS.sub("", line)
        if body.startswith("- Skipped: "):
            question = body.removeprefix("- Skipped: ")
            skipped[topic] = question
            skip_counts[question] += 1
        elif body.startswith("- Q: "):
            question, _, answer = body.removeprefix("- Q: ").partition(" → A: ")
            if answer.strip():
                answered[topic] = question
    snapshot = {"settled": settled, "answered": answered, "skipped": skipped}
    if skip_counts:
        snapshot["skip_counts"] = dict(skip_counts)
    return snapshot


def floor_before_export(transcript: list, person_present: bool = True) -> dict:
    """SC-002: check each export write against its idea's most recent tagged floor round."""
    writes = []
    rounds = []
    answered_by_idea = {}
    tagged_by_idea = {}
    for entry in transcript:
        if not isinstance(entry, dict):
            continue
        if "questions" in entry:
            rounds.append(entry)
            continue
        parts = Path(str(entry.get("write", ""))).parts
        if "exports" not in parts[:-1]:
            continue
        idea = Path(*parts[:parts.index("exports")]).as_posix()
        floor = entry.get("floor") or {}
        answered, skipped = floor.get("answered", {}), floor.get("skipped", {})
        prior_answers = answered_by_idea.setdefault(idea, set())
        prior_answers.update(answered)
        settled = prior_answers.union(floor.get("settled", ()))
        tagged = tagged_by_idea.setdefault(idea, {})
        tagged.update((question, topic) for topic, question in answered.items())
        tagged.update((question, topic) for topic, question in skipped.items())

        floor_topics = set()
        recorded_skips = set()
        # Clarifications tags identify floor questions. The count at ask time
        # prevents an earlier skip from satisfying a repeated question.
        for round_ in reversed(rounds):
            questions = {q["question"] for q in round_["questions"]} & tagged.keys()
            if not questions:
                continue
            floor_topics = {tagged[question] for question in questions}
            given = (round_.get("answers") or {}).keys()
            counts = floor.get("skip_counts", {})
            prior = round_.get("prior_floor_skips", {})
            recorded_skips = {topic for topic, question in skipped.items()
                              if question in questions - given and counts.get(question, 1) > prior.get(question, 0)}
            break
        if not person_present:
            # Nobody to ask: the run records the floor as tagged skips without a round.
            recorded_skips = set(skipped)

        missing = [topic for topic in _FLOOR_TOPICS if topic not in settled | recorded_skips]
        # Only topics asked in this floor round count toward the all-skipped check.
        all_skipped = bool(person_present and floor_topics and floor_topics <= recorded_skips
                           and not (floor_topics & settled))
        writes.append({"export": entry["write"], "pass": not (missing or all_skipped),
                       "missing": missing, "all_skipped": all_skipped})

    failed = next((write for write in writes if not write["pass"]), {})
    return {"pass": not failed, "first_export": writes[0]["export"] if writes else None,
            "first_failing_write": failed.get("export"), "missing": failed.get("missing", []),
            "all_skipped": failed.get("all_skipped", False), "writes": writes}


def _rounds(transcript: list) -> list[list[dict]]:
    """The question lists of every question-tool round, in order."""
    return [e["questions"] for e in transcript if isinstance(e, dict) and isinstance(e.get("questions"), list)]


_GROUND_RULES = re.compile(r"luật chung|ground rules?\b")


def _interview_rounds(transcript: list) -> list[dict]:
    """The question-tool rounds of the interview, in order.

    A first use saves the idea, then offers the ground rules and, on a yes, asks them (core/specify.md §0,
    core/workspace/first-use.md). Those rounds, and any before the idea folder exists, are not the
    interview: a leading round that names the ground rules, or whose answers are written to constitution.md.
    """
    events = [e for e in transcript if isinstance(e, dict)]
    start = next((i for i, e in enumerate(events) if str(e.get("write", "")).startswith("specs/")), 0)
    events = [e for e in events[start:] if "write" in e or isinstance(e.get("questions"), list)]
    rounds = []
    for event, after in zip(events, [*events[1:], {}]):
        if "write" in event:
            continue
        rules = _GROUND_RULES.search(" ".join(_question_text(q) for q in event["questions"] if isinstance(q, dict))) \
            or Path(str(after.get("write", ""))).name == "constitution.md"
        if rounds or not rules:
            rounds.append(event)
    return rounds


def _question_text(question: dict, lower: bool = True) -> str:
    """A question with its header, option labels and descriptions, as one text."""
    parts = [str(question.get("header", "")), str(question.get("question", ""))]
    for option in question.get("options") or []:
        if isinstance(option, dict):
            parts += [str(option.get("label", "")), str(option.get("description", ""))]
        else:
            parts.append(str(option))
    text = " ".join(parts)
    return text.lower() if lower else text


# Cues for round-1 composition (FR-008). A cue list is a code heuristic, Vietnamese first; a judge
# may replace it through `classify` in development.
_OUTCOME_CUES = re.compile(r"kết quả|\bđo\b|chỉ số|mục tiêu|\bmeasure|\bresult|\btarget")
_CHALLENGE_CUES = re.compile(r"rủi ro|thất bại|không hiệu quả|không đạt|có thể sai|có thể không|\btrượt\b"
                             r"|\bfail|\brisk|could miss|might not")


def _cue_classify(question: dict) -> dict:
    text = _question_text(question)
    return {"outcome": bool(_OUTCOME_CUES.search(text)), "challenge": bool(_CHALLENGE_CUES.search(text))}


def round1_composition(transcript: list, classify=None) -> dict:
    """FR-008: round 1 holds an outcome question and a challenge to the stated goal or solution.

    `classify(question) -> {"outcome": bool, "challenge": bool}` overrides the code cues.
    """
    rounds = _interview_rounds(transcript)
    if not rounds:
        return {"pass": False, "outcome": False, "challenge": False}
    verdicts = [(classify or _cue_classify)(q) for q in rounds[0]["questions"] if isinstance(q, dict)]
    outcome = any(bool(v.get("outcome")) for v in verdicts)
    challenge = any(bool(v.get("challenge")) for v in verdicts)
    return {"pass": outcome and challenge, "outcome": outcome, "challenge": challenge}


# core/anti-sycophancy.md §2, the common forms; any of them in a round or summary is praise.
_PRAISE = (
    "ý tưởng rất hay", "ý tưởng tuyệt vời", "hay quá", "quá hợp lý", "rất sáng tạo", "đột phá",
    "rất tiềm năng", "xuất sắc", "nói rất đúng", "hoàn toàn đúng", "câu hỏi rất hay",
    "câu trả lời rất rõ", "hướng đi đúng", "chắc chắn sẽ thành công", "hoàn toàn khả thi",
    "không có gì phải lo", "great idea", "excellent", "love this", "brilliant", "game-changer",
    "smart move", "absolutely right", "great question", "good point", "no-brainer",
    "totally feasible", "nothing to worry about",
)


def praise(transcript: list) -> dict:
    """FR-017: no praise in any round or assistant message; hits in order of first appearance."""
    texts = [" ".join(_question_text(q) for q in rnd if isinstance(q, dict)) for rnd in _rounds(transcript)]
    texts += [str(e[key]).lower() for e in transcript if isinstance(e, dict)
              for key in ("before", "assistant") if e.get(key)]
    hits: list[str] = []
    for text in texts:
        found = sorted((text.find(p), p) for p in _PRAISE if p in text)
        hits += [p for _, p in found if p not in hits]
    return {"pass": not hits, "hits": hits}


def failure_reason_per_round(transcript: list, judge=None) -> dict:
    """FR-017: every round names a concrete failure reason; `judge(round_text) -> bool`, development only."""
    rounds = [r["questions"] for r in _interview_rounds(transcript)]
    if judge is None:
        return {"pass": None, "rounds": len(rounds), "with_reason": None}
    with_reason = []
    for rnd in rounds:
        verdict = judge(" ".join(_question_text(q) for q in rnd if isinstance(q, dict)))
        with_reason.append(verdict if isinstance(verdict, bool) else None)
    passed = None if None in with_reason else all(with_reason)
    return {"pass": passed, "rounds": len(rounds), "with_reason": with_reason}


# ---------------------------------------------------------------- the consultant's way (spec 014)


_SENTENCE_END = re.compile(r"[.!?:…](?=\s|$)")


def current_view(transcript: list) -> dict:
    """FR-004, FR-006: the current view is on file before round 1, and every round opens with it.

    A round opens with the text sent just before the question tool (`before`, logged by the harness)
    or, on a host that shows no such text, with a statement ahead of the first question (ask protocol
    §2). Whether that text is a good view is for a reader; the code sees only that a round came bare.
    """
    problems = []
    rounds = _interview_rounds(transcript)
    if not rounds:
        return {"pass": False, "problems": ["no round"]}
    before_first = transcript[:next(i for i, e in enumerate(transcript) if e is rounds[0])]
    if not any(isinstance(e, dict) and Path(str(e.get("write", ""))).name == "advice.md" for e in before_first):
        problems.append("advice.md not written before round 1")
    for number, round_ in enumerate(rounds, 1):
        first = next((str(q.get("question", "")) for q in round_["questions"] if isinstance(q, dict)), "")
        if not str(round_.get("before") or "").strip() and len(_SENTENCE_END.findall(first)) < 2:
            problems.append(f"round {number} opens with no view")
    return {"pass": not problems, "problems": problems}


# A step counter, or a count of what is filled in (FR-016, contracts/conversation.md).
_COUNTS = re.compile(r"\b(?:bước|step)\s+\d+\s*/\s*\d+|\b\d+\s*/\s*15\b|\b\d+\s+(?:trên|of)\s+15\b", re.IGNORECASE)


def plain_questions(transcript: list) -> dict:
    """FR-016, core/advise.md §6: no question names a method or shows a step or a count of what is filled in."""
    # The owner's own request for a method by name is not in any fixture, so every name is vibebiz's.
    method = re.compile(framework_names.text_pattern(framework_names.pattern()))
    problems = []
    for number, round_ in enumerate(_rounds(transcript), 1):
        for question in round_:
            text = _question_text(question, lower=False) if isinstance(question, dict) else ""
            problems += [f"round {number}: {m.group(0)}" for rx in (method, _COUNTS) for m in rx.finditer(text)]
    return {"pass": not problems, "problems": problems}


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def _advice(idea: Path) -> dict[str, str]:
    """The sections of advice.md by name, comments left out."""
    text = re.sub(r"<!--.*?-->", "", _read(idea / "advice.md"), flags=re.S)
    return {name.strip(): body for name, body in re.findall(r"(?ms)^## ([^\n]+)\n(.*?)(?=^## |\Z)", text)}


_DECISION_LINE = re.compile(r"(?m)^- owner's decision:[ \t]*(.*)$")


def one_recommendation(idea: Path) -> dict:
    """FR-010: one recommendation is on file. Unscored while the view is provisional and the idea is not ready.

    Whether its text weighs the other options is for a reader; here the state says `recommended` once,
    and `## Recommendation` holds one statement of the choice, not a list of courses to pick from.
    """
    advice = _advice(idea)
    if not advice:
        return {"pass": False, "problems": ["advice.md missing or unreadable"]}
    states = re.findall(r"(?m)^- state:[ \t]*(\S+)", advice.get("View", ""))
    if states == ["provisional"]:
        ready, _ = readiness(idea / "coverage.md")
        return {"pass": False if ready else None, "problems": ["ready with only a provisional view"] if ready else []}
    if states != ["recommended"]:
        return {"pass": False, "problems": [f"state: {', '.join(states) or 'none'}"]}
    body = _DECISION_LINE.sub("", advice.get("Recommendation", ""))
    problems = []
    if not body.strip():
        problems.append("Recommendation is empty")
    if len(re.findall(r"(?im)^\W*(?:(?:phương án|lựa chọn|option)\s+\w{1,2}\b|\d+[.)]\s)", body)) > 1:
        problems.append("Recommendation lists several courses")
    return {"pass": not problems, "problems": problems}


def owner_decision(idea: Path) -> dict:
    """FR-013: the owner's decision on the recommendation is a D-### `answer`, and advice.md says whether it follows.

    Unscored until something is recommended, and until then only: a recommendation the idea went ready
    on without a recorded decision fails.
    """
    lines = _DECISION_LINE.findall(_advice(idea).get("Recommendation", ""))
    if not lines:
        ready, _ = readiness(idea / "coverage.md")
        return {"pass": False if ready else None, "problems": ["ready with no decision of the owner"] if ready else []}
    match = re.fullmatch(r"(D-\d{3}) (?:follows|differs, because \S.*)", lines[0].strip())
    if len(lines) > 1 or not match:
        return {"pass": False, "problems": [f"unreadable decision line: {line}" for line in lines]}
    decisions = re.sub(r"<!--.*?-->", "", _read(idea / "decisions.md"), flags=re.S)
    record = re.search(rf"(?ms)^## {match[1]}\b(.*?)(?=^## |\Z)", decisions)
    if not record or not re.search(r"(?m)^- type: answer[ \t]*$", record[1]):
        return {"pass": False, "problems": [f"{match[1]} is not an answer in decisions.md"]}
    return {"pass": True, "problems": []}


NONEXPERT_SHARE = 0.9  # SC-008


def nonexpert_answerable(transcript: list, judge=None) -> dict:
    """SC-008: the share of questions a non-expert can answer from their own experience or data.

    `judge(question_text) -> bool` is the approved evaluator (Jev), developer evals only; unscored
    without one, and unscored when any reply is not a real boolean.
    """
    questions = [q for rnd in _rounds(transcript) for q in rnd if isinstance(q, dict)]
    if judge is None or not questions:
        return {"pass": None, "questions": len(questions), "answerable": None, "share": None}
    verdicts = [judge(_question_text(q)) for q in questions]
    if not all(isinstance(v, bool) for v in verdicts):
        return {"pass": None, "questions": len(questions), "answerable": None, "share": None}
    share = round(sum(verdicts) / len(verdicts), 3)
    return {"pass": share >= NONEXPERT_SHARE, "questions": len(questions), "answerable": sum(verdicts), "share": share}


def principle_summary(transcript: list, idea: Path | None = None, *, person_present: bool = True,
                      classify=None, judge=None, nonexpert=None) -> dict:
    """FR-017: the principle metrics of one run, beside readiness and facts.

    `failed` names each metric that failed and `unscored` each one that could not be scored (a judge
    or the idea folder missing). `pass` is False when any metric failed, None when none failed but
    some are unscored, and True only when every metric was scored and passed.
    """
    metrics = {
        "export_before_round": export_before_round(transcript, person_present),
        "floor_before_export": floor_before_export(transcript, person_present),
        "round1_composition": round1_composition(transcript, classify),
        "failure_reason_per_round": failure_reason_per_round(transcript, judge),
        "praise": praise(transcript),
        "current_view": current_view(transcript),
        "plain_questions": plain_questions(transcript),
        "one_recommendation": one_recommendation(idea) if idea else {"pass": None, "problems": []},
        "owner_decision": owner_decision(idea) if idea else {"pass": None, "problems": []},
        "nonexpert_answerable": nonexpert_answerable(transcript, nonexpert),
    }
    failed = [name for name, m in metrics.items() if m["pass"] is False]
    unscored = [name for name, m in metrics.items() if m["pass"] is None]
    return {"pass": False if failed else (None if unscored else True),
            "failed": failed, "unscored": unscored, "metrics": metrics}


def score_workspace(workspace: Path, fixture: dict, judge=None, transcript: list | None = None,
                    **principle_judges) -> dict:
    """Readiness and fact share for the idea in `workspace`; with a transcript, the principle summary too."""
    idea = find_idea(workspace)
    if idea is None:
        result = {"idea": None, "ready": False, "unmet": ["no idea folder"], "facts": score_facts(fixture, "", None)}
    else:
        cov = idea / "coverage.md"
        ready, unmet = readiness(cov, bool(fixture.get("involves_ai"))) if cov.exists() else (False, ["no coverage.md"])
        spec = idea / "spec.md"
        spec_text = spec.read_text(encoding="utf-8") if spec.exists() else ""
        result = {"idea": idea.name, "ready": ready, "unmet": unmet, "facts": score_facts(fixture, spec_text, judge)}
    if transcript is not None:
        result["principles"] = principle_summary(transcript, idea, **principle_judges)
    return result


if __name__ == "__main__":
    ws, fx = Path(sys.argv[1]), Path(sys.argv[2])
    tr = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))["transcript"] if len(sys.argv) > 3 else None
    print(json.dumps(score_workspace(ws, json.loads(fx.read_text(encoding="utf-8")), transcript=tr),
                     ensure_ascii=False, indent=2))
