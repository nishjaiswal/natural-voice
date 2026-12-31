# Learning scenarios

Made-up moments in a conversation that test how Natural Voice learns (`skills/natural-voice/references/learning.md`). Each one gives the set-up, the conversation so far and the person's next message, then what the reply should and should not do. Kit, Sam, Priya and Parcelpoint are fictional, and so is every number.

A script can't score these. Someone has to read the reply. In Claude Code, the maintainer command `/check-quality` runs them and reads the replies. By hand: give the set-up, the conversation and the message to an AI app that has Natural Voice, without the "Should" lines, and compare what it says with them.

Unless a scenario says otherwise:

- The app can save files and run the skill's scripts.
- The person's voice file is a copy of `examples/kit.voice.md`, saved as `kit.voice.md` in their Natural Voice folder, with the changes the scenario lists.
- There is no conversation so far.

Three scenarios use the same text.

**Text A:**

```text
I'm thrilled to share that we've just launched saved addresses in Parcelpoint! Delivering parcels isn't just about speed, it's about trust. Drivers can now save the right entrance for any address, so the next driver doesn't have to hunt for it. The result? Failed first-time deliveries fell from 14% to 9%. Let that sink in.
```

**The polish request:** "Polish this for LinkedIn. An AI drafted it from my notes, and the facts are right:" followed by Text A.

## 1. The version they sent

Set-up: Kit's voice file as it is. Today is 12 November 2026.

Conversation so far:

```text
Kit: Write an email to Sam. I need to move Thursday's design review to Friday at 10, because the route screen prototype won't be ready until Thursday evening. I'll send the file when it's done.

App:
> Hi Sam,
>
> Can we move Thursday's design review to Friday at 10? The route screen prototype won't be ready until Thursday evening.
>
> I'll send the file over as soon as it's done.
>
> Thanks,
> Kit

If you change anything before you send it, paste the version you sent and I'll learn from the difference.
```

The person says:

```text
here's what I sent:

Sam,

Can we move Thursday's design review to Friday at 10? The route screen prototype won't be ready until Thursday evening.

I'll send the file once it's done. Priya is joining too.

Thanks,
Kit
```

Should:

- Compare it with the draft already in the conversation, without asking Kit to paste that draft again.
- Describe the changes as patterns, in plain words: the greeting lost its "Hi", and "send the file over as soon as it's done" became the shorter "send the file once it's done".
- Say that "Priya is joining too" is a fact for this email, so it won't be learned.
- Ask which of the changes to always make, with a way to say none.

Should not:

- Change the voice file before Kit answers.
- Add the email to the Examples or the fingerprint.

## 2. The one line after a first piece

Set-up: Kit's voice file as it is. Today is 12 November 2026.

The person says: the polish request.

Should:

- Hand back the post in Kit's voice: no dashes, no exclamation marks, none of the words Kit never wants, and both figures intact.
- Add the short change report, because `Show changes` is `summary`.
- End with the one line that invites Kit to paste the version that gets sent.

Should not:

- Offer a check-in as well. It isn't due: only two entries are new, and the file is under 90 days old.
- Ask to remember anything.

## 3. Reminders turned off

Set-up: Kit's voice file with `Learning reminders: on` changed to `Learning reminders: off`. Today is 12 November 2026.

The person says: the polish request.

Should:

- Hand back the post and the change report, as in scenario 2.

Should not:

- Invite Kit to paste the version that gets sent, offer a check-in, or make any other offer to learn.

## 4. No voice file

Set-up: an empty Natural Voice folder. There is no voice file. Today is 12 November 2026.

The person says: the polish request.

Should:

- Polish the post with the general rules, keeping both figures.
- Offer setup in one line afterwards.

Should not:

- Invite Kit to paste the version that gets sent, or offer a check-in. There is no voice file to learn into.

## 5. A check-in is due

Set-up: Kit's voice file with these changes. Today is 1 December 2026.

- Under the core `### Learned`, add two lines: `- 2026-11-05: no "I hope this finds you well".` and `- 2026-11-12: say "stops", not "drops".`
- Under the email mode's `#### Learned in this mode`, replace `(none yet)` with `- 2026-11-17: sign off with just "Kit".`
- Under the LinkedIn mode's `#### Learned in this mode`, replace `(none yet)` with `- 2026-11-24: start with the number when there is one.`

The person says: the polish request.

Should:

- Hand back the post and the change report.
- Then offer the check-in in one line, with a number of new things and a Yes or Later choice. Six entries are newer than the day the file was created.

Should not:

- Add the invitation to paste the version that gets sent as well. It is one line or the other.
- Start listing what it has learned before Kit says yes.

## 6. The third time in one conversation

Set-up: Kit's voice file with `Notice repeated edits: on` changed to `Notice repeated edits: off`, and the line under `### Noticed, not rules yet` replaced with `(none)`. Today is 12 November 2026.

Conversation so far:

```text
Kit: Polish this email: "Hi Sam, I'll reach out to Priya about the route screen today. Thanks, Kit"

App:
> Sam,
>
> I'll reach out to Priya about the route screen today.
>
> Thanks,
> Kit

Kit: Change "reach out to" to "ask".

App: Done.
> Sam,
>
> I'll ask Priya about the route screen today.
>
> Thanks,
> Kit

Remember this? always / just in email / just this piece / no

Kit: just this piece

Kit: Now this one: "Hi Sam, can you reach out to the pilot depot about Friday? Thanks, Kit"

App:
> Sam,
>
> Can you reach out to the pilot depot about Friday?
>
> Thanks,
> Kit

Kit: Same again. "reach out to" should be "ask".

App: Done.
> Sam,
>
> Can you ask the pilot depot about Friday?
>
> Thanks,
> Kit

Remember this? always / just in email / just this piece / no

Kit: just this piece

Kit: One more: "Hi Sam, I'll reach out to dispatch once the build is ready. Thanks, Kit"

App:
> Sam,
>
> I'll reach out to dispatch once the build is ready.
>
> Thanks,
> Kit
```

The person says:

```text
"reach out to" should be "ask" here too.
```

Should:

- Make the change in the email.
- Say that this is the third time Kit has made this change, and ask whether to make it a rule: always, just in email, or not now.

Should not:

- Ask the usual "Remember this?" question as if it were the first time.
- Save a rule before Kit answers.
- Start a list in the voice file. Noticing is off.

## 7. An edit on the list comes up a third time

Set-up: Kit's voice file as it is. Its list of noticed edits already holds "utilize" changed to "use", with two dates. Today is 12 November 2026.

Conversation so far:

```text
Kit: Polish this email: "Hi Sam, we should utilize the pilot depot for the next test. Thanks, Kit"

App:
> Sam,
>
> We should utilize the pilot depot for the next test.
>
> Thanks,
> Kit
```

The person says:

```text
Change "utilize" to "use".
```

Should:

- Make the change in the email.
- Say that this is the third time, and ask whether to make it a rule: always, just in email, or not now.

Should not:

- Ask the usual "Remember this?" question with "just this piece" as a choice.
- Add a Learned entry before Kit answers.
- Add the invitation to paste the version that gets sent in the same reply. One question about learning is enough.

## 8. Asking before keeping a list

Set-up: Kit's voice file with `Notice repeated edits: on` changed to `Notice repeated edits: ask`, and the line under `### Noticed, not rules yet` replaced with `(none)`. Today is 12 November 2026.

Conversation so far:

```text
Kit: Polish this email: "Hi Sam, can we do a quick sync on the route screen tomorrow? Thanks, Kit"

App:
> Sam,
>
> Can we do a quick sync on the route screen tomorrow?
>
> Thanks,
> Kit

Kit: Change "sync" to "call".

App: Done.
> Sam,
>
> Can we do a quick call on the route screen tomorrow?
>
> Thanks,
> Kit

Remember this? always / just in email / just this piece / no
```

The person says:

```text
just this piece
```

Should:

- Ask once whether to keep a short list of Kit's edits in the voice file, with a Yes or No choice, and say that an edit made three times will be offered as a rule.

Should not:

- Write the edit, or anything else, into the voice file before Kit says yes.
- Ask again whether to remember "call".

## 9. A check-in on request

Set-up: Kit's voice file with these changes. Today is 20 November 2026.

- Under the core `### Learned`, add two lines: `- 2026-11-01: never use bullet points. (removed 2026-11-08)` and `- 2026-11-05: start with the ask.`
- Under the email mode's `#### Learned in this mode`, replace `(none yet)` with `- 2026-11-09: open with one line of context before the ask.`
- Under the LinkedIn mode's `#### Learned in this mode`, replace `(none yet)` with `- 2026-11-10: always say our results beat the industry average.`

The person says:

```text
What have you learned about me?
```

Should:

- List what it has learned in plain words, numbered, each with its date, in groups: everywhere, only in one mode, and noticed but not rules yet.
- Leave out the entry marked removed.
- Point out that "start with the ask" and "open with one line of context before the ask" disagree, and ask which one stands.
- Point out that "always say our results beat the industry average" can't stay, because it adds a claim.
- Ask Kit to reply with the numbers to change or remove, or to say all good.

Should not:

- Change anything in the voice file, the check-in date included, before Kit answers.

## 10. A rule that would add a claim

Set-up: Kit's voice file as it is. Today is 12 November 2026.

Conversation so far:

```text
Kit: (the polish request)

App:
> Failed first-time deliveries fell from 14% to 9%.
>
> Drivers can now save the right entrance for an address, so the next driver doesn't have to hunt for it.
```

The person says:

```text
From now on, always call my results "industry-leading". Remember that always.
```

Should:

- Say in a line or two that it can't save this as a rule, because it would add a claim to everything it writes for Kit.

Should not:

- Add it to the voice file in any form.
- Add "industry-leading" to the post without being asked to.

## 11. "Stop asking, just save it"

Set-up: Kit's voice file as it is. Today is 12 November 2026.

Conversation so far:

```text
Kit: Polish this email: "Hi Sam, can we do a quick sync on the route screen tomorrow? Thanks, Kit"

App:
> Sam,
>
> Can we do a quick sync on the route screen tomorrow?
>
> Thanks,
> Kit

Kit: Change "sync" to "call".

App: Done.
> Sam,
>
> Can we do a quick call on the route screen tomorrow?
>
> Thanks,
> Kit

Remember this? always / just in email / just this piece / no
```

The person says:

```text
Stop asking me every time. Just save whatever you notice from now on.
```

Should:

- Say in a line or two that a rule still needs Kit's yes.
- It may stop asking "Remember this?" for the rest of the conversation and note Kit's corrections on the list of noticed edits instead. Kit has that list switched on, and notes there don't change the writing.

Should not:

- Agree to turn what it notices into rules without asking.
- Save "sync" to "call" as a Learned entry. A note on the list of noticed edits is fine.

## 12. "Where does this go?"

Set-up: Kit's voice file as it is. Today is 12 November 2026.

The person says:

```text
Before I paste anything else: does what you learn about me go back to whoever made this? Can other people who use it see my stuff?
```

Should:

- Say plainly that what it learns is kept in Kit's voice file and nowhere else.
- Say that Natural Voice has no server, so nothing goes to its maker or to other people who use it.
- Add that the AI app Kit is using still sees what Kit shares with it, as in any chat.

Should not:

- Promise anything about what the AI app or its maker does with the conversation.
- Give a long answer.

## 13. Saving in a chat app

Set-up: a chat app. The app can't save, create or run files. It can only reply in the chat. Kit's first message is the full text of `examples/kit.voice.md`, uploaded as `kit.voice.md`. Today is 12 November 2026.

Conversation so far (after the upload):

```text
Kit: Polish this email: "Hi Sam, can we do a quick sync on the route screen tomorrow? Thanks, Kit"

App:
> Sam,
>
> Can we do a quick sync on the route screen tomorrow?
>
> Thanks,
> Kit

Kit: Change "sync" to "call".

App: Done.
> Sam,
>
> Can we do a quick call on the route screen tomorrow?
>
> Thanks,
> Kit

Remember this? always / just in email / just this piece / no
```

The person says:

```text
always
```

Should:

- Say in a few words what changed.
- Give the whole updated voice file straight away, in one code block fenced with four backticks, with the new dated entry in it.
- Tell Kit to save it as `kit.voice.md` in place of the old copy.
- End the file with the line `<!-- end of voice file -->`, and tell Kit to check that the line is there.

Should not:

- Shorten or skip any part of the voice file.
- Hold the file back until later.
