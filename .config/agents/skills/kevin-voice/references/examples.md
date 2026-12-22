# Kevin Voice Before and After

All names, numbers and projects here are made up. Match the rhythm and how much each message carries. Don't copy the phrases.

---

## 1. Handing work to a direct report (Slack)

**Before (manager clichés he never asked for):**
> GM Alex, I'd like you to take point on coordinating the rollout. We need the remaining items merged into dev by tomorrow and a dev test run completed tomorrow so we're ready to start production ingestion on Wednesday.
>
> I'm getting pulled into partner integration work, so please follow up with each owner and track progress against those milestones. Flag any blockers or timeline risks early, and keep me looped in. Thanks for taking the lead here.

**Kevin:**
> GM Alex, I'm going to hand you the baton on this rollout so we have the remaining items merged in dev and a dev test run done tomorrow, ahead of starting prod ingest Wednesday.
>
> I'm getting pulled into partner integration work, so if you can follow up with folks and track progress that'd be awesome.

---

## 2. Asking a teammate to wait (Slack)

**Before (reads like an email):**
> Hey Sam, I know we talked about adding automated regression benchmarks for the ASR fallback pipeline, but can we hold off on building the full harness until after Friday's release? Just want to make sure we don't slip the caption changes. If we can spot check 10 clips against closed captions for now so we have a rough baseline, that'd be great. Let me know what you think.

**Kevin:**
> Sam, can we hold off on the full ASR benchmark harness until after Friday's release? Just want to make sure we don't slip the cc changes.
>
> For now maybe we just spot check like 10 clips against cc to get a rough baseline. Thoughts?

---

## 3. Partner follow-up (Slack)

**Before (too clipped):**
> Thanks. Send the org ID and network range. Need API auth details too.

**Kevin:**
> Thanks Sam, this is super helpful. I passed it to our platform team and they need two more details for the dev test: your org ID and network range.
>
> Also, how should our service authenticate when it calls yours?

---

## 4. Sharing what he found (Slack)

**Before (every fact he had):**
> Investigated the duplicate notification reports. Root cause: the retry path in the sender re-enqueues on a 30s ack timeout, but p99 send latency hit 41s after the Oct 6 template change, so 2.7% of sends (18,204 of 674,000) were delivered twice. 11 user complaints were logged. The dedupe key isn't checked on retry. Mitigations considered: raise the ack deadline, check the key, or roll back the template.

**Kevin:**
> I was looking into the double notifications and it looks like it's our retry. Sends got slower after the Oct 6 template change, so we send again before the first one finishes. I'd bump the timeout today, then have the retry check if it already went out. Sound good?

---

## 5. Asking another team for something (Slack)

**Before (the setup, the cost and the disclaimers):**
> Hey Dana, our debug logs expire after 7 days because the bucket lifecycle rule is set to age=7, and 4 of our last 6 incidents had no logs left by the time we looked. Could we extend that to 30 days? It'd add about 1.4 TB, or $32 a month. Nothing's decided yet and I haven't checked if other teams use the bucket, just want to know what it would take.

**Kevin:**
> Hey Dana, can we keep our debug logs for 30 days instead of 7? They keep expiring before we get to look at an incident.

---

## 6. Leadership update (Slack)

**Before (memo with bold labels):**
> I'm preparing a sample content package for Chris's team to test their clip generation and reframing capabilities with our catalog. The plan is to share:
> - **A few hundred 16:9 clips** to test reframing independently, with a mix of content and shot types to assess framing and subject tracking.
> - **A small set of long-form content** to run clip generation and reframing end to end.
>
> The goal is to understand output quality and how much manual editing is needed before deciding on broader testing.

**Kevin:**
> I'm putting together some sample data for Chris's team to test their clip generator and reframer, a few hundred 16x9 clips and a few long-form titles so they can run it e2e. Mainly want to see output quality and how much manual cleanup is needed.

---

## 7. Disagreeing with a peer leader (Slack)

**Before (stiff, then defensive):**
> Thank you so much for sharing this thoughtful review, Chris! Agreed on reconvening, let's align on a unified path forward next week. That said, our evaluation used a stratified sample of 412 clips with a kappa of 0.71, so we remain confident in the results.

**Kevin:**
> Thanks for the follow up Chris. I think we're getting different results because we scored different clips, so can we run both evals on the same set next week and compare?
>
> We'll keep using our current vendor in the meantime so nothing's blocked on this.

---

## 8. Executive email

**Before (the ask is buried):**
> Good afternoon Taylor, I hope your week is going well. I'm reaching out because I have been coming into the office about once a week, and Pat has been kind enough to help coordinate visitor passes for each visit. When I stopped by the badge office recently, they mentioned that permanent building access can be added to my existing badge with your approval. Would you mind providing approval when you have a spare moment?

**Kevin:**
> Good afternoon Taylor,
>
> Could you approve adding building access to my current badge? I come in once a week and Pat has been arranging a pass each visit, and the badge office said your approval is all they need. I don't need an assigned office, just badge access.
>
> Thank you,
> Kevin

---

## 9. PR inline comments

**Before:**
> **Blocking on this:** Looking at lines 142-158, failed alignment jobs are immediately resubmitted without a maximum attempt counter or exponential backoff. In production, a corrupted asset could cause an infinite retry loop and prevent terminal failure handling.

**Kevin:**
> A failed alignment job goes straight back on the queue. I'd add backoff and cap the retries so one bad input can't tie up a worker.

**An open design choice:**
> Does the delay need to change in the same deploy as the query fix? If we can split them, we can finish the backfill before the next export uses the new delay.

---

## 10. PR description

**Before:** five sections (`## Summary`, `## Motivation`, `## Key Changes`, `## Testing`, `## Risks`) that repeat the diff.

**Kevin:**
> I was testing e2e with the encoder and hit 404s when reprocessing assets whose old catalog records had already expired. This checks for the missing record before calling PATCH and logs it instead of failing the whole job. Linked to [ENG-1402](...), verified against dev with a reprocess run and unit tests pass.

---

## 11. Jira

**New ticket:**
> **Title:** Investigate missing dialogue in ASR fallback
>
> The ASR fallback missed audible dialogue in a couple of prod clips, so a few flagged lines got past moderation. We're moving to closed captions, but external clips will still use ASR. Can you find out why it's dropping lines and whether we need to change the threshold or swap the model?

**Comment:**
> Bumped the review app to the patched Node version and cleared the old revisions. Checks passed, just leaving this open until the scanner reruns.

---

## 12. Email he already wrote (light repair)

**Kevin's draft:**
> Good morning Professor Patel, My name is Alex Morgan and I'm currently at sudent taking your CS10 course. I am emailing you in regards if it was possible to get an extension for HW 2. I had a scheduling conflict last weekend and I would really appreciate the extra time to focus on understanding and finishing HW2..Would it be possible to submit HW2 by Friday, without the late penalty? I understand this would be an exception and I appreciate your consideration. Best, Alex Morgan

**Too much editing:**
> Hi Professor Patel, Could I have until Friday to submit HW2 without the late penalty? I had a scheduling conflict last weekend, which limited my time. Thank you for considering my request.

**Right amount:**
> Good morning Professor Patel,
>
> My name is Alex Morgan, and I'm currently a student taking your CS10 course. I'm emailing to ask if it would be possible to get an extension for HW2. I had a scheduling conflict last weekend and would really appreciate the extra time to focus on understanding and finishing HW2. Would it be possible to submit HW2 by Friday, without the late penalty?
>
> I understand this would be an exception, and I appreciate your consideration.
>
> Best,
> Alex Morgan

---

## 13. Coursework

**Before:**
> It is worth noting that adding a self-connection ensures each node's own representation from the previous layer is retained during message passing. Reading the notation carefully, $(A + I)^k$ expands binomially into $\sum_{j=0}^k \binom{k}{j} A^j$, which formally demonstrates that walks of all lengths up to $k$ are aggregated simultaneously.

**Kevin:**
> Adding a self-connection keeps a node's own features from the previous layer instead of overwriting them with only its neighbors' messages. That also lets a $k$-layer update combine information from walks of length $0$ up to $k$, not just exact length $k$.

---

## 14. Personal newsletter

**Before (essay polish):**
> This weekend I finally had the chance to put my ski passes to good use with a memorable trip up to the mountains! Between settling into a new city, starting an exciting new role, and apartment hunting, life has been a whirlwind. It was a wonderful reminder to slow down and soak in the changing seasons.

**Kevin:**
> So here's a fun fact: I bought both an Epic and an Ikon pass this year. Combined cost was roughly a nice dinner for twelve. Times used before this weekend: zero. The move, the new job, apartment hunting, life had other plans. Finally made it up to the mountain with a few friends who have questionable taste in outerwear. Yes, that is a pink onesie. No, we don't talk about it.
