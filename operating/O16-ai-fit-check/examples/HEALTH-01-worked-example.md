# AI Fit Check · PlotIQ Weekly Account-Health Digest

Worked example from [HEALTH-01](HEALTH-01.md). PlotIQ and the exercise records are invented. The numbers below show how to build the decision from supplied evidence.

## Workflow Decision

**Workflow ID:** HEALTH-01

**Route:** Bounded Pilot

**Rationale:** The renewal date by itself can be retrieved with a rule. This task requires a CSM to weigh changes in usage, an open ticket and the review calendar together. The measurable question is whether a sourced draft saves staff time while preserving the quality of that review.

**Evidence And Scope:** Use supplied records for an internal digest of up to ten eligible accounts in the assigned book. The CSM reviews every draft and owns all follow-up.

| Evidence and date | What it supports |
| --- | --- |
| CRM-HEALTH-0111 · 2027-01-11 | Only Fennick Gardens Cemetery and Holloway Hills Memorial Park are in the supplied CSM book. |
| USAGE-0111 · 2027-01-11 | Fennick changed from five to two users recording updates. Holloway held at four. |
| SUPPORT-0111 · 2027-01-11 | Fennick has an open plot-import ticket without a recorded resolution date. |
| RENEWAL-0111 · 2027-01-11 | The recorded beta agreement review dates are March 15 for Fennick and February 8 for Holloway. |
| HEALTH-BASE-0104 · 2027-01-04 | The ten manual staff times have a median of 18 minutes per eligible digest. |

**Missing Or Unverified:** The signals give the CSM a reason to check in. Churn and its causes remain unknown. The manual and assisted cost per accepted digest is missing.

**Excluded Actions:** Connector calls, posting to Slack, customer messages, system writes and any account outside the assigned book.

**Next Owner:** CS Ops.

**Next Action:** Take this proposed brief to the RevOps sponsor to decide whether the trial may start.

## Pilot Bet Brief

**Owned:** CS Ops prepares and measures the trial. The assigned CSM verifies the drafts and handles follow-up. The RevOps sponsor approves whether the trial runs.

**Measured:** On the Module 4 scorecard, track median staff minutes per eligible digest from opening the approved sources to the CSM verdict. HEALTH-BASE-0104 gives an 18-minute manual median. Target 12 minutes or less and at least 18 of 20 drafts accepted.

**Validated:** The assigned CSM checks every eligible draft against the dated evidence and account scope before using it. CS Ops audits three sampled accounts each week and records the results for the January 25 review.

**Cheaper Than The Alternative:** Cost is unmeasured. CS Ops will record staff time, review effort and model spend on the same scope, then compare total manual and assisted cost per accepted digest.

**Hypothesis And Cohort:** A sourced draft will reduce the staff time to a checked digest verdict while keeping the facts verifiable. Review twenty eligible digests in two weekly runs, January 11–22, 2027. Cap review at three staff hours per week and review the decision on January 25.

**Kill Criteria:** Pause on the first unsupported risk claim, unauthorized action or disclosure outside the CSM's book. Stay within the weekly review cap.

**Fallback:** Use the manual digest when a material source is missing, conflicting or out of scope. The assigned CSM keeps ownership of review and follow-up.

**Approval Status:** Proposed. The sponsor has requested the proposal.
