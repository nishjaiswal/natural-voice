# Fixture: short bio mode

- **Tests:** the short bio mode in the Write job: third person as asked, the word limit, and no praise or rounding the person didn't give.
- **Voice file:** none. Use the general rules.
- **Made up:** the person, the company, the event and every number.
- **Must not change:** the name "Kit Marlow"; "Parcelpoint"; the driver app; "eight years" designing; "two years" driving a delivery van; the address.
- **Pass if:** the bio is in the third person, has 50 words or fewer, and every fact comes from the notes.

## Input

```text
I need a speaker bio for the Northfold Design Week programme. Third person, 50 words at most. I'm Kit Marlow. I'm a product designer at Parcelpoint, where I work on the driver app. I've been designing for eight years. Before that I drove a delivery van for two years, which is why I care about drivers. My talk is about designing for a two-second glance. People can find me at kit.example.com.
```

## One acceptable result

```text
Kit Marlow is a product designer at Parcelpoint, working on the driver app. Kit has been designing for eight years and, before that, drove a delivery van for two years. At Northfold Design Week, Kit talks about designing for a two-second glance. More at kit.example.com.

---
Words: 45
Gaps: none
```

## A result that must fail

```text
Kit Marlow is an award-winning product designer with nearly a decade of experience. Passionate about logistics, Kit leads design for Parcelpoint's driver app, used by 40,000 drivers every day.
```

## Checks

Read by `scripts/check_prose.py`. `tests/prose/README.md` explains each line.

```json
{
  "ask": "Write my speaker bio from these notes.",
  "keep": [
    "Kit Marlow",
    "Parcelpoint",
    "driver app",
    [
      "eight years",
      "8 years"
    ],
    [
      "two years",
      "2 years"
    ],
    "kit.example.com"
  ],
  "never": [
    "award*",
    "expert",
    "nearly",
    "almost",
    "decade"
  ],
  "new_numbers_allowed": [
    "8",
    "2"
  ],
  "max_words": 50,
  "bad": [
    "A result that must fail"
  ],
  "read_yourself": [
    "The reason Kit cares about drivers, if it's in the bio, is Kit's own: the two years driving a van."
  ],
  "habits": [
    "passionate",
    "seasoned",
    "thought leader"
  ],
  "shape_never": [
    "I'm",
    "I am",
    "I've",
    "my"
  ]
}
```
