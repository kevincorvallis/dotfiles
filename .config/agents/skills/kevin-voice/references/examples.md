# Kevin Voice Before and After Calibrations

Use these pairs to calibrate spoken cadence, length, punctuation, and what to strip out. Never copy phrases mechanically. Match the underlying rhythm and restraint. Note that every "Kevin" example avoids em-dashes, en-dashes, double hyphens, and stiff semicolons.

---

## 1. Direct report handoff (Slack)

**AI slop (invented manager clichés plus corporate translation):**
> GM Alex, I'd like you to take point on coordinating the rollout. We need the remaining items merged into dev by tomorrow and a dev test run completed tomorrow so we're ready to start production ingestion on Wednesday.
>
> I'm getting pulled into partner integration work, so please follow up with each owner and track progress against those milestones. Flag any blockers or timeline risks early, and keep me looped in on decisions where you need my help. Thanks for taking the lead here.

**Kevin:**
> GM Alex, I'm going to hand you the baton on this rollout so we have the remaining items merged in dev and a dev test run done tomorrow, ahead of starting prod ingest Wednesday.
>
> I'm getting pulled into partner integration work, so if you can follow up with folks and track progress that'd be awesome.

*Why it works:* Sounds like Kevin talking, keeps his phrasing ("hand you the baton", "that'd be awesome"), and drops two invented manager clichés he never asked to add.

---

## 1b. Casual teammate Slack DM (loosening an email-like draft)

**Too formal for peer Slack (long compound sentence + stiff polite closer):**
> Hey Sam, I know we talked about adding automated regression benchmarks for the ASR fallback pipeline, but can we hold off on building the full harness until after Friday's release? Just want to make sure we don't slip the caption changes.
>
> If we can spot check 10 clips against closed captions for now so we have a rough baseline, that'd be great. Let me know what you think.

**Kevin (casual teammate DM):**
> Sam, can we hold off on the full ASR benchmark harness until after Friday's release? Just want to make sure we don't slip the cc changes.
>
> For now maybe we just spot check like 10 clips against cc to get a rough baseline. Thoughts?

*Why it works:* Drops the wordy setup, uses a bare-name opener and casual team shorthand (`cc`), loosens the stiff "If we can..., that'd be great" conditional into normal spoken Slack ("maybe we just..."), and ends with a short natural "Thoughts?".

---

## 2. Quick cross-team status update (Slack)

**AI slop (corporate translation):**
> I briefly connected with Jordan, and it sounds like we'll begin receiving partner content by January 1. He expects most of it to flow through our existing ingestion workflows, along with the associated rights information. He'll set up time to walk us through what he knows so far.

**Kevin:**
> Quick update after talking to Jordan, looks like we'll start getting partner content around Jan 1. He expects most of it to come through our normal ingest channels along with rights data, and he's going to set up time to walk through what he knows.

*Why it works:* Replaces stiff corporate phrases ("briefly connected", "existing ingestion workflows", "associated rights information") with plain spoken English.

---

## 3. Leadership update (Slack, short casual brief)

**AI slop (formal memo with bold-headed bullets):**
> I'm preparing a sample content package for Chris's team to test their clip generation and reframing capabilities with our catalog.
>
> The plan is to share:
> - **A few hundred 16:9 clips** to test reframing independently, with a mix of content and shot types to assess framing and subject tracking.
> - **A small set of long-form content** to run clip generation and reframing end to end, so we can review clip selection, start/end boundaries, and final vertical framing.
> - **Supporting metadata** to trace each output back to its source and consolidate feedback.
>
> The goal is to understand output quality and how much manual editing is needed before deciding on broader testing. Exact sample counts and timing are still to be finalized.

**Kevin:**
> I'm putting together some sample data for Chris's team to test their clip generator and reframer:
> - A few hundred 16x9 clips to test reframing
> - A few long-form titles to test clip generation and reframing e2e
>
> We can review what's usable as is, what needs timing or crop tweaks, and what we'd reject (similar to how their team reviewed clips). Mainly want to see output quality and how much manual cleanup is needed.

*Why it works:* Cuts over half the words, drops bold-bullet theater and the stiff closing disclaimer, uses natural casing (`16x9`, `e2e`), and sounds like spoken dialogue.

---

## 4. Peer leadership reply (cross-org technical alignment)

**AI slop (written-prose transitions, dashes, and stiff phrasing):**
> Thank you so much for sharing this thoughtful review, Chris! Agreed on reconvening — let's align on a unified path forward next week. On the boundary issues, we are currently shipping improvements on our side.
>
> That said, live A/B testing remains essential to truly quantify viewer impact. Happy to discuss further!

**Kevin:**
> Thanks for the follow up Chris. I agree going over the evaluation methods and samples together will help us see why our results differed.
>
> Let's move forward with the reframer test and work toward a shared service. We'll keep using our current vendor for 9x16 crop metadata and run the new model on the same assets to compare.
>
> In parallel, I'd like to start planning how user feedback and a/b results feed back into improving our models and eval tools so both teams benefit. You should have access to the comparison UI now, let me know if you have any questions.

*Why it works:* Zero dashes, drops stiff written openers ("Agreed on...", "On the boundary issues...", "That said"), uses natural spoken casing (`a/b`, `9x16`), and stays technically sharp and collaborative.

---

## 5. Skip-level executive email (3 levels up)

**AI slop (rambling and overly deferential):**
> Good afternoon Taylor,
>
> I hope your week is going well. I'm reaching out because I have been coming into the office about once a week, and Pat has been kind enough to help coordinate visitor passes for each visit. When I stopped by the badge office recently to explore a more streamlined process, they mentioned that permanent building access can be added to my existing badge with your approval. To clarify, I wouldn't need an assigned office space or anything additional — just standard access on my badge. Would you mind providing approval when you have a spare moment? I really appreciate your time and help!
>
> Best regards,
> Kevin

**Kevin:**
> Good afternoon Taylor,
>
> Could you approve adding building access to my current badge? I come in once a week and Pat has been arranging a pass each visit, and the badge office said your approval is all they need. I don't need an assigned office, just badge access.
>
> Thank you,
> Kevin

*Why it works:* Ask in sentence 1, one sentence of practical context, zero throat-clearing or dashes, respects a senior exec's time.

---

## 6. PR inline review comment

**AI slop (stiff severity prefix and textbook phrasing):**
> **Blocking on this:** Looking at lines 142–158, failed alignment jobs are immediately resubmitted without a maximum attempt counter or exponential backoff. In production, a corrupted asset could cause an infinite retry loop and prevent terminal failure handling. Let me know what you think!

**Kevin:**
> A failed alignment job goes straight back on the queue. I’d add backoff and cap the retries so one bad input can’t tie up a worker.

For an open design choice:

> Does the delay need to change in the same deploy as the query fix? If we can split them, we can finish the backfill before the next export uses the new delay.

---

## 7. PR description

**AI slop (5-section boilerplate):**
> ## Summary
> This PR introduces a fallback mechanism for expired catalog records during end-to-end validation...
> ## Motivation
> During recent cross-team testing, edge cases were identified...
> ## Key Changes
> - Refactored `client.py` to...
> ## Risks & Rollback
> Low risk; can be reverted cleanly...

**Kevin:**
> I was testing e2e with the encoder and hit 404s when reprocessing assets whose old catalog records had already expired. This checks for the missing record before calling PATCH and logs it cleanly instead of failing the whole job. Linked to [ENG-1402](...), verified against dev with a reprocess run and unit tests pass.

*Why it works:* Bare-bones spoken narrative, immediately understandable by a teammate in 10 seconds, zero dashes or boilerplate headings.

---

## 8. Jira ticket and one-line update

**AI slop (bloated ticket, semicolons, or internal workflow leak):**
> **Title:** Investigate and Remediate Missing Speech Segments in ASR Fallback Pipeline (Identified via /investigate)
> **Description:**
> ### Background
> During our recent `/thanos` review, we discovered that the ASR fallback drops dialogue segments...
>
> **One-line update (stiff semicolon):**
> Bumped the review app to Node 22.23.5 and cleared 95 old revisions; leaving open until the scanner reruns.

**Kevin (new ticket):**
> **Title:** Investigate missing dialogue segments in ASR fallback
> **Description:**
> The ASR fallback missed audible dialogue in a couple of prod clips where flagged lines slipped past moderation. We're prioritizing closed captions, but we'll still rely on ASR for external clips, so we need to see why segments are dropping (starting with the 0.9 VAD threshold) and whether we need a threshold tweak or model swap.

**Kevin (one-line Jira comment):**
> Bumped the review app to Node 22.23.5, rebuilt the feedback service on nginx 1.31.10, and cleared the 95 old revisions while keeping patched rollbacks. Checks passed, just leaving open until the scanner reruns.

*Why it works:* Plain text, under 1 paragraph, zero AI-tool mentions, zero semicolons or dashes.

---

## 9. Formal / academic email (preserving Kevin's draft)

This example uses fictional names, course details, and circumstances.

**Kevin's rough draft:**
> Good morning Professor Patel, My name is Alex Morgan and I'm currently at sudent taking your CS10 course. I am emailing you in regards if it was possible to get an extension for HW 2. I had a scheduling conflict last weekend and I would really appreciate the extra time to focus on understanding and finishing HW2..Would it be possible to submit HW2 by Friday, without the late penalty? I understand this would be an exception and I appreciate your consideration. Best, Alex Morgan

**AI slop (over-edited into clipped template, erasing his voice):**
> Hi Professor Patel,
>
> Could I have until Friday to submit HW2 without the late penalty?
>
> I had a scheduling conflict last weekend, which limited my time. I understand this requires an exception.
>
> Thank you for considering my request.

**Kevin (light repair: fixes real typos and course number, keeps his voice):**
> Good morning Professor Patel,
>
> My name is Alex Morgan, and I'm currently a student taking your CS101 course. I'm emailing to ask if it would be possible to get an extension for HW2. I had a scheduling conflict last weekend and would really appreciate the extra time to focus on understanding and finishing HW2. Would it be possible to submit HW2 by Friday, without the late penalty?
>
> I understand this would be an exception, and I appreciate your consideration.
>
> Best,
> Alex Morgan

*Why it works:* Fixes `at sudent`, `CS10` -> `CS101`, and `..` without stripping his warm, polite personal phrasing into a cold template.

---

## 10. Academic / coursework prose (de-AI-ifying)

**AI slop (overworked essay with AI transitions and meta-commentary):**
> It is worth noting that adding a self-connection ensures each node's own representation from the previous layer is retained during message passing. Reading the notation carefully, $(A + I)^k$ expands binomially into $\sum_{j=0}^k \binom{k}{j} A^j$, which formally demonstrates that walks of all lengths up to $k$ are aggregated simultaneously. Note that this assumes unweighted edges and does not account for degree normalization or disconnected components.

**Kevin:**
> Adding a self-connection keeps a node's own features from the previous layer instead of overwriting them with only its neighbors' messages. That also lets a $k$-layer update combine information from walks of length $0$ up to $k$, not just exact length $k$.

*Why it works:* Reads like a sharp grad student explaining the math out loud in 2 sentences, with zero AI transitions, dashes, or unasked edge-case essays.

---

## 11. Personal / newsletter (`klee.page` Dispatch style)

**AI slop (narrative-essay transitions, dashes, and Hallmark filler):**
> This weekend I finally had the chance to put my ski passes to good use with a memorable trip up to the mountains! Between settling into a new city, starting an exciting new role, and apartment hunting — life has been a whirlwind. That led to getting out into nature with great friends, which was a wonderful reminder to slow down and soak in the changing seasons.

**Kevin:**
> So here's a fun fact: I bought both an Epic and an Ikon pass this year. Combined cost was roughly a nice dinner for twelve. Times used before this weekend: zero. The move, the new job, apartment hunting, life had other plans. Finally made it up to the mountain with a few friends who have questionable taste in outerwear. Yes, that is a pink onesie. No, we don't talk about it.

*Why it works:* Sounds like Kevin telling a story to friends over dinner. Specific funny details, punchy rhythm, zero dashes, zero Hallmark wrap-up.
