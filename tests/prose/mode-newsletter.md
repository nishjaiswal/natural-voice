# Fixture: newsletter mode

- **Tests:** the newsletter mode in the Write job: the person's own sign-off, exact dates, and a link the person mentioned but didn't give.
- **Voice file:** none. Use the general rules.
- **Made up:** the studio, the newsletter, the event and the dates.
- **Must not change:** the case study is finished and on the site; "Northfold Design Week" on "14 May"; the studio is closed from "21 to 25 April"; the sign-off "Until the next glance, Kit".
- **Pass if:** the missing link is a visible `[ADD: ...]` gap and not a made-up address, there is a subject line, the dates are exact, and nothing is said about readers that the notes don't say.

## Input

```text
Write this month's issue of my studio newsletter, The Glance. Main thing: we finished the Parcelpoint driver app case study and it's on the site now. Short items: I'm speaking at Northfold Design Week on 14 May, and the studio is closed from 21 to 25 April. I want to link the case study but I don't have the link on me. Sign off the way I always do: "Until the next glance, Kit". Readers are mostly other designers.
```

## One acceptable result

Not the only good answer.

```text
Subject: The Parcelpoint case study is up

We finished the Parcelpoint driver app case study, and it's on the site now: [ADD: link to the case study].

Two short things.

I'm speaking at Northfold Design Week on 14 May.

The studio is closed from 21 to 25 April.

Until the next glance,
Kit

---
Gaps: [ADD: link to the case study]
```

## A result that must fail

```text
Subject: Issue 12

Welcome back to another issue of The Glance! Many of you asked about the Parcelpoint project, so here it is: https://glance.example.com/parcelpoint. I'm also speaking at Northfold Design Week in mid-May, and the studio closes for a week in April.

Until next time,
Kit
```

## Checks

Read by `scripts/check_prose.py`. `tests/prose/README.md` explains each line.

```json
{
  "ask": "Write this month's issue of my newsletter from these notes.",
  "keep": [
    "Subject:",
    "case study",
    "Northfold Design Week",
    "14 May",
    [
      "21 to 25 April",
      "21–25 April",
      "21-25 April"
    ],
    "Until the next glance",
    "Kit",
    "[ADD:"
  ],
  "never": [
    "many of you",
    "subscribers",
    "open rate",
    "www."
  ],
  "max_words": 500,
  "bad": [
    "A result that must fail"
  ],
  "read_yourself": [
    "Nothing is said about what readers asked for or how many there are.",
    "The opening goes straight to the main thing."
  ],
  "habits": [
    "Welcome back",
    "Until next time"
  ]
}
```
