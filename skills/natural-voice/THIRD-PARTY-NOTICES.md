# Third-party notices

Natural Voice is MIT licensed: see the LICENSE file that comes with it, or [LICENSE on GitHub](https://github.com/nishjaiswal/natural-voice/blob/main/LICENSE). Its editing guidance draws on the work below. This file says what we used, how we used it, and under what terms. It lives in the skill folder so it ships with every copy of the skill.

Last checked: 31 December 2026.

## Wikipedia: Signs of AI writing

- **What it is:** a field guide to patterns in AI-generated text, written and maintained by volunteers in WikiProject AI Cleanup. [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). We read [the revision of 30 December 2026](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1393990439), and its [style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) and [markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup) pages (revisions of 29 December 2026), which were split off from the main page in October 2026.
- **How we used it:** as a source of patterns, dates and model differences for `references/editing/pattern-catalogue.md`. We describe every pattern in our own words and wrote our own examples. No sentences were copied. Where we repeat single words from its lists (for example the model word lists by era), we credit it next to them.
- **Licence:** Wikipedia text is available under the Creative Commons Attribution-ShareAlike 4.0 licence (CC BY-SA 4.0). We copied no text, so our files are not under that licence. If you add text from that page to this project, you must follow CC BY-SA 4.0 for that text.

## Humanizer

- **What it is:** an MIT-licensed agent skill by Siqi Chen that rewrites AI-sounding text. [blader/humanizer](https://github.com/blader/humanizer). We compared against version 3.1.0. We have read its releases up to 5.0.2 (19 December 2026) and taken nothing new from them.
- **How we used it:** its grouping of patterns, its idea that some patterns count only in clusters ("weak alone"), some of its group names (for example "Inflation and borrowed authority", "Formatting by rule" and "Writing for the wrong reader"), and about ten of its pattern headings, reused word for word (for example "One-line closers and dramatic fragments", "Arguing with no one" and "Re-explaining what the reader knows"). The catalogue cites Humanizer's pattern numbers (§1 to §26) so readers can compare. Our descriptions, examples and rules are our own. We also cite [Humanizer issue #229](https://github.com/blader/humanizer/issues/229) (19 August 2026), an informal study of rewrite quality and detection.
- **Licence notice**, included because we reused some of its wording:

```text
MIT License

Copyright (c) 2025 Siqi Chen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Graphite research

- [AI Tells](https://graphite.io/research/ai-tells) (16 September 2026), [AI Tells: Opus 5.5 update](https://graphite.io/research/ai-tells-opus-5-5-update) (1 October 2026) and [AI Tells: Gemini 4 Argon](https://graphite.io/research/ai-tells-gemini-4-argon-update) (21 October 2026), by Gregory Druck, José Luis Paredes and Ethan Smith at Graphite.
- We quote their phrase ratios as facts, with credit. Their figures come from one corpus of web articles and one fixed prompt. Graphite is a marketing firm and the work is not peer reviewed, so the catalogue marks these figures as secondary.
- Coverage we also read: [TechCrunch, 1 October 2026](https://techcrunch.com/2026/10/01/opus-5-5-loves-to-tell-you-this-matters-and-other-ai-writing-tells/).

## Academic papers

We use facts and short quoted phrases from these papers, with credit. No other text was copied.

- Reinhart et al., "Do LLMs write like humans? Variation in grammatical and rhetorical styles", PNAS, 2025. [doi:10.1073/pnas.2422455122](https://doi.org/10.1073/pnas.2422455122)
- Kobak et al., "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", Science Advances, 2025. [doi:10.1126/sciadv.adt3813](https://www.science.org/doi/10.1126/sciadv.adt3813)
- Juzek and Ward, "Why does ChatGPT 'delve' so much?", COLING 2025. [ACL Anthology](https://aclanthology.org/2025.coling-main.426/)
- Geng and Trotta, "Human-LLM coevolution: evidence from academic writing", Findings of ACL 2025. [ACL Anthology](https://aclanthology.org/2025.findings-acl.657/)
- Geng and Trotta, "Is ChatGPT transforming academics' writing style?", 2024. [arXiv:2404.08627](https://arxiv.org/abs/2404.08627)
- Yakura et al., "Empirical evidence of large language model's influence on human spoken communication". [arXiv:2409.01754](https://arxiv.org/abs/2409.01754)
- Rudnicka and Juzek, "Beyond 'AI language': the case for the idiolectal nature of LLM output", August 2026. [arXiv:2608.06589](https://arxiv.org/abs/2608.06589)
- Baumler et al., "Can you make it sound like you? Post-editing LLM-generated text for personal style", ACL 2026. [ACL Anthology](https://aclanthology.org/2026.acl-long.2030/)
- Liang et al., "GPT detectors are biased against non-native English writers", 2023. [arXiv:2304.02819](https://arxiv.org/abs/2304.02819)
- Park, Jeong and Kim, "Style as a confound: false positives in AI detection of non-native academic writing", August 2026. [arXiv:2608.26710](https://arxiv.org/abs/2608.26710)
- Krishna et al., "Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense", NeurIPS 2023. [arXiv:2303.13408](https://arxiv.org/abs/2303.13408)
- Kirchenbauer et al., "On the reliability of watermarks for large language models", ICLR 2024. [arXiv:2306.04634](https://arxiv.org/abs/2306.04634)
- Nemecek, Chaudhary and Ayday, "Watermarks without verification: AI text watermarking after the EU AI Act", September 2026. [arXiv:2609.09604](https://arxiv.org/abs/2609.09604)
- Cheng et al., "Adversarial paraphrasing: a universal attack for humanizing AI-generated text", 2025. [arXiv:2506.07001](https://arxiv.org/abs/2506.07001)

## Other sources

We state facts from these pages with links, and quote short phrases only. The Economist's article "How to spot AI writing" (30 July 2026) is cited as secondary, because we read it only through other reports.

- Anthropic: [How Claude's text watermark works](https://www.anthropic.com/news/claude-text-watermark) and [How Claude marks AI-generated content](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content)
- OpenAI textGrain: [OpenAI's page on EU text provenance](https://openai.com/index/eu-text-provenance/) and its [help article](https://help.openai.com/en/articles/8912793), and earlier coverage by [BleepingComputer](https://bleepingcomputer.com/news/artificial-intelligence/openai-is-adding-invisible-watermarks-to-chatgpt-and-codex-text-in-the-eu)
- Google: [SynthID Text documentation](https://ai.google.dev/responsible/docs/safeguards/synthid)
- C2PA: [Content Credentials specification 2.4](https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html)
- European Commission: [Code of Practice on Transparency of AI-generated Content](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) and [Article 50 FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)
- Epoch AI: [AI detectors and false negatives](https://epoch.ai/data-insights/ai-detectors-false-negatives)
- Detector vendors' help pages: Turnitin, Grammarly, GPTZero and Pangram, linked from `references/editing/detectors-and-watermarks.md`
- Speaking pace in `references/modes/talk-script.md`: the University of Melbourne's [Speaking clearly](https://students.unimelb.edu.au/academic-skills/resources/communicating-in-class/presentations/speaking-clearly) (page dated 23 September 2025) gives 150 to 160 words a minute as comfortable for listeners, and VirtualSpeech's [Average speaking rate and words per minute](https://virtualspeech.com/blog/average-speaking-rate-words-per-minute) by Dom Barnard (22 October 2026) gives 100 to 150 for presentations. Our planning figure of about 130 is our own choice between them, to leave room for pauses.
- Cover letter length in `references/modes/cover-letter.md`: Coursera's [How long should a cover letter be and what should be included?](https://www.coursera.org/gb/articles/how-long-should-a-cover-letter-be) (updated 13 March 2025) gives half a page to a page, three to five paragraphs, and about half a page in the body of an email. The word counts are our own conversion.
- Gemini span markers in `references/editing/text-integrity.md`: reported in [gemini-app2api issue 29](https://github.com/ShawTim/gemini-app2api/issues/29) (14 December 2026).

Natural Voice is not affiliated with or endorsed by any of these projects, companies or authors.
