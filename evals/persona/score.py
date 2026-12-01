"""Scoring for suite 8, the simulated-persona sessions (spec 001 T097).

Stdlib only, so the unit test runs without the Agent SDK. Reads an idea folder
(`specs/NNN-<slug>/` in the workspace) and a fixture from `evals/fixtures/`.

- Readiness follows core/router.md "Readiness" (spec 001 Appendix A, FR-020):
  A, C, D, E settled; M sized; every other category settled. Settled is clear,
  deferred with a reason, or waiting: `partial` with an open question in
  open-questions.md for that category owned by someone other than the user. Any
  waiting category also needs the idea's own `status` to be `ready` or later,
  since only the plugin can judge that nothing the user can answer is left. M is sized when its status is `clear` or `partial`: the challenge lens
  sets `partial` exactly when it records the size (core/lenses/challenge.md).
  F must be clear when the fixture's `involves_ai` is true; otherwise it counts like
  the other categories. An idea whose `cynefin` is `chaotic` is never ready (the
  crisis comes first). A coverage.md that does not parse is reported as not ready.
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
from package_check import _clarification_lines, answered_cards, check_framework_trace  # noqa: E402

MUST_CLEAR = ("A", "C", "D", "E")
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
    unmet = ["cynefin:chaotic"] if data.get("cynefin") == "chaotic" else []
    waiting = waiting_categories(coverage_path.parent / "open-questions.md")
    idea_settled = str(data.get("status", "")).strip() in _SETTLED_IDEA
    for code in ALL_CODES:
        cat = cats.get(code) if isinstance(cats.get(code), dict) else {}
        status = cat.get("status")
        # Narrower than router "Readiness" on purpose: the scorer does not read decisions.md, so
        # "Direction chosen" (D waiting on user-owned figures behind a recorded direction) is not
        # applied and such a D scores not ready (test_a_question_the_user_owns_is_not_waiting).
        is_waiting = status == "partial" and code in waiting and idea_settled
        if code in MUST_CLEAR or (code == "F" and involves_ai):
            ok = status == "clear" or is_waiting
        elif code == "M":
            ok = status in ("clear", "partial")
        else:
            ok = status == "clear" or (status == "deferred" and bool(cat.get("reason"))) or is_waiting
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
    """Capture the floor evidence on file at a question round or export attempt."""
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
    card_answers = answered_cards(_clarification_lines(spec))
    deep = coverage.get("cynefin") in ("complicated", "complex")
    for topic, code in (("measure", "C"), ("cheaper", "D")):
        category = categories.get(code, {})
        if category.get("status") != "clear":
            continue
        # Both categories have cards. The package rule applies to C at every depth.
        if (code == "C" or deep) and not card_answers.intersection(category.get("frameworks") or []):
            continue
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
    """SC-002: score the first export write through the package's latest_export write."""
    result = {"pass": True, "first_export": None, "missing": [], "all_skipped": False, "attempts": []}
    rounds, attempts = [], result["attempts"]
    open_attempts = set()
    for entry in transcript:
        if not isinstance(entry, dict):
            continue
        if "session_start" in entry:
            rounds.clear()
        elif "questions" in entry:
            rounds.append(entry)
        elif "package_close" in entry:
            idea = entry["package_close"]
            if idea in open_attempts:
                open_attempts.remove(idea)
                rounds.clear()
            continue
        parts = Path(str(entry.get("write", ""))).parts
        if "exports" not in parts:
            continue
        idea = Path(*parts[:parts.index("exports")]).as_posix()
        if idea in open_attempts:
            continue
        open_attempts.add(idea)
        if result["first_export"] is None:
            result["first_export"] = entry["write"]
        if not person_present:
            break
        floor = entry.get("floor")
        attempt = {"export": entry["write"], "pass": True, "missing": [], "all_skipped": False}
        attempts.append(attempt)
        if floor is None:
            # An old transcript may lack the first snapshot. Later attempts need their own evidence.
            attempt["pass"] = None if len(attempts) == 1 else False
            rounds.clear()
            continue
        answered, skipped = floor["answered"], floor["skipped"]
        current_skips = set()
        tagged_questions = set(answered.values()) | set(skipped.values())
        for round_ in reversed(rounds):
            questions = {q["question"] for q in round_["questions"]} & tagged_questions
            if questions:
                given = (round_.get("answers") or {}).keys()
                counts = floor.get("skip_counts", {})
                prior = round_.get("prior_floor_skips", {})
                current_skips = {topic for topic, question in skipped.items()
                                 if question in questions - given and counts.get(question, 1) > prior.get(question, 0)}
                attempt["all_skipped"] = bool(current_skips and not (questions & given))
                break
        covered = set(floor["settled"]) | answered.keys() | current_skips
        attempt["missing"] = [topic for topic in _FLOOR_TOPICS if topic not in covered]
        attempt["pass"] = not (attempt["missing"] or attempt["all_skipped"])
        rounds.clear()
    failed = next((attempt for attempt in attempts if attempt["pass"] is False), None)
    if failed:
        result.update({key: failed[key] for key in ("pass", "missing", "all_skipped")})
    elif any(attempt["pass"] is None for attempt in attempts):
        result["pass"] = None
    return result



def _rounds(transcript: list) -> list[list[dict]]:
    """The question lists of every question-tool round, in order."""
    return [e["questions"] for e in transcript if isinstance(e, dict) and isinstance(e.get("questions"), list)]


def _question_text(question: dict) -> str:
    """A question with its header, option labels and descriptions, as one lower-case text."""
    parts = [str(question.get("header", "")), str(question.get("question", ""))]
    for option in question.get("options") or []:
        if isinstance(option, dict):
            parts += [str(option.get("label", "")), str(option.get("description", ""))]
        else:
            parts.append(str(option))
    return " ".join(parts).lower()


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
    # Rounds before the idea folder exists (the ground-rules offer) are not the idea's round 1.
    first_write = next((i for i, e in enumerate(transcript) if isinstance(e, dict)
                        and str(e.get("write", "")).startswith("specs/")), None)
    rounds = _rounds(transcript[first_write:] if first_write is not None else transcript)
    if not rounds:
        return {"pass": False, "outcome": False, "challenge": False}
    verdicts = [(classify or _cue_classify)(q) for q in rounds[0] if isinstance(q, dict)]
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
    texts += [str(e["assistant"]).lower() for e in transcript if isinstance(e, dict) and "assistant" in e]
    hits: list[str] = []
    for text in texts:
        found = sorted((text.find(p), p) for p in _PRAISE if p in text)
        hits += [p for _, p in found if p not in hits]
    return {"pass": not hits, "hits": hits}


def failure_reason_per_round(transcript: list, judge=None) -> dict:
    """FR-017: every round names a concrete failure reason; `judge(round_text) -> bool`, development only."""
    rounds = _rounds(transcript)
    if judge is None:
        return {"pass": None, "rounds": len(rounds), "with_reason": None}
    with_reason = []
    for rnd in rounds:
        verdict = judge(" ".join(_question_text(q) for q in rnd if isinstance(q, dict)))
        with_reason.append(verdict if isinstance(verdict, bool) else None)
    passed = None if None in with_reason else all(with_reason)
    return {"pass": passed, "rounds": len(rounds), "with_reason": with_reason}


# core/router.md "Who fills what": the four lenses own these categories (research R-04).
_LENS_OF = {"A": "problem-framing", "B": "problem-framing", "C": "outcome", "O": "outcome",
            "D": "challenge", "K": "challenge", "M": "challenge",
            "E": "solution-sketch", "F": "solution-sketch", "I": "solution-sketch",
            "J": "solution-sketch", "L": "solution-sketch"}


def _carded_categories(index_path: Path) -> set[str]:
    """Codes for which the index lists a card of their lens or a planning card ("By category")."""
    try:
        text = index_path.read_text(encoding="utf-8")
    except OSError:
        return set()
    found = set()
    for code, lens in re.findall(r"(?m)^\| ([A-O]) \| ([a-z-]+) \| \S", text):
        if lens in (_LENS_OF.get(code), "plan"):
            found.add(code)
    return found


def card_rule(idea: Path, index_path: Path = REPO / "packs" / "framework-index.md") -> dict:
    """FR-010/FR-011: a `clear` lens category lists a card the user answered.

    Applies at `complicated` and `complex` depth, and to C at every depth. Clarify-owned categories,
    and categories for which no card exists for their lens (F, I), are exempt; deferred and waiting
    categories are not `clear`, so they are never checked.
    """
    try:
        data, _ = load(idea / "coverage.md")
    except (FrontmatterError, OSError, UnicodeDecodeError) as exc:
        return {"pass": False, "problems": [f"coverage.md unreadable: {exc}"]}
    spec = idea / "spec.md"
    answered = answered_cards(_clarification_lines(spec.read_text(encoding="utf-8"))) if spec.exists() else set()
    deep = data.get("cynefin") in ("complicated", "complex")
    carded = _carded_categories(index_path)
    cats = data.get("categories") if isinstance(data.get("categories"), dict) else {}
    problems = []
    for code in ALL_CODES:
        cat = cats.get(code) if isinstance(cats.get(code), dict) else {}
        if cat.get("status") != "clear" or code not in _LENS_OF or code not in carded:
            continue
        if not (deep or code == "C"):
            continue
        cards = [str(c) for c in cat.get("frameworks") or []]
        if not cards:
            problems.append(f"{code}: clear with no card in frameworks")
        elif not answered & set(cards):
            problems.append(f"{code}: clear, but no card in frameworks has a [card: <id>] answer ({', '.join(cards)})")
    return {"pass": not problems, "problems": problems}


def trace(idea: Path, *, new_export: bool = True) -> dict:
    """FR-016: every framework named in `exports/data.json` has a `[card: <id>]` answer in Clarifications.

    Unscored (`pass` None) when the idea has no export. Pass `new_export=False` for archived exports.
    """
    try:
        data = json.loads((idea / "exports" / "data.json").read_text(encoding="utf-8"))
    except OSError:
        return {"pass": None, "problems": []}
    except ValueError as exc:
        return {"pass": False, "problems": [f"exports/data.json unreadable: {exc}"]}
    spec = idea / "spec.md"
    lines = _clarification_lines(spec.read_text(encoding="utf-8")) if spec.exists() else []
    problems = check_framework_trace(data, lines, new_export=new_export)
    return {"pass": not problems, "problems": problems}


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
        "card_rule": card_rule(idea) if idea else {"pass": None, "problems": []},
        "trace": trace(idea) if idea else {"pass": None, "problems": []},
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
