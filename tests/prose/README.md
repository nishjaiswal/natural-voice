# Example texts for checking the writing

Every file here is a made-up text for Natural Voice to work on, with notes on what a good result looks like. The people, companies and numbers are fictional.

Two readers use them:

- **A person.** Each file says what it tests, what should be flagged, what must not change, and shows one acceptable result.
- **`scripts/check_prose.py`.** It reads the `## Checks` block at the end of each file and scores a rewrite against it.

## Checking Natural Voice with them

```
python3 scripts/check_prose.py                    # do the examples agree with their own checks?
python3 scripts/check_prose.py --inputs FOLDER    # write each example's task into a new folder
python3 scripts/check_prose.py --results FOLDER   # score the rewrites saved in a folder
```

1. Run `--inputs` to get one task file per example. A task holds only what a person would give the app: the request, the voice file notes and the text. It doesn't say what is being tested.
2. Give each task's text to an AI app that has Natural Voice. Don't tell it the example's name, which says what is being tested. In Claude Code, the maintainer command `/check-quality` does steps 1 to 4 for you.
3. Save what comes back as `<example name>.txt` in one folder. Save the text only, not the app's messages.
4. Run `--results` on that folder.

The report sorts problems into five kinds: invented or changed facts, missed AI habits, a lost voice, a wrong shape, and hidden characters. A script can only compare exact details. It can't tell whether a rewrite reads well or keeps the meaning, so each example also lists what to read yourself.

The first command also runs with the script tests, so a pull request fails if an example and its checks disagree.

How Natural Voice learns is tested separately, with the made-up conversations in `tests/learning/scenarios.md`. A person or `/check-quality` reads those replies.

## What goes in `## Checks`

One json block. Every line is optional.

| Line | What it means |
|---|---|
| `ask` | What to say to the app. Left out, it is "Polish this." |
| `give` | The sections of the file the app is given, each with a label. Left out, it is the `## Input` text. |
| `source` | The section that holds the facts. Left out, it is `## Input`. |
| `good` | Sections whose text must pass. Left out, it is `## One acceptable result`. |
| `bad` | Sections whose text must be caught. Left out, it is `## Input`, because handing the text back untouched should fail. |
| `unchanged` | `true` when the text should come back exactly as it went in. |
| `keep` | Facts that must still be there. An entry can be a list, and then any one of them will do. |
| `never` | Claims the source never made. |
| `habits` | AI habits that must not be in the result. |
| `clusters` | Weaker habits that only count together. Each entry is a list of three or more. It is a problem when three or more from one list are left. |
| `voice_keep`, `voice_never` | The person's own wording that must stay, and wording they don't use. |
| `counts` | How many times a piece of text may appear, fewest then most: `{"—": [1, 1]}`. |
| `longest_sentence_at_least` | Catches a rewrite chopped into short sentences. |
| `shape_never`, `max_words` | Things that don't belong in this kind of piece, and its greatest length. |
| `new_numbers_allowed` | Numbers that may appear although the source spells them out ("six" written as "6"). |
| `skip_lines` | Lines to leave out of the check, by how they start (`"Time:"`). |
| `read_yourself` | What a person still has to judge. Shown with every result. |

Phrases match whole words, in capitals or not. End one with `*` to match longer words too: `seamless*` finds "seamlessly". Words inside an `[ADD: ...]` gap don't count as claims. New numbers, links and email addresses are always reported.

## Adding an example

Copy a file, change the text and write its checks. Then run `python3 scripts/check_prose.py`. It says so if the good result fails, or if the text that should fail gets through. Keep everything made up: no real people, clients or writing samples.
