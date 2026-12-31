# Research log

What each research check found, newest first. Each entry lists findings with their source and date, what was changed in the skill, and questions still open. The sources themselves are in `research/sources.md`. Older notes from before 1.0.0 are in `research/history/`.

## 2026-12-31: Refresh and new features for 1.1.0

The refresh below was prepared as 1.0.1. It ships in 1.1.0 together with new features, so there is no separate 1.0.1.

How it was checked: from a cloud session. Pages that refuse automated fetches (Wikipedia, OpenAI, Turnitin and most of the install guides) were read in a real browser. Where an automated fetch returned an old saved copy, the entry says so.

Findings:

- **Gemini 4 Argon has its own tells.** Graphite's third AI Tells study (21 October 2026, 9,973 matched topics, eleven models) found that Argon over-uses stock phrases: "bridges the gap" at 70 times the human rate, "fast paced world" 51, "half the battle" 37, "heavy lifting" 15, "crystal clear" 10 and "gold standard" 10. Together the six run at about 18 times the human rate, against 1.4 for Claude Opus 5.5 and 0.4 for GPT-6 Astra. Argon also brings back formal connectors ("furthermore" 24 times, in 45% of its articles; "conversely" 14; "additionally" 3.2) and intensifiers ("drastically" 12, "unmatched" 6.5, "fantastic" 4.2, "incredible" 2.6). A model judge scored its "mannered prose" at about 2.9 times the human score (Astra 1.2, Opus 5.5 1.6). Graphite counted 3,248 tells for Argon, 3,677 for Astra and 2,551 for Opus 5.5.
- **Dashes are still a faded sign, with one nuance.** Argon uses em dashes at 0.62 of the human rate, which is 38% fewer than people wrote before ChatGPT. That is about five times Astra's rate (0.12) and far above Opus 5.5 (0.005), so Argon has not dropped dashes almost completely as the other two have. Same Graphite study.
- **Wikipedia's Signs of AI writing changed a lot** (251 edits since 8 October; latest revision read 1393990439, 30 December 2026). Its markup signs moved to a page of their own on 23 October and its style signs on 31 October. Promotional language moved to the historical signs on 3 November. On 23 December the GPT-6 word list was withdrawn because its source did not contain the words. New or reshaped signs: notes to the editor left in HTML comments; claims that a subject has shaped a wider conversation; hedging split by era, with a mid-2026 form ("treated as X rather than Y", "does not establish", "should not be confused with") that it says was almost unknown before July 2026; placeholder dates and links; and Gemini text wrapped in highlight tags (`<mark>`), a leftover of its double-check feature.
- **A hidden trap on the Wikipedia page.** The page contains a section about "penguin comparisons" that is styled so people can't see it. It seems to be there to catch automated readers. It is not a real sign. Ignore it and never add it.
- **Humanizer is at 5.0.2** (19 December 2026). Version 4.0.0 (10 November) dropped its no-invention rule: where a text is generic, it now adds a specific detail it believes to be true. Versions 4.1.0 and 5.0.0 (both 13 December) added a GitHub skill install, leave more informal writing alone, keep dashes in number ranges, limit the scope to English and make one finished rewrite the default. The 5.0.0 notes tell users to check new facts before publishing. It still has 26 patterns.
- **Claude's watermark covers more models.** The Claude Help article now lists every current model and older ones back to the 4.5 family and Opus 3. For six older models it warns that the mark may be unreliable when sampling settings are changed. Detection is still a private preview. Read 31 December 2026 (the page shows no exact date).
- **Our OpenAI dates were wrong.** OpenAI's own page (5 October 2026, updated 2 and 8 December) says API developers could opt in from 5 October, and that ChatGPT and Codex text in the EU has been marked since 2 December. Customers on Azure, Amazon Bedrock and Vertex AI can opt in. On 8 December OpenAI published a longer paper and the textGrain code. Its help article adds detection figures for 24 EU languages (69.0% for Spanish down to 42.2% for Romanian, before a strength adjustment), says answers under about 200 tokens and code snippets need no mark, and asks people not to deliberately remove or tamper with provenance metadata, while saying good-faith processing is not barred.
- **The EU deadline has passed.** The extra time for systems already on the market ended on 2 December 2026. The Commission's FAQ (last updated 24 July 2026, in a copy saved 30 December) and its Code of Practice page (last updated 25 November 2026) show no other change.
- **Detectors.** Turnitin's FAQ still hides scores under 20% behind an asterisk. It reports an English model update in October 2026 and a 300-word minimum, and says it can flag text changed by "humaniser" tools (its own claim). Epoch AI's July study is unchanged. Pangram says its 4.1 model caught 99.02% of 2,341 Gemini 4 Argon outputs (2 November 2026, a vendor claim).
- **Model names.** OpenAI's models page names four families: Astra (flagship), Sol (everyday), Terra (fast) and Luna (smallest). The "mini" name is gone. Google's flagship is Gemini 4 Argon (generally available 13 October 2026), with Flash and Flash-Lite below it. Anthropic released Fable 5.2 and Mythos 5.2 on 9 November, and Opus 5.6 and Sonnet 5.6 on 21 December. Its family aliases are unchanged.
- **Agent Plugins is at 1.1.0.** It adds a portable `hooks.json`. A client must refuse a plugin that declares a version it doesn't support. OpenAI's, GitHub Copilot's and Grok Build's guides still show or ask for 1.0.0. Antigravity now loads Agent Plugins packages as well as its own format (1.0.0 in its app and command line, 1.1.0 in its app only), so our root `plugin.json` should load there. That has not been tested.
- **Apps moved or were renamed.** Cursor became Grok Build at the end of November 2026, and its plugin guide moved to docs.grok.com. Codex's skills guide moved to learn.chatgpt.com, its plugin guide to developers.openai.com/plugins, and Copilot's plugin page to a new address. Graphite's research moved from `/five-percent/research/` to `/research/`. The old addresses redirect.
- **Codex lists skills differently.** From Codex CLI 0.176.0 the model first sees skill names and locations only, not descriptions, unless a setting is changed. Whether Codex picks Natural Voice without being asked may now depend on the skill's name. Typing `$natural-voice` always works.
- **Manus** can now import a skill from a GitHub link, as well as from an uploaded zip.

Changed in the content refresh:

- Pattern catalogue: Argon figures added to NV-S03, NV-S04, NV-R03, NV-R05, NV-I03 and NV-H01. Two new patterns: NV-M08 (stock idioms) and NV-C06 (notes to the editor). Highlight tags added to NV-C02 and placeholder links to NV-C05. The mid-2026 hedges are dated in NV-M04. The unverified GPT-6 word list and its sentence-length claim are gone. Wikipedia credits point at the right pages. A new word-list row for Argon.
- Model tiers: OpenAI and Google family names.
- Detectors and watermarks: Claude's coverage, OpenAI's dates and details, the EU deadline in the past tense.
- README, platforms and the two plugin descriptions: Cursor is now Grok Build, the habit count is 36, and the watermark line is up to date.
- Third-party notices: dates, the Wikipedia revision, the third Graphite study and OpenAI's own pages.
- A new test text, `tests/prose/2026-gemini-style.md`.

Looked at and left alone:

- **Humanizer's add-a-detail rule.** It conflicts with our truth rules, so nothing from 4.0.0 or later was folded in.
- **Agent Plugins 1.1.0.** The root `plugin.json` stays on 1.0.0. Moving up could make Codex, Copilot or Grok Build refuse the plugin, and 1.1.0 only adds hooks, which we don't use.
- **Install steps.** Nobody has tested installs in Codex, Manus, Antigravity or Grok Build since these changes, so the README steps are the same apart from the new name.

Open questions:

- Does Codex still pick Natural Voice on its own now that it hides skill descriptions? This needs a real test in Codex.
- Do the install steps still work in Grok Build after the rename? This needs a real test.
- Is text from the Gemini API watermarked with SynthID, or only text in Google's own apps? (Carried over.)
- How strongly do providers' terms forbid removing marks, and does that affect editing tools like this one? OpenAI's help article is the first provider rule we have read ourselves. (Carried over.)
- What licence does unslop use? Its README says MIT, but we have not seen the licence file. (Carried over.)

Answered since last time:

- "Astra" is OpenAI's own name for its flagship GPT family.
- The GPT-6 word list never got a second source, and its only listing was withdrawn. It has been removed.
- Should the cleaning script remove `<mark>` tags? Yes, when asked to. See "Added for 1.1.0" below.

Read for the new features:

- **Gemini span markers.** An issue on the gemini-app2api project (number 29, opened 14 December 2026) shows Gemini output with `[span_0](start_span)` before a passage and `[span_0](end_span)` after it. Our catalogue already named the first form. One report, so watch for other forms.
- **Speaking pace.** The University of Melbourne's study skills page (dated 23 September 2025) says about 150 to 160 words a minute is comfortable for listeners. VirtualSpeech (Dom Barnard, 22 October 2026) gives 100 to 150 for presentations.
- **Cover letter length.** Coursera's guide (updated 13 March 2025) says half a page to a page, in three to five paragraphs, and about half a page in the body of an email. It gives no word counts.

Added for 1.1.0:

- **The cleaning script** (now 2.1.0) finds `<mark>` highlight tags. It keeps them by default, because a writer can add highlights on purpose, and removes them with `--remove-highlights`, keeping the words between them. The skill adds that option for ordinary writing and leaves the person's own highlights alone. Tags inside Markdown code are not counted. It also removes both forms of Gemini's span markers.
- **Learning** (`references/learning.md`): an invitation to paste the version that was sent, an offer to turn an edit made three times into a rule, and a check-in on what has been learned. Everything still needs a yes, and it all stays in the person's voice file. The numbers (three times; five new entries or 90 days) are our own starting points, not research.
- **Four modes:** newsletter, short bio, cover letter and talk script. The talk script plans for about 130 words a minute, our own choice between the two pace figures above. The cover letter's 200 to 400 words is our conversion of Coursera's page lengths.
- **Quality checks:** `scripts/check_prose.py`, checks in each file in `tests/prose/`, thirteen learning conversations in `tests/learning/scenarios.md`, and the maintainer command `/check-quality`.

What the first quality check found (31 December 2026). Helper agents stood in for an app: a smaller Claude model following the skill files, not a real install.

- **Example texts:** 11 of 13 passed. Both misses were one habit. With a "more than X, it's Y" line (NV-M02), the rewrite cut the first half and kept the second as a slogan. The released 1.0.0 did the same on the same two texts. NV-M02 now says that cutting only the first half isn't a fix. After that, all 13 passed. That includes a new sentence in `false-positives.md` where the comparison carries a fact and has to stay.
- **Checks that were too strict:** three, each stricter than the skill's own rules. A web address counted as three words. A single weak-alone phrase failed without a cluster (the new `clusters` line fixes that). The talk script accepted only one way of writing its numbers.
- **Learning conversations:** all 13 went as written, and nothing became a rule without a yes. Two wording changes followed. The invitation to paste the sent version is now left out when the same reply already asks about remembering something. "Stop asking, just save it" now counts as a yes to the list of noticed edits, never to rules.
- **Seen and left alone:** in `dash-voice-banned`, the reply kept the dash inside the quotation and said so, but offered to swap it for a comma, where the example expects an offer to paraphrase. The skill doesn't spell that offer out.

Open questions from the new features:

- Are three repeats, five new entries and 90 days the right numbers? They need feedback from real use.
- Do the default lengths in the new modes suit people? They rest on general guides, and a person's samples always win.
- Does Gemini leave other markers behind? We have one report of span markers.

Not checked this time: stop-slop, no-ai-slop, berenslab, slop-score, EQ-Bench, the arXiv searches, Anthropic's watermark post, Google's SynthID pages, the C2PA pages, GPTZero news, artificialintelligenceact.eu, promptfoo, the Claude app release notes, Claude Code's marketplace guide and Claude's guide to using skills. The Humanizer changelog and the Gemini pages came back as old saved copies.

## 2026-10-08: Initial research for 1.0.0

Findings:

- **Em dashes are now a historical sign.** Wikipedia's Signs of AI writing moved em dashes to its "historical indicators" on 7 October 2026 (latest revision read: 1379229123, 8 October). An em dash on its own is weak evidence. Source: Wikipedia page history.
- **Newest Claude tells.** Graphite's AI Tells update for Claude Opus 5.5 (1 October 2026, 9,974 topics) found em dashes down 99% from Opus 5 (0.015 against 2.92 per 1,000 words), but total tells down only 4%. New over-used phrases include "this matters" (116 times the human rate), "is more than a ... it" (98 times), "why ... matters" (92 times), "looking ahead the" (40 times) and "dependable" (23 times).
- **Humanizer 3.1.0** (28 September 2026) has 26 patterns, including a new one for replies that re-explain what the reader already knows. In its issue #229, a blind study preferred the rewritten text 16 out of 16 times on quality, but the rewrite did not change AI detection results. The maintainer added to the README that getting past detectors is not a goal.
- **Claude watermarks its text.** Anthropic's text watermark adapts SynthID-Text: it lives in word choices, not hidden characters, and a full rewrite removes it (announced 14 August 2026, updated 1 September 2026). Claude marks text from models launched since 2 August 2026. Detection access is limited. Sources: Anthropic news post and Claude Help article 16266773.
- **OpenAI marks text for EU users.** OpenAI started textGrain text provenance for EU users on 5 October 2026. Its pages refuse automated fetches, so they need a browser to re-check.
- **Google SynthID Text** is documented with clear limits. Whether text from the Gemini API is marked is still unclear.
- **EU AI Act Article 50** (transparency for AI-generated content) applies from 2 August 2026. Systems already on the market before then have until 2 December 2026. The Commission published its Article 50 guidelines and an FAQ on 20 July 2026. The Digital Omnibus did not delay Article 50. A Code of Practice on marking and labelling AI-generated content has signatories; how strongly it is worded still needs checking.
- **Detectors miss style imitation.** Epoch AI (15 July 2026) tested Pangram, GPTZero and Originality.ai. On 495 human passages they wrongly flagged 0, 0 and 3.84%. They caught almost all plainly prompted AI text, but missed 10.1%, 10.8% and 17.9% of AI text that imitated a real author's style, and about 26% of imitated scientific writing.
- **Agent Plugins 1.0.0** launched on 6 August 2026: a root `plugin.json` with a closed schema, skills in `skills/<name>/SKILL.md`. Clients include ChatGPT and Codex, Cursor, GitHub Copilot, Kiro and VS Code. Codex also reads `.agents/plugins/marketplace.json` and, as a fallback, `.claude-plugin/marketplace.json`.
- **Agents moved house.** Google moved Gemini CLI users to Antigravity (`agy`) in June 2026; `agy plugin import gemini` converts old extensions. Antigravity's own `plugin.json` schema is closed (name and description only), so it can't also be an Agent Plugins manifest. Windsurf is now part of Devin.
- **Claude Code packaging.** A `CLAUDE.md` at the plugin root makes `claude plugin validate --strict` fail, so ours lives at `.claude/CLAUDE.md`. Claude Code reads the version from `.claude-plugin/plugin.json` only; it must not be repeated in the marketplace entry.

Changed for 1.0.0: pattern catalogue, detector and watermark guidance, hidden-character cleaner and packaging for each app (see `CHANGELOG.md`).

Open questions:

- Is "Astra" the real name for GPT-6, or a nickname? Check OpenAI's own release notes before using it in `model-tiers.md`.
- The GPT-6 word list comes from a single source. Wait for a second source before adding it to the pattern catalogue.
- Is text from the Gemini API watermarked with SynthID, or only text in Google's own apps?
- How strong is the anti-circumvention clause in the EU Code of Practice, and does it affect editing tools like this one?
- What licence does unslop use? Don't borrow from it until that is clear.
