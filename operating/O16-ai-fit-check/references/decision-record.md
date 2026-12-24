# Workflow Decision And Pilot Bet Brief

Use this field order. A value can be marked missing, proposed or unverified with its source and next owner. Retain the workflow ID across the handoff.

## Workflow Decision

| Field | Content |
| --- | --- |
| Workflow ID | The selected workflow's stable identifier. |
| Route | Exactly one of Rules, Assist, Bounded Pilot or Defer. |
| Rationale | Why that route fits this job given evidence, scope and error impact. |
| Evidence And Scope | Each important observation with its supplied record identifier, date or version, and relevance. Include the permitted account, action and role boundaries. |
| Missing Or Unverified | Missing inputs, conflicting facts, or assumptions requiring a decision. |
| Excluded Actions | The actions and records outside this run's authority. |
| Next Owner | One named person or operating role who can act. |
| Next Action | A concrete action, and a date only when supplied or explicitly proposed. |

Render the record as short Markdown sections or labelled lines. A proposed action is a human handoff.

## Pilot Bet Brief

Append only for Bounded Pilot. Refer to the same source evidence and Workflow ID.

| Field | Content |
| --- | --- |
| Owned | Workflow owner, reviewer and approving sponsor. The owner of preparation can differ from the approver of execution. |
| Measured | Module 4 scorecard metric, observed baseline and proposed target measured on the same eligible unit. |
| Validated | Reviewer, cadence, evidence checked and the dated review decision. |
| Cheaper Than The Alternative | Manual and assisted cost per accepted unit including review, retry and fallback, or who will measure which inputs. If the accepted unit count is zero or unknown, mark cost per accepted unit unverified. |
| Hypothesis And Cohort | What the trial will test, the eligible workload, trial dates, cap and action scope. |
| Kill Criteria | What halts the trial before the planned review. Include hard stops relevant to the member's authority and risk. |
| Fallback | Existing manual path and responsible role. |
| Approval Status | Record Proposed unless explicit pilot approval is supplied from the named decision owner. Record the evidence if approval exists and keep the evaluation itself read-only. |
