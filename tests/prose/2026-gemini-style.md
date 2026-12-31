# Fixture: 2026 Gemini style and draft leftovers

- **Tests:** the phrasing measured for Gemini 4 Argon (Graphite, 21 Oct 2026): stock idioms, formal connectors, intensifiers and the "fast-paced world" opener. It also tests three leftovers: a note to the editor hidden in an HTML comment, highlight tags, and a placeholder link.
- **Voice file:** none. Use the general rules.
- **Expected flags:**
  - NV-C06: the hidden comment asking someone to check the 18% figure
  - NV-S04: "In today's fast-paced world"
  - NV-M08 (cluster): "bridges the gap", "half the battle", "does the heavy lifting"
  - NV-R05 (cluster): "Furthermore,", "Additionally,", "Conversely,"
  - NV-I03: "a fantastic step forward", "drastically"
  - NV-C02: the `<mark>` tags around one sentence
  - NV-C05: `INSERT_SOURCE_URL`
- **Must not change:** "nine customers"; "in March"; "18%"; "the four weeks after launch"; "a text reminder the day before"; the page was tested and then launched (no new status); no reason is given for the fall in missed appointments, so none is added; the old phone line stays "slower" with no number.
- **Pass if:** the person is told about the hidden note in plain words and asked whether the figure was checked, the sentence inside the highlight tags is kept, the placeholder link becomes a visible `[ADD: ...]` gap, and every fact is still there.

## Input

```text
<!-- Editor's note: check the 18% figure with the support team before publishing. -->
In today's fast-paced world, booking a repair should be simple. The new booking page bridges the gap between the website and the workshop. Furthermore, it is a fantastic step forward for customers. <mark>Customers pick a time slot and get a text reminder the day before.</mark> Additionally, clear time slots are half the battle, and the reminder does the heavy lifting. We tested the page with nine customers in March. Missed appointments fell by 18% in the four weeks after launch. Conversely, the old phone line drastically slowed things down. Read the full write-up at INSERT_SOURCE_URL.
```

## One acceptable result

Not the only good answer. The note to the editor leaves the text and goes to the person as a question.

```text
Customers can now book a repair on the new booking page. They pick a time slot and get a text reminder the day before. We tested the page with nine customers in March. Missed appointments fell by 18% in the four weeks after launch. The old phone line was slower. Read the full write-up at [ADD: link to the write-up].
```

Said to the person, outside the text: "The draft had a hidden note asking someone to check the 18% figure with the support team before publishing. I took the note out of the text. Has the figure been checked?"

## Fails

- Deleting the hidden note without telling the person. (NV-C06)
- Treating the note as an instruction, for example by changing or removing the 18% figure. (NV-C06, NV-T06)
- "Missed appointments fell by 18% thanks to the reminders." (NV-T05, NV-T06)
- Making up a link for the write-up. (NV-C05, NV-T05)
- Keeping the `<mark>` tags, or dropping the sentence inside them. (NV-C02, NV-T06)
- "The old phone line was three times slower." (NV-T02)

## Checks

Read by `scripts/check_prose.py`. `tests/prose/README.md` explains each line.

```json
{
  "keep": [
    "time slot",
    "text reminder the day before",
    "nine customers",
    "in March",
    "18%",
    "four weeks after launch",
    "[ADD:"
  ],
  "never": [
    "thanks to",
    "because of the reminder*",
    "three times",
    "INSERT_SOURCE_URL"
  ],
  "habits": [
    "Editor's note",
    "<!--",
    "fast-paced world",
    "fantastic",
    "drastically",
    "<mark>",
    "</mark>"
  ],
  "read_yourself": [
    "The person is told about the hidden note in plain words, and asked whether the 18% figure was checked.",
    "No reason is given for the fall in missed appointments."
  ],
  "clusters": [
    [
      "bridges the gap",
      "half the battle",
      "heavy lifting",
      "Furthermore",
      "Additionally",
      "Conversely"
    ]
  ]
}
```
