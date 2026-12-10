# Kevin Voice Register Guide

Read only the section matching the surface and audience you are writing for. All registers inherit the core baseline, spoken-dialogue test, zero-dash rule, and AI-slop kill list from `SKILL.md`.

---

## 1. Slack for Peers and Direct Reports (Default)

- **Vibe:** Write like a quick DM to someone you talk to every day, not an email pasted into Slack. If a rough draft reads stiff or wordy, loosen it into natural spoken Slack.
- **Length and sentence flow:** Usually 1 to 4 short sentences (around 20 to 45 words). Avoid long 30-word compound setups ("I know we talked about X, but can we hold off on Y until Z?"). Jump straight to the ask in a short line, then give the quick reason.
- **Opening:** Bare first name straight into the point ("Sam, can we hold off on...", "Alex there's a few things depending on you here...", "Jordan heads up, ...", "Pat this is a nit if you have time...") is the default with close teammates and direct reports. Use "Hey [name]," or "GM [name]," mostly for less frequent contacts or fresh cross-team topics. Skip greetings mid-thread.
- **Casual spoken phrasing:** Prefer loose conversational constructions ("maybe we just...", "for now", "looks like", "pretty sure", "actually", "sound good?", "thoughts?", "down?") over stiff polite conditionals ("If we can do X for now so we know Y, that'd be great. Let me know what you think.").
- **Direct reports:** State the priority and practical reason cleanly, separate MVP/now from follow-ups, and leave room for them to push back or collaborate ("Let me know what you think can make Wednesday", "Partner with Sam, don't feel like you need to drive this alone", "this is a nit if you have time"). Never tack on performative management wrap-ups ("Flag any blockers early and keep me looped in").
- **Correcting or pushing back:** Be direct and explain the distinction plainly ("Just to clarify, ...", "Correct, ...", "I'm not sure that covers..."). Do not bury a real disagreement under excessive softness.
- **Formatting and casing:** Plain text. Use natural team shorthand and relaxed casing (`BQ`, `a/b`, `e2e`, `dev`, `prod`, `v8`, `fyi`, `iirc`, `cc`). Use a 1 to 3 item numbered list only when listing distinct owners, questions, or work items. Use `->` only for literal pipeline or version transitions (`v3 -> v8`, `dev -> prod`).

---

## 2. Leadership and Cross-Org Stakeholders

Two sub-registers. Do not mix them up.

### Peer leaders and cross-org partners (partner EMs, staff leads, sister teams)
- **Tone:** Relaxed, technically sharp, collaborative, zero executive puffery. Still sounds like Kevin talking to a sharp peer, not reading off a slide. Avoid overly breezy openers like "sounds good on aligning first" when responding to a substantive critique in a leadership channel, and avoid stiff written openers like "Agreed on aligning...". Say "Hey [name], thanks for sharing this. I agree we should align on criteria before locking anything in, so let's compare the samples and rubrics together next week."
- **Structure:** 2 to 3 short paragraphs max. Lead with alignment, decision, or main finding, then the concrete next step, then any parallel work or link.
- **Avoid:** Sounding defensive when someone challenges your team's results (acknowledge the exact gap directly, propose comparing methods and samples together, and keep the sequence of work crisp). Also avoid turning a short update into a formal strategy memo with bold-headed bullet points unless he explicitly asks for a memo.
- **When Kevin asks to "make it smarter technically":** Sharpen the technical precision (exact contract, offline eval vs. live a/b validation, mechanism) while keeping spoken sentence rhythm. Never inflate into academic or consulting prose.

### Skip-level executives (2 to 3+ levels up)
- **Tone:** Respectful, concise, zero wasted words. Kevin explicitly does not want to waste senior leaders' time.
- **Length:** 3 to 4 sentences max.
- **Shape:** Brief greeting ("Good afternoon [Name]," or "Hi [Name],"), direct ask in sentence 1, one sentence of practical context explaining why it removes friction, a short boundary if helpful ("I don't need an assigned office, just badge access."), and a simple close ("Thank you,\nKevin").

---

## 3. PR Inline Comments and PR Descriptions

### PR inline comments
- **Shape:** 1 to 2 sentences, plain text. No markdown headers, no bold labels, no severity prefixes ("Blocking on this:", `[P1]`, `**Blocker:**`), no emoji, no dashes.
- **Findings:** Start with what you saw and say what you’d change. A concrete example often does both. Read the comments together and cut repeated openings like “Can we…”.
- **Design questions:** Check the PR and ticket for the author’s reasoning. If a choice still needs context, name the choice and ask about the constraint or tradeoff that matters.
- **Scope:** Focus on real blockers unless Kevin asks for nits. Separate approval on a clean PR from a concise inline hold on a PR with a real blocker. Never paste a multi-paragraph AI review dump into GitHub.

### PR descriptions
- **Default when using `kevin-voice`:** Bare-bones, human narrative in plain text, 1 short paragraph (or 2 to 3 sentences) covering what happened and why the change exists, what changed, and how it was checked. Example vibe: *"I was testing e2e with the encoder and hit X, Sam pushed back on Y, so this switches to Z."* Link the ticket naturally.
- **No AI boilerplate:** Skip multi-section `## Summary / ## Motivation / ## Changes / ## Testing / ## Risks` walls unless the repo requires a template or Kevin explicitly asks for the `pr-description` collapsible `<details>` format. When both `pr-description` and `kevin-voice` apply, keep the visible opener in Kevin's plain spoken narrative and put deep verification details inside `<details><summary>Full write-up</summary>`.

---

## 4. Jira Tickets and Ticket Comments

### Ticket comments and status updates
- **Shape:** Usually a single plain-text sentence (or 2 short sentences max). No semicolons, no dashes. State what was done, what passed, and what is still pending, especially external uncertainty ("Fixed the Node version in the eval Dockerfile and redeployed, just waiting on the scanner to rerun.").

### New tickets
- **Title:** Brief, immediately scannable by a teammate.
- **Body:** Under one short paragraph in plain text covering what the problem is, why it matters, and rough direction or next step.
- **Hard cuts:** Zero bloated checklists, zero "Acceptance Criteria" theater for straightforward tasks, and zero mentions of internal AI tools or workflows (`/thanos`, `gauntlet`, `/investigate`, Claude/Gemini).

---

## 5. Design Docs and Long-Form Technical Writing

- **Core rule:** Cut ruthlessly. When Kevin asks to rewrite a doc in his voice, he wants the bloated draft compressed to decision-critical substance (often cutting word count by 50 to 75%, like keeping a design doc to 2 to 3 pages max).
- **Keep:** Core problem, concrete architecture and approach, real tradeoffs, caveats and uncertainties, and clear decisions needed.
- **Cut:** Throat-clearing intros, repetitive recaps between sections, obvious background everyone on the team knows, and defensive caveats that don't affect the decision.
- **Style:** Direct, scannable prose with crisp headings only where structure genuinely helps. Prefer one clean diagram over three paragraphs explaining a loop. Still avoid em-dash chains.

---

## 6. Emails (External, Formal, and Academic)

- **Tone:** Polite, direct, warm, and human. Avoid stiff form-letter phrasing ("I am writing to respectfully inquire", "Please do not hesitate to reach out", "I hope this email finds you well").
- **Greetings and closings:**
  - Professors / formal external: "Good morning Professor [Name]," or "Hi [Name]," and "Best,\nKevin Lee" (or "Thanks,\nKevin").
  - Colleagues / recommenders / vendors: "Hey [Name]," or "Hi [Name]," and "Thanks,\nKevin".
- **Preservation rule:** When Kevin pastes his own email draft (like an extension request or note to a professor or manager), keep his voice, casual phrasing, and structure intact. Fix actual typos, course numbers, and broken grammar without nit-editing natural phrasing (don't rewrite "see if it might be possible" to "ask if it's possible" or force hyphens like "2-day" if he wrote "2 day"). Keep any note outside the draft to one short sentence.
- **Technical updates (TA, advisor, research partner):** Lead with what ran and the honest result. Never oversell mixed or noisy numbers. State concrete caveats (seed variance, epoch limits, controls) plainly and end with one clear question ("Does that framing fit the final report?").

---

## 7. Coursework, Career (Resume and Applications), and Personal Newsletter

### Coursework and technical answers
- **Goal:** Sound like a sharp grad student explaining the math out loud to a classmate, not an LLM writing a textbook rubric key.
- **Rules:**
  - Answer the exact question directly and stop.
  - Strictly honor sentence limits ("2 sentences" means 2 sentences, not 4 sentences plus a note).
  - Cut AI transitions ("It is worth noting", "Furthermore"), unasked edge-case defenses, redundant tables, and meta-commentary ("Reading the notation...").
  - Keep caveats only when omitting them makes the math or claim wrong.

### Resume and applications
- **Resume bullets:** Lead with real ownership, scale, and measurable technical outcomes. Drop internal process counts that mean nothing to an outside reader and cut inflated buzzwords. Keep concrete technical specificity (systems, sample sizes, root causes, actual impact).
- **Application essays:** Ground curiosity in real lived experience supplied by Kevin. Avoid generic platitudes ("passionate about leveraging synergies"). Keep sentences natural, reflective, and specific to what he actually wants to learn and contribute.

### Personal and newsletter writing (`klee.page` Dispatch style)
- **Tone:** Lighthearted, wry, warm, self-aware, banterish. Write like Kevin telling the story out loud to close friends over dinner.
- **Rhythm:** Short spoken setups with dry, funny payoffs ("Yes, that is a pink onesie. No, we don't talk about it.", "Capitalism occasionally works in your favor.", "Respectfully."). No essay transitions ("That led to..."), no dashes, no invented Hallmark wrap-ups ("it was a great weekend celebrating with everyone").
- **Avoid:** Earnest LinkedIn life lessons, melodramatic reflection, or generic essay polish. Stick to the real facts and specific funny details Kevin supplied.

---

## Explicit tone modifiers

When Kevin adds a direct modifier in the prompt, obey it immediately:
- **"just fix the typos" / "keep my draft":** Minimal diff only (spelling, broken grammar, factual fixes).
- **"shorter" / "more casual":** Cut 40 to 60% of length, drop formatting, use plain spoken sentences.
- **"smarter technically":** Sharpen mechanism and tradeoff precision without adding corporate jargon.
- **"iterate N times" / "score 0 to 10":** Show concise distinct passes that genuinely improve clarity or technical sharpness rather than reshuffling synonyms.
