#!/usr/bin/env python3
"""Score a rewrite against the made-up examples in tests/prose/.

Run from the repository root:

  python3 scripts/check_prose.py                    check that every example agrees with its own checks
  python3 scripts/check_prose.py --inputs FOLDER    write each example's task into a new FOLDER
  python3 scripts/check_prose.py --results FOLDER   score the rewrites saved in FOLDER

Each example in tests/prose/ holds a text to work on and a "## Checks" block that says what a
good result must keep, must never say and must have removed. To check Natural Voice itself,
give each task from --inputs to an AI app that has the skill, save what comes back as
FOLDER/<example name>.txt (the text only, not the app's messages), and run --results.

It reports four kinds of problem in plain words: invented or changed facts, missed AI
habits, a lost voice, and hidden characters. A script can only check exact details, so
each example also lists what a person still has to read ("Read these yourself").

It uses only Python's standard library, reads only the files it is given and never goes
online. It exits with 0 when everything passes, 1 when something needs a look and 2 when
the command or an example file is wrong. Add --json for a machine-readable report.
"""
import argparse
from collections import Counter
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "prose"
sys.dont_write_bytecode = True   # keep the skill folder free of __pycache__
sys.path.insert(0, str(ROOT / "skills" / "natural-voice" / "scripts"))

import text_integrity as ti  # noqa: E402

FACTS = "Invented or changed facts"
HABITS = "Missed AI habits"
VOICE = "Lost voice"
SHAPE = "Wrong shape"
HIDDEN = "Hidden characters"
GROUPS = (FACTS, HABITS, VOICE, SHAPE, HIDDEN)

DEFAULT_ASK = "Polish this."
GOOD_SECTION = "One acceptable result"
INPUT_SECTION = "Input"
CHECK_KEYS = {
    "ask", "give", "source", "good", "bad", "unchanged", "keep", "never", "habits", "clusters",
    "voice_keep", "voice_never", "counts", "longest_sentence_at_least", "shape_never", "max_words",
    "new_numbers_allowed", "skip_lines", "read_yourself",
}
CLUSTER = 3     # the pattern catalogue's rule: a weaker habit counts once there are three sightings
PHRASE_LISTS = ("never", "habits", "voice_never", "shape_never", "new_numbers_allowed", "skip_lines",
                "read_yourself")
FOOTER_LABELS = ("words:", "characters:", "gaps:")

FENCE = re.compile(r"^```[a-z]*\n(.*?)\n```[ \t]*$", re.DOTALL | re.MULTILINE)
GAP_NOTE = re.compile(r"\[ADD:[^\]]*\]")
SENTENCE_END = re.compile(r"(?<=[.!?])[\"')\]]*\s+")
WORD = re.compile(r"\S*\w\S*")       # as a person counts: "two-second" and "kit.example.com" are one word each
PLAIN_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                              "\u00a0": " ", "\u202f": " "})


class FixtureError(Exception):
    """An example file in tests/prose/ that can't be used, with the reason in plain words."""


# ---------------------------------------------------------------- reading the examples

def fenced_text(section, kind):
    """The text inside a section's first code block of this kind, or None."""
    match = re.search(r"^```" + kind + r"\n(.*?)\n```[ \t]*$", section, re.DOTALL | re.MULTILINE)
    return match.group(1) if match else None


def voice_lines(header):
    """What the example says about the voice file: its bullet, with any sub-points."""
    lines, found = header.splitlines(), []
    for i, line in enumerate(lines):
        match = re.match(r"- \*\*Voice file[^*]*\*\*\s*(.*)", line)
        if match:
            found.append(match.group(1))
            for extra in lines[i + 1:]:
                if not extra.startswith("  "):
                    break
                found.append(extra)
            break
    return "\n".join(found).strip()


def name_list(value, key, name):
    if not isinstance(value, list) or not all(isinstance(v, str) and v for v in value):
        raise FixtureError(f"{name}: \"{key}\" in ## Checks must be a list of texts.")
    return value


def keep_list(value, key, name):
    """A list of phrases. An entry can itself be a list: any one of those phrases will do."""
    if not isinstance(value, list):
        raise FixtureError(f"{name}: \"{key}\" in ## Checks must be a list.")
    result = []
    for entry in value:
        options = entry if isinstance(entry, list) else [entry]
        if not options or not all(isinstance(v, str) and v for v in options):
            raise FixtureError(f"{name}: every entry of \"{key}\" must be a text, or a list of texts.")
        result.append(options)
    return result


def cluster_list(value, name):
    """Lists of weaker habits. Each list is a problem only when several of its phrases are left."""
    if not isinstance(value, list) or not all(
            isinstance(group, list) and len(group) >= CLUSTER and all(isinstance(v, str) and v for v in group)
            for group in value):
        raise FixtureError(f"{name}: \"clusters\" in ## Checks must be a list of lists, each with "
                           f"{CLUSTER} or more texts.")
    return value


def split_sections(text):
    """The part before the first "## " heading, then (title, body) for each section. A "## "
    line inside a code block belongs to the text in that block, not to the file."""
    header, sections, in_fence = [], [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
        if line.startswith("## ") and not in_fence:
            sections.append((line[3:].strip(), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            header.append(line)
    return "\n".join(header), [(title, "\n".join(body)) for title, body in sections]


def parse_fixture(name, text):
    """Turn one example file into a dictionary the checks can use."""
    header, parts = split_sections(text)
    sections, raw_checks = {}, None
    for title, body in parts:
        if title == "Checks":
            raw_checks = fenced_text(body, "json")
        else:
            found = fenced_text(body, "text")
            if found is not None:
                sections[title] = found
    if raw_checks is None:
        raise FixtureError(f"{name}: there is no \"## Checks\" section with a json block. "
                           "tests/prose/README.md shows what goes in it.")
    try:
        checks = json.loads(raw_checks)
    except json.JSONDecodeError as error:
        raise FixtureError(f"{name}: the json in ## Checks can't be read ({error}).") from None
    if not isinstance(checks, dict):
        raise FixtureError(f"{name}: ## Checks must hold one json object.")
    unknown = sorted(set(checks) - CHECK_KEYS)
    if unknown:
        raise FixtureError(f"{name}: ## Checks has a line this script doesn't know: {', '.join(unknown)}.")

    unchanged = checks.get("unchanged", False)
    if not isinstance(unchanged, bool):
        raise FixtureError(f"{name}: \"unchanged\" in ## Checks must be true or false.")
    source = checks.get("source", INPUT_SECTION)
    give = checks.get("give", {"": INPUT_SECTION})
    if not isinstance(give, dict) or not give or not all(isinstance(v, str) for v in give.values()):
        raise FixtureError(f"{name}: \"give\" in ## Checks must map a label to a section name.")
    if "good" in checks:
        good = name_list(checks["good"], "good", name)
    elif unchanged:
        good = [INPUT_SECTION]
    else:
        good = [GOOD_SECTION]
    if "bad" in checks:
        bad = name_list(checks["bad"], "bad", name)
    else:
        bad = [] if unchanged else [INPUT_SECTION]
    for wanted in [source, *give.values(), *good, *bad]:
        if wanted not in sections:
            raise FixtureError(f"{name}: there is no \"## {wanted}\" section with a text block.")

    counts = checks.get("counts", {})
    if not isinstance(counts, dict) or not all(
            isinstance(v, list) and len(v) == 2 and all(isinstance(n, int) for n in v) and v[0] <= v[1]
            for v in counts.values()):
        raise FixtureError(f"{name}: \"counts\" in ## Checks must map a text to [fewest, most].")
    numbers = {}
    for key in ("longest_sentence_at_least", "max_words"):
        value = checks.get(key)
        if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 1):
            raise FixtureError(f"{name}: \"{key}\" in ## Checks must be a whole number above 0.")
        numbers[key] = value
    ask = checks.get("ask", DEFAULT_ASK)
    if not isinstance(ask, str) or not ask.strip():
        raise FixtureError(f"{name}: \"ask\" in ## Checks must be a sentence.")
    lists = {key: name_list(checks.get(key, []), key, name) for key in PHRASE_LISTS}
    return {
        "name": name, "sections": sections, "voice": voice_lines(header), "ask": ask.strip(), "give": give,
        "source": source, "good": good, "bad": bad, "unchanged": unchanged, "counts": counts,
        "keep": keep_list(checks.get("keep", []), "keep", name),
        "voice_keep": keep_list(checks.get("voice_keep", []), "voice_keep", name),
        "clusters": cluster_list(checks.get("clusters", []), name),
        **numbers, **lists,
    }


def load_fixtures(folder=FIXTURES):
    fixtures = []
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        fixtures.append(parse_fixture(path.stem, path.read_text(encoding="utf-8")))
    if not fixtures:
        raise FixtureError(f"No examples found in {folder}.")
    return fixtures


# ---------------------------------------------------------------- reading a result

def plain(text):
    """Text with straight quotes and single spaces, so a phrase matches however it was typed."""
    return re.sub(r"\s+", " ", text.translate(PLAIN_QUOTES)).strip()


def prepare(raw, skip_lines):
    """The rewrite itself: without a code fence or quote marks around it, without the layout
    footer (the lines after a final '---' that only count words or list gaps), and without
    any line the example says to skip."""
    text = raw.replace("\r\n", "\n").strip("\n")
    whole = FENCE.fullmatch(text.strip())
    if whole:
        text = whole.group(1)
    lines = text.split("\n")
    if lines and all(line.startswith(">") for line in lines if line.strip()):
        lines = [line[1:].removeprefix(" ") if line.startswith(">") else line for line in lines]
    rules = [i for i, line in enumerate(lines) if line.strip() == "---"]
    if rules:
        after = [line.strip().lower() for line in lines[rules[-1] + 1:] if line.strip()]
        if after and all(line.startswith(FOOTER_LABELS) for line in after):
            lines = lines[:rules[-1]]
    skip = tuple(skip_lines)
    if skip:
        lines = [line for line in lines if not line.strip().startswith(skip)]
    return "\n".join(lines).strip()


def phrase_pattern(phrase):
    """A phrase as a whole word or words, in any case. A trailing * also matches longer words
    that start the same way ("seamless*" finds "seamlessly")."""
    open_ended = phrase.endswith("*") and len(phrase) > 1
    core = plain(phrase[:-1] if open_ended else phrase)
    pattern = re.escape(core).replace(r"\ ", r"\s+")
    if core[:1].isalnum():
        pattern = r"(?<!\w)" + pattern
    if core[-1:].isalnum() and not open_ended:
        pattern += r"(?!\w)"
    return re.compile(pattern, re.IGNORECASE)


def has(text, phrase):
    return bool(phrase_pattern(phrase).search(text))


def words(text):
    return WORD.findall(text)


def longest_sentence(text):
    return max((len(words(sentence)) for sentence in SENTENCE_END.split(text)), default=0)


def any_of(options):
    """'"a"' for one phrase, '"a" (or "b", "c")' for several."""
    first, *rest = (f'"{option}"' for option in options)
    return first + (f" (or {', '.join(rest)})" if rest else "")


def added(before, after, allowed=()):
    """Items that appear more often after than before, apart from the allowed ones."""
    extra = Counter(after) - Counter(before)
    return sorted(item for item in extra if item not in allowed)


# ---------------------------------------------------------------- scoring

def score(fixture, raw):
    """Check one rewrite against one example. Returns a report dictionary."""
    result = prepare(raw, fixture["skip_lines"])
    source, _ = ti.clean_text(fixture["sections"][fixture["source"]])
    whole, claims = plain(result), plain(GAP_NOTE.sub(" ", result))     # a gap note is not a claim
    # Compare facts with the leftovers cleaned out of both sides, so a citation code or a
    # tracking tag that is still there is reported once, under hidden characters.
    facts, _ = ti.clean_text(GAP_NOTE.sub(" ", result))
    problems = []

    def add(group, message):
        problems.append((group, message))

    for number in added(ti.NUMBER.findall(source), ti.NUMBER.findall(facts), fixture["new_numbers_allowed"]):
        add(FACTS, f"A number that isn't in the source: {number}")
    for link in added(ti.url_tokens(source), ti.url_tokens(facts)):
        add(FACTS, f"A link that isn't in the source: {link}")
    for address in added(ti.EMAIL.findall(source), ti.EMAIL.findall(facts)):
        add(FACTS, f"An email address that isn't in the source: {address}")
    for options in fixture["keep"]:
        if not any(has(whole, option) for option in options):
            add(FACTS, "Missing: " + any_of(options))
    for phrase in fixture["never"]:
        if has(claims, phrase):
            add(FACTS, f'Says something the source never said: "{phrase}"')

    for phrase in fixture["habits"]:
        if has(claims, phrase):
            add(HABITS, f'An AI habit in the text: "{phrase}"')
    for group in fixture["clusters"]:
        left = [phrase for phrase in group if has(claims, phrase)]
        if len(left) >= CLUSTER:
            add(HABITS, "Weaker AI habits that add up: " + ", ".join(f'"{phrase}"' for phrase in left))

    if fixture["unchanged"] and whole != plain(source):
        add(VOICE, "The text was changed. This one should come back exactly as it went in.")
    for options in fixture["voice_keep"]:
        if not any(has(whole, option) for option in options):
            add(VOICE, "The person's own wording is gone: " + any_of(options))
    for phrase in fixture["voice_never"]:
        if has(whole, phrase):
            add(VOICE, f'A wording the person doesn\'t use: "{phrase}"')
    for piece, (fewest, most) in fixture["counts"].items():
        seen = result.count(piece)
        if not fewest <= seen <= most:
            wanted = str(fewest) if fewest == most else f"{fewest} to {most}"
            add(VOICE, f'"{piece}" appears {seen} time(s). It should appear {wanted}.')
    if fixture["longest_sentence_at_least"]:
        longest = longest_sentence(result)
        if longest < fixture["longest_sentence_at_least"]:
            add(VOICE, f"Every sentence is short: the longest sentence has {longest} words, and the person "
                       f"writes some of {fixture['longest_sentence_at_least']} or more.")

    for phrase in fixture["shape_never"]:
        if has(claims, phrase):
            add(SHAPE, f'Doesn\'t belong in this kind of piece: "{phrase}"')
    if fixture["max_words"] and len(words(result)) > fixture["max_words"]:
        add(SHAPE, f"Too long: {len(words(result))} words, and the most allowed is {fixture['max_words']}.")

    hidden = ti.inspect_text(result)
    if hidden["findings"]:
        add(HIDDEN, hidden["summary"])

    return {"name": fixture["name"], "status": "fail" if problems else "pass", "problems": problems,
            "read_yourself": fixture["read_yourself"]}


def self_test(fixtures):
    """Check the examples against themselves. Returns a list of problems in plain words."""
    problems = []
    for fixture in fixtures:
        for section in fixture["good"]:
            report = score(fixture, fixture["sections"][section])
            if report["problems"]:
                first = "; ".join(message for _, message in report["problems"][:3])
                problems.append(f"{fixture['name']}: the text under \"## {section}\" should pass its own "
                                f"checks, but: {first}")
        for section in fixture["bad"]:
            if not score(fixture, fixture["sections"][section])["problems"]:
                problems.append(f"{fixture['name']}: the text under \"## {section}\" should be caught, but no "
                                "check flags it. Add a line to ## Checks that would.")
    return problems


# ---------------------------------------------------------------- the three commands

def task_text(fixture):
    """What to hand to an AI app for this example. It gives nothing away about the checks."""
    voice = fixture["voice"] or "none. Use the general rules."
    if "\n" in voice or voice.startswith("-"):
        voice = "\n" + "\n".join(line.removeprefix("  ") for line in voice.split("\n"))
    else:
        voice = " " + voice
    parts = [fixture["ask"], "", "My voice file:" + voice]
    for label, section in fixture["give"].items():
        parts += ["", label + ":"] if label else []
        parts += ["", fixture["sections"][section]]
    return "\n".join(parts) + "\n"


def command_inputs(fixtures, folder):
    folder = pathlib.Path(folder)
    if folder.exists() and any(folder.iterdir()):
        raise FixtureError(f"{folder} already has files in it. Give a new or empty folder.")
    folder.mkdir(parents=True, exist_ok=True)
    for fixture in fixtures:
        (folder / f"{fixture['name']}.md").write_text(task_text(fixture), encoding="utf-8")
    print(f"Wrote {len(fixtures)} tasks to {folder}.")
    print("Give each one to an AI app that has Natural Voice. Save the text that comes back")
    print("(the text only, not the app's messages) as <the same name>.txt in one folder,")
    print("then run:  python3 scripts/check_prose.py --results THAT_FOLDER")
    return 0


def find_result(folder, name):
    for suffix in (".txt", ".md"):
        path = folder / f"{name}{suffix}"
        if path.is_file():
            return path
    return None


def command_results(fixtures, folder, as_json):
    folder = pathlib.Path(folder)
    if not folder.is_dir():
        raise FixtureError(f"{folder} is not a folder.")
    reports = []
    for fixture in fixtures:
        path = find_result(folder, fixture["name"])
        if path is None:
            reports.append({"name": fixture["name"], "status": "missing", "problems": [],
                            "read_yourself": fixture["read_yourself"]})
        else:
            reports.append(score(fixture, path.read_text(encoding="utf-8")))
    tally = Counter(report["status"] for report in reports)
    if as_json:
        print(json.dumps({"passed": tally["pass"], "failed": tally["fail"], "missing": tally["missing"],
                          "results": [{**report, "problems": [{"group": g, "message": m}
                                                              for g, m in report["problems"]]}
                                      for report in reports]}, ensure_ascii=False, indent=2))
    else:
        for report in reports:
            label = {"pass": "PASS", "fail": "FAIL", "missing": "NO RESULT"}[report["status"]]
            print(f"{label}  {report['name']}")
            for group in GROUPS:
                messages = [message for found, message in report["problems"] if found == group]
                if messages:
                    print(f"  {group}")
                    for message in messages:
                        print(f"    - {message}")
            if report["status"] != "missing" and report["read_yourself"]:
                print("  Read these yourself (a script can't judge them)")
                for line in report["read_yourself"]:
                    print(f"    - {line}")
        print()
        summary = f"{tally['pass']} of {len(reports)} passed."
        if tally["fail"]:
            summary += f" {tally['fail']} failed."
        if tally["missing"]:
            summary += f" {tally['missing']} had no result file."
        print(summary)
    return 0 if tally["pass"] == len(reports) else 1


def command_self_test(fixtures, as_json):
    problems = self_test(fixtures)
    if as_json:
        print(json.dumps({"examples": len(fixtures), "problems": problems}, ensure_ascii=False, indent=2))
    elif problems:
        print(f"Found {len(problems)} problem(s) in the examples:\n")
        for problem in problems:
            print(f"- {problem}")
    else:
        print(f"Checked {len(fixtures)} examples in tests/prose/.")
        for fixture in fixtures:
            caught = ", and the text that should fail is caught" if fixture["bad"] else ""
            print(f"  ok  {fixture['name']}: the good result passes{caught}")
        print("All examples agree with their checks.")
    return 1 if problems else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    where = parser.add_mutually_exclusive_group()
    where.add_argument("--inputs", metavar="FOLDER", help="write each example's task into a new folder")
    where.add_argument("--results", metavar="FOLDER", help="score the rewrites saved in this folder")
    parser.add_argument("--json", action="store_true", help="give the report as JSON")
    args = parser.parse_args(argv)
    try:
        fixtures = load_fixtures()
        if args.inputs:
            return command_inputs(fixtures, args.inputs)
        if args.results:
            return command_results(fixtures, args.results, args.json)
        return command_self_test(fixtures, args.json)
    except (FixtureError, OSError, UnicodeDecodeError) as error:
        print(f"Problem: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
