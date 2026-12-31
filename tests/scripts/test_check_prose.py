"""Tests for the maintainer script scripts/check_prose.py.

It scores a rewrite against the made-up examples in tests/prose/. These tests check that
every example agrees with its own checks, and that each kind of problem is caught: an
invented fact, a missed AI habit, a lost voice, a wrong shape and hidden characters.

Run from the repository root:  python3 -m unittest discover -s tests/scripts -v
"""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "check_prose.py"
sys.dont_write_bytecode = True   # keep scripts/ and the skill folder free of __pycache__
sys.path.insert(0, str(ROOT / "scripts"))

import check_prose as cp  # noqa: E402


def run(args):
    return subprocess.run([sys.executable, str(SCRIPT)] + list(args), capture_output=True, timeout=120)


def fixture(checks, source="We ran a pilot with 12 members in March. See https://example.org/a.",
            good="We ran a pilot with 12 members in March. See https://example.org/a.", extra=""):
    """A small made-up example, in the same layout as the files in tests/prose/."""
    text = ("# Fixture: test\n\n- **Tests:** this test.\n- **Voice file excerpt (made up):** *My rules:* plain.\n"
            "  - Second line of the excerpt.\n- **Pass if:** it works.\n\n"
            "## Input\n\n```text\n" + source + "\n```\n\n"
            "## One acceptable result\n\n```text\n" + good + "\n```\n" + extra +
            "\n## Checks\n\n```json\n" + json.dumps(checks) + "\n```\n")
    return cp.parse_fixture("test", text)


def groups(report):
    return {group for group, _ in report["problems"]}


class RepositoryExamples(unittest.TestCase):
    def test_every_example_agrees_with_its_own_checks(self):
        fixtures = cp.load_fixtures()
        self.assertGreaterEqual(len(fixtures), 13)
        self.assertEqual(cp.self_test(fixtures), [])

    def test_the_good_examples_score_as_a_pass_from_a_results_folder(self):
        fixtures = cp.load_fixtures()
        with tempfile.TemporaryDirectory() as folder:
            for item in fixtures:
                (Path(folder) / f"{item['name']}.txt").write_text(item["sections"][item["good"][0]],
                                                                 encoding="utf-8")
            result = run(["--results", folder])
            self.assertEqual(result.returncode, 0, result.stdout.decode("utf-8"))
            self.assertIn(f"{len(fixtures)} of {len(fixtures)} passed", result.stdout.decode("utf-8"))

    def test_unedited_inputs_are_caught_and_a_missing_result_is_reported(self):
        fixtures = {item["name"]: item for item in cp.load_fixtures()}
        with tempfile.TemporaryDirectory() as folder:
            for name in ("classic-tells", "2026-gemini-style"):
                (Path(folder) / f"{name}.txt").write_text(fixtures[name]["sections"]["Input"], encoding="utf-8")
            result = run(["--results", folder, "--json"])
            self.assertEqual(result.returncode, 1)
            payload = json.loads(result.stdout)
            by_name = {item["name"]: item for item in payload["results"]}
            self.assertEqual(by_name["classic-tells"]["status"], "fail")
            self.assertIn("Missed AI habits", {p["group"] for p in by_name["classic-tells"]["problems"]})
            self.assertEqual(by_name["2026-gemini-style"]["status"], "fail")
            self.assertEqual(by_name["truth-cases"]["status"], "missing")

    def test_the_command_with_no_arguments_checks_the_examples(self):
        result = run([])
        self.assertEqual(result.returncode, 0, result.stdout.decode("utf-8"))
        self.assertIn("All examples agree with their checks.", result.stdout.decode("utf-8"))


class EachKindOfProblem(unittest.TestCase):
    def test_a_clean_result_passes(self):
        item = fixture({"keep": ["12 members", "March"], "never": ["proved"], "habits": ["Moreover"]})
        report = cp.score(item, "We ran a pilot in March with 12 members. See https://example.org/a.")
        self.assertEqual(report["problems"], [])
        self.assertEqual(report["status"], "pass")

    def test_invented_number_link_and_email(self):
        item = fixture({})
        report = cp.score(item, "We ran a pilot with 12 members in March and 45% came back. "
                                "See https://example.org/a and https://example.org/b, or write to jo@example.com.")
        self.assertEqual(groups(report), {cp.FACTS})
        said = " ".join(message for _, message in report["problems"])
        self.assertIn("45%", said)
        self.assertIn("https://example.org/b", said)
        self.assertIn("jo@example.com", said)
        self.assertNotIn("12", said.replace("45%", ""))

    def test_a_number_can_be_allowed_and_a_dropped_number_is_only_caught_by_keep(self):
        item = fixture({"new_numbers_allowed": ["3"], "keep": ["12 members"]})
        self.assertEqual(cp.score(item, "We ran a 3 week pilot with 12 members in March.")["problems"], [])
        report = cp.score(item, "We ran a pilot in March.")
        self.assertEqual(report["problems"], [(cp.FACTS, 'Missing: "12 members"')])

    def test_a_fact_that_went_missing_and_a_claim_that_was_never_made(self):
        item = fixture({"keep": ["12 members", ["in March", "last March"]], "never": ["proved", "valid*"]})
        report = cp.score(item, "The pilot Proved it and was validated by members.")
        self.assertEqual(groups(report), {cp.FACTS})
        said = [message for _, message in report["problems"]]
        self.assertIn('Missing: "12 members"', said)
        self.assertIn('Missing: "in March" (or "last March")', said)
        self.assertIn('Says something the source never said: "proved"', said)
        self.assertIn('Says something the source never said: "valid*"', said)

    def test_phrases_match_whole_words_whatever_the_case_or_the_quote_marks(self):
        item = fixture({"keep": ["It's fine"], "never": ["am", "confident"]})
        report = cp.score(item, "We ran a pilot with 12 members in March, an example programme. "
                                "It\u2019s fine. See https://example.org/a.")
        self.assertEqual(report["problems"], [])
        self.assertIn(cp.FACTS, groups(cp.score(item, "It's fine. I AM sure.")))

    def test_a_gap_note_is_not_a_claim(self):
        item = fixture({"never": ["five years"], "habits": ["testament"]})
        report = cp.score(item, "We ran a pilot with 12 members in March. [ADD: whether you have five years, "
                                "a testament to 9 things] See https://example.org/a.")
        self.assertEqual(report["problems"], [])

    def test_a_missed_ai_habit(self):
        item = fixture({"habits": ["Moreover", "seamless*", "\U0001F680"]})
        report = cp.score(item, "Moreover, we ran a seamlessly smooth pilot \U0001F680 with 12 members in March.")
        self.assertEqual(groups(report), {cp.HABITS})
        self.assertEqual(len(report["problems"]), 3)

    def test_a_lost_voice(self):
        item = fixture({"voice_keep": ["booking page"], "voice_never": ["reservation screen"],
                        "counts": {"\u2014": [1, 1]}, "longest_sentence_at_least": 12})
        report = cp.score(item, "We ran it. The reservation screen won. It was good. It was fast.")
        self.assertEqual(groups(report), {cp.VOICE})
        said = " ".join(message for _, message in report["problems"])
        self.assertIn("booking page", said)
        self.assertIn("reservation screen", said)
        self.assertIn("\u2014", said)
        self.assertIn("longest sentence", said)
        good = ("We ran a pilot on the booking page \u2014 it took a week and it showed us "
                "where people stopped and went away.")
        self.assertEqual(cp.score(item, good)["problems"], [])

    def test_text_that_should_be_left_alone(self):
        item = fixture({"unchanged": True})
        same = "We ran a pilot with 12   members in March.\nSee https://example.org/a."
        self.assertEqual(cp.score(item, same)["problems"], [])
        report = cp.score(item, "We ran a trial with 12 members in March. See https://example.org/a.")
        self.assertEqual(groups(report), {cp.VOICE})

    def test_weaker_habits_only_count_as_a_cluster(self):
        item = fixture({"clusters": [["steady", "dependable", "thoughtful", "meaningful"]]})
        two = "We ran a steady, dependable pilot with 12 members in March. See https://example.org/a."
        self.assertEqual(cp.score(item, two)["problems"], [])
        three = "We ran a steady, dependable, thoughtful pilot with 12 members in March. See https://example.org/a."
        report = cp.score(item, three)
        self.assertEqual(groups(report), {cp.HABITS})
        self.assertEqual(len(report["problems"]), 1)
        for word in ("steady", "dependable", "thoughtful"):
            self.assertIn(word, report["problems"][0][1])
        self.assertNotIn("meaningful", report["problems"][0][1])

    def test_a_web_address_or_a_hyphenated_word_counts_as_one_word(self):
        text = "Kit's talk on a two-second glance is at kit.example.com."      # nine words, as a person counts
        item = fixture({"max_words": 9}, source=text, good=text)
        self.assertEqual(cp.score(item, text)["problems"], [])
        item = fixture({"max_words": 8}, source=text, good=text)
        report = cp.score(item, text)
        self.assertEqual(groups(report), {cp.SHAPE})
        self.assertIn("9 words", report["problems"][0][1])

    def test_too_long_and_hidden_characters(self):
        item = fixture({"max_words": 5})
        report = cp.score(item, "We ran a pilot with 12 members in\u200b March.")
        self.assertEqual(groups(report), {cp.SHAPE, cp.HIDDEN})


class ReadingResults(unittest.TestCase):
    def test_wrappers_footers_and_skipped_lines_are_left_out(self):
        item = fixture({"skip_lines": ["Time:"], "max_words": 14})
        for raw in ("```text\nWe ran a pilot with 12 members in March.\n```\n",
                    "> We ran a pilot with 12 members in March.\n>\n> See https://example.org/a.\n",
                    "Time: 3 minutes. About 390 words.\nWe ran a pilot with 12 members in March.\n\n"
                    "---\nWords: 212\nGaps: [ADD: the 2nd date]\n"):
            with self.subTest(raw=raw[:12]):
                self.assertEqual(cp.score(item, raw)["problems"], [])

    def test_a_heading_inside_a_text_block_stays_in_the_text(self):
        item = fixture({}, source="## A heading\n\nWe ran a pilot.", good="## A heading\n\nWe ran a pilot.")
        self.assertEqual(item["sections"]["Input"], "## A heading\n\nWe ran a pilot.")

    def test_a_rule_line_inside_the_text_is_kept(self):
        prepared = cp.prepare("First part.\n\n---\n\nSecond part with 7 things.\n", [])
        self.assertIn("Second part with 7 things.", prepared)


class Examples(unittest.TestCase):
    def test_the_task_handed_to_an_app_gives_nothing_away(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "tasks"
            result = run(["--inputs", str(target)])
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8"))
            names = sorted(p.name for p in target.iterdir())
            self.assertEqual(names, sorted(f"{item['name']}.md" for item in cp.load_fixtures()))
            for path in target.iterdir():
                text = path.read_text(encoding="utf-8")
                for secret in ("Expected flags", "acceptable result", "Pass if", "must fail", "## Checks",
                               "read_yourself", "Fixture"):
                    self.assertNotIn(secret, text, path.name)
            task = (target / "over-correction.md").read_text(encoding="utf-8")
            self.assertIn("booking page", task)                 # the made-up voice file excerpt
            self.assertIn("reservation screen", task)           # the rewrite to review
            self.assertIn("session recordings", task)           # the person's draft
            again = run(["--inputs", str(target)])
            self.assertEqual(again.returncode, 2)
            self.assertIn("already", again.stderr.decode("utf-8"))

    def test_the_voice_file_lines_are_read_with_their_sub_points(self):
        item = fixture({})
        self.assertEqual(item["voice"], "*My rules:* plain.\n  - Second line of the excerpt.")

    def test_broken_examples_are_explained(self):
        with self.assertRaises(cp.FixtureError) as caught:
            cp.parse_fixture("test", "# Fixture: test\n\n## Input\n\n```text\nHello.\n```\n")
        self.assertIn("## Checks", str(caught.exception))
        with self.assertRaises(cp.FixtureError) as caught:
            fixture({"keeps": ["a"]})
        self.assertIn("keeps", str(caught.exception))
        with self.assertRaises(cp.FixtureError) as caught:
            fixture({"good": ["No such section"]})
        self.assertIn("No such section", str(caught.exception))
        with self.assertRaises(cp.FixtureError) as caught:
            fixture({"clusters": ["steady", "dependable"]})
        self.assertIn("clusters", str(caught.exception))

    def test_an_example_whose_good_result_fails_is_reported(self):
        item = fixture({"keep": ["April"]})
        problems = cp.self_test([item])
        self.assertEqual(len(problems), 1)
        self.assertIn("One acceptable result", problems[0])
        item = fixture({})                                       # nothing would catch the unedited input
        problems = cp.self_test([item])
        self.assertEqual(len(problems), 1)
        self.assertIn("Input", problems[0])


if __name__ == "__main__":
    unittest.main()
