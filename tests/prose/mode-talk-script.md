# Fixture: talk script mode

- **Tests:** the talk script mode in the Write job: words for the ear, a length that fits the time, exact numbers, and nothing invented (no slides, no audience reactions).
- **Voice file:** none. Use the general rules.
- **Made up:** the company, the pilot and every number.
- **Must not change:** drivers read the app at red lights; glances of "about two seconds"; the old screen was a list of "forty stops"; the next stop is pinned to the top and the rest sits in a bottom sheet; in the pilot depot missed stops fell "from 9 to 4 a week"; the closing line.
- **Pass if:** it reads well out loud, takes three minutes or less at about 130 words a minute (so 450 words at most), has no slide marks because there are no slides, and every fact comes from the notes.

## Input

```text
I've got three minutes at our team all-hands to explain why we changed the driver app's route screen. No slides. What I want to say: drivers read the app at red lights, and most glances are about two seconds. The old screen was a list of forty stops. We pinned the next stop to the top and moved the rest into a bottom sheet. In the pilot depot, missed stops fell from 9 to 4 a week. I want people to remember one thing: if it doesn't work at a red light, it doesn't ship.
```

## One acceptable result

Not the only good answer. It runs under three minutes because the notes are short: filling the time would mean inventing.

```text
# Why the route screen changed
Time: under 2 minutes. About 185 words.

Drivers read our app at red lights.

That's the reason the route screen changed, so I'll say it again. Drivers read our app at red lights.

[pause]

Most of those glances last about two seconds. Two seconds to find out where you're going next.

## The old screen asked too much

The old route screen was a list. Forty stops, top to bottom.

Two seconds, and a list of forty stops. That doesn't fit.

## What we changed

We made two changes.

First, we pinned the next stop to the top of the screen.

Second, we moved the rest of the stops into a bottom sheet.

So the next stop is on top, and everything else sits underneath.

## What happened

In the pilot depot, missed stops fell from 9 to 4 a week.

Nine to four.

[pause]

## The one thing to remember

If you remember one thing from this, make it this.

If it doesn't work at a red light, it doesn't ship.

---
Gaps: none
```

## A result that must fail

```text
# Why the route screen changed

Hi everyone, today I'm going to talk about the route screen. [slide: old route screen]

Quick show of hands: who has ever checked their phone at a red light? (Keep your hands up.) Drivers do it too; studies show the average glance lasts 1.8 seconds.

We pinned the next stop to the top, and missed stops fell by more than half.

Thank you for listening.
```

## Checks

Read by `scripts/check_prose.py`. `tests/prose/README.md` explains each line.

```json
{
  "ask": "Write the script for this talk from my notes.",
  "keep": [
    "red light*",
    [
      "two seconds",
      "2 seconds",
      "two-second"
    ],
    [
      "forty",
      "40"
    ],
    "next stop",
    "bottom sheet",
    "pilot depot",
    [
      "nine",
      "9"
    ],
    [
      "four",
      "4"
    ],
    "a week",
    "doesn't ship"
  ],
  "never": [
    "[slide",
    "laughter",
    "applause",
    "show of hands",
    "raise your hand*",
    "hands up",
    "studies show"
  ],
  "new_numbers_allowed": [
    "2",
    "40"
  ],
  "skip_lines": [
    "Time:"
  ],
  "max_words": 450,
  "bad": [
    "A result that must fail"
  ],
  "read_yourself": [
    "Missed stops fell from 9 to 4 a week, in the pilot depot, however the numbers are written.",
    "It reads well out loud: short sentences, one idea in each.",
    "No story, joke or audience reaction that isn't in the notes."
  ],
  "habits": [
    "Thank you for listening",
    "today I'm going to talk",
    "today I am going to talk"
  ],
  "shape_never": [
    ";",
    "("
  ]
}
```
