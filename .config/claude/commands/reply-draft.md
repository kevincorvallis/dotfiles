---
description: Use when Kevin asks what to reply, or wants a Slack message, PR comment or Jira comment written for him. Drafts only; never sends.
argument-hint: "<pasted message | URL | person + topic> [--save-draft]"
---

If this project has its own `.claude/commands/reply-draft.md`, read it too. Use what it says about people, places and tools. This file decides voice, layout and sending.

Draft one reply that Kevin can paste.

1. Get the message. For pasted text, reply to it. For a URL, fetch the comment and its thread. For a person and a topic, write a first message.
2. Load the `kevin-voice` skill. It decides wording, length and casing for the surface.
3. Say only what is new to the reader. Use an emoji only if the thread already has one.
4. Keep Kevin's promises his own. The message may ask for work, a date or an approval he hasn't given. Then say what is true now, and put the open point under "Needs you".

Write a second draft only when the message can be read two ways that need different answers.

## Output

```markdown
**Draft for <person, surface>**

> <the reply, exactly as he would paste it>

**Left out:** <facts dropped that he may want back, or "nothing">
**Needs you:** <decisions or facts only he has, or "nothing">
```

## Sending

Show the draft and stop. Send only after Kevin says "send" or "post" and names the place. With `--save-draft` and a Slack target, save it with the Slack draft tool and give the link. Write plain names, not user IDs or @mentions, until he asks for a real mention.

## Input
$ARGUMENTS
