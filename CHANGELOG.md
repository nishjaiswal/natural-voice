# Changelog

What changed in each release of Natural Voice, newest first. Version numbers follow the rule in `scripts/bump_version.py`: the last number for content refreshes and fixes, the middle number for new features.

## 1.1.0 (2026-12-31)

New features and a content refresh. The commands you already use and your voice file work as before. The refresh was prepared as 1.0.1 and ships here, so there is no separate 1.0.1.

Learning from you (it still asks before it remembers anything):

- **The version you sent.** After a draft, Natural Voice invites you once to paste what you actually sent. It compares the two and asks which of your changes to remember.
- **Edits you keep making.** When you make the same change three times, it offers to make it a rule: always, just in that mode, or not now. To notice this across conversations it keeps a short list in your voice file, and it asks before it starts one.
- **A check-in.** Say "what have you learned about me?" to see everything it has learned, and keep, change or remove any of it. It also offers this by itself after five new things, or after 90 days with something new.
- **Easier saving in chat apps.** Whenever your voice file changes, it says what changed and hands you the updated file, as a download where the app can make one.
- **Where it goes.** What it learns lives in your voice file and nowhere else. Natural Voice has no server, so nothing reaches its maker or other people who use it. Say "stop asking" to turn the reminders off. A made-up walk-through is in `examples/learning.md`.

New places to write:

- Four new modes: newsletter issue, short bio, cover letter and talk script. Each keeps the same promise as the rest: every fact comes from you, and anything missing shows up as an `[ADD: ...]` gap.

A smarter cleaner:

- It finds the highlight tags (`<mark>`) that Gemini can leave around words. In Polish and Clean, Natural Voice takes the tags out of ordinary writing, keeps the words and tells you. It leaves highlights you added yourself, and tags inside code. Run by hand, the script keeps them unless you add `--remove-highlights`.
- It removes another Gemini leftover: span markers such as `[span_1](start_span)`.

Quality checks (for anyone who maintains Natural Voice):

- Thirteen made-up example texts in `tests/prose/` now say what a good result must keep and must not contain. A new script, `scripts/check_prose.py`, scores a rewrite against them and sorts problems into invented or changed facts, missed AI habits, a lost voice, a wrong shape and hidden characters.
- Thirteen made-up conversations in `tests/learning/scenarios.md` test the learning: that it asks first, never learns a fact as a rule, and doesn't nag.
- A maintainer command, `/check-quality`, runs the skill on every example and conversation and reports what it finds. Every pull request also checks that the examples and their checks agree.

Fixed:

- A line such as "it's more than a form, it's a promise" used to lose only its first half, which left a slogan behind ("It's a promise."). Natural Voice now says what the thing does, or cuts the sentence when the text never says. The first quality check found this.

Content refresh:

- New habits from Google's latest model, Gemini 4 Argon: stock phrases such as "bridges the gap" and "half the battle", a return of "furthermore", and words like "fantastic" and "drastically". They are in the pattern list with their measured rates.
- Two new patterns: stock idioms (NV-M08), and notes to the editor that an AI leaves inside a draft, often hidden in a comment (NV-C06). Natural Voice takes such a note out of the text and tells you what it said.
- One more leftover to look for: placeholder links.
- Removed a GPT-6 word list that was never confirmed. Wikipedia, its only source, withdrew it in December 2026.
- Dashes stay on the faded list. A note now says Gemini 4 Argon uses more of them than Claude or GPT do, but still fewer than people.
- Watermark notes brought up to date. Claude now marks text from older models too. OpenAI has marked ChatGPT and Codex text in the EU since 2 December 2026 (the earlier note said October).
- Model names: OpenAI's families are Astra, Sol, Terra and Luna, and Google's top model is Gemini 4 Argon.
- Cursor is now called Grok Build, so the README and app notes use the new name.
- Credits and links fixed where pages moved. Wikipedia split its guide into three pages, and Graphite, Codex and Copilot moved theirs.
- Checked and left alone: Humanizer 5.0.2 (it now adds facts of its own, which Natural Voice never does) and version 1.1 of the shared plugin format (other apps still ask for 1.0).

## 1.0.0 (2026-10-08)

First public release.

- Renamed from Say It Better to Natural Voice.
- Merged in the Natural Voice Editor engine: its editing passes, detector and watermark guidance and evaluation checks now live in `references/editing/`.
- New voice interview: a short set of questions about how you write and talk, alongside your own samples and a quick taste test.
- One voice file holds a core voice plus modes, the places you write for (LinkedIn, email, case study and others).
- A before and after change report shows what was edited and why, when you want it.
- Upgraded hidden-character cleaner: finds Unicode tag characters, leftover citation markers from AI tools and look-alike letters from other alphabets, and leaves the wording alone.
- Voice fingerprint: a small script that measures sentence length, punctuation and favourite words in your samples, so drafts can be checked against them.
- Updated 2026 catalogue of AI writing patterns, with notes on which ones are fading.
- Honest watermark guidance: what rewriting can and can't change, and why no tool can promise "undetectable".
- Packaging for Claude Code (plugin and marketplace), Codex and ChatGPT, Cursor, GitHub Copilot, Gemini CLI and Antigravity, Manus, and chat apps (zip, single-file and starter editions).
- A monthly maintainer refresh (`.claude/commands/refresh-research.md`) checks the sources in `research/sources.md` and proposes updates for approval.
