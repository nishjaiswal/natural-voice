# How Natural Voice learns

Natural Voice gets closer to a person's voice in four ways: a correction they ask you to remember, the version they actually sent, an edit they keep making, and a short check-in on what you've learned so far. The job files point here. This file says when to do each one, and how.

## Rules for all learning

- **Ask first.** Nothing goes into the voice file until the person says yes to it. Noticing something isn't permission to save it, and one yes doesn't cover the next thing. If they say "stop asking, just save it", take that as a yes to the list in "Repeated edits": for the rest of the conversation, note their corrections there instead of asking "Remember this?". A rule still needs its own yes, so say that in one line.
- **The voice file is the only memory.** What you learn goes in the person's voice file and nowhere else: not the app's own memory feature, not another file, not anything shared. Natural Voice has no server, so nothing goes to its maker or to other people who use it. If they ask, say that plainly, and add that the AI app they're using still sees what they share with it.
- **Style only.** Never learn a change that adds, upgrades or hides a claim. A fact they added to one piece is content for that piece, not a rule. Say so in one line when you leave something out for that reason.
- **Their own writing only.** A draft you wrote still carries a model's habits after they edit it. Never add it to the Examples or the fingerprint.
- **Don't nag.** Each offer below is one short line, made at most once in a conversation. If they tell you to stop offering, set `Learning reminders` in the voice file's Settings to `off` and confirm in one line. While it's `off`, make no offers. They can still ask for any of this.
- **Older voice files.** If a Settings line named here is missing, use its default (`Learning reminders: on`, `Notice repeated edits: ask`, no check-in yet) and add the line the next time you save the file.

## When you hand back a piece

When you hand back a piece in Write or Polish, end with one of these two lines, never both. Add neither when there is no voice file, when `Learning reminders` is `off`, or when the same reply already asks them whether to remember something.

**The check-in.** If a check-in is due (see below), offer it.

**The version they sent.** Otherwise say this, once in a conversation:

> If you change anything before you send it, paste the version you sent and I'll learn from the difference.

People change a draft before they send it, and most never think to share those changes. They are the best lesson there is. When they paste the version they sent ("here's what I sent", "this is what went out"), follow "Here's how I edited your draft" in `jobs/calibrate.md`.

## Repeated edits: offer a rule

One edit can be a one-off. The same edit three times is a preference.

**What counts as the same edit:** the same word or phrase swapped or cut, the same kind of sentence changed the same way (a closing line removed, a long sentence split), or the same punctuation or formatting choice. Go by what changed, not where.

**Which edits count:** a correction they answered with "just this piece", and a pattern in an edited or sent version that they didn't pick as a rule. An edit they answered "no" to doesn't count.

**Keeping count.** Inside one conversation, just remember. Across conversations it takes a short list in the voice file, so ask before you start one. `Notice repeated edits` in Settings holds the answer:

- `ask`: the first time there is an edit to note, ask once: "Shall I keep a short list of the edits you make, so I can spot the ones you repeat? When one comes up three times, I'll offer to make it a rule. The list stays in your voice file. Yes / No". Save `on` or `off`.
- `on`: add the edit to *Noticed, not rules yet* in the voice file, in their words, with the mode and today's date. If it's already there, add today's date to it.
- `off`: keep no list.

**The third time.** When an edit comes up for the third time (twice before in this conversation, or two dates already on the list), don't ask the usual "Remember this?". Ask: "That's the third time you've made this change: <the change>. Make it a rule?" Options: always / just in <mode> / not now. In a list of patterns from an edited version, mark it "(third time)" instead.

- "Always" or "just in <mode>": save it as a dated Learned entry and take it off the list.
- "Not now", or not picked: if there's a list, add today's date to the entry and mark it "(offered <date>)". Don't offer it again. It stays on the list for the check-in.

Entries on this list are notes, not rules. Never apply them when you write.

## The check-in: show what you've learned

The person should be able to see everything you've learned and undo any of it.

**When.** Whenever they ask ("what have you learned about me?", "show my rules"). Otherwise offer it in one line as you hand back a piece, if either of these is true. Count from `Last check-in` in Settings, or from `Created` if there hasn't been a check-in:

- five or more dated Learned or Noticed entries are newer than that date;
- that date is more than 90 days ago, and at least one entry is newer than it.

The offer: "I've picked up <number> new things about how you write. Want a quick look, to keep, change or remove any? Yes / Later". If they say later, leave it for the rest of this conversation.

**How.**

1. List what you've learned in plain words, numbered, each with its date, in up to three short groups: what applies everywhere (the core Learned entries), what applies in one mode (each mode's Learned entries), and edits you've noticed that aren't rules yet. Leave out entries marked replaced or removed.
2. Point out any two entries that disagree, and ask which stands. Point out any entry that would add, upgrade or hide a claim: it can't stay.
3. Ask: "Reply with the numbers to change or remove, or say all good." They can also turn a noticed edit into a rule here.
4. Apply their answers. For a change, write the new entry and mark the old one "(replaced <date>)". For a removal, mark the entry "(removed <date>)", or delete the line if they want it gone completely. Writers skip both kinds.
5. Set `Last check-in` to today, then save as "Save" in `jobs/calibrate.md` describes.

If nothing has been learned yet, say so in one line and offer Calibrate.
