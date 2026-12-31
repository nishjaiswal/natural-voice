# Changelog

What changed in each release of Natural Voice, newest first. Version numbers follow the rule in `scripts/bump_version.py`: the last number for content refreshes and fixes, the middle number for new features.

## 1.0.1 (2026-12-31)

A content refresh. The commands and your voice file work exactly as before.

- New habits from Google's latest model, Gemini 4 Argon: stock phrases such as "bridges the gap" and "half the battle", a return of "furthermore", and words like "fantastic" and "drastically". They are in the pattern list with their measured rates.
- Two new patterns: stock idioms (NV-M08), and notes to the editor that an AI leaves inside a draft, often hidden in a comment (NV-C06). Natural Voice takes such a note out of the text and tells you what it said.
- More leftovers to look for: highlight tags left behind by Gemini, and placeholder links.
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
