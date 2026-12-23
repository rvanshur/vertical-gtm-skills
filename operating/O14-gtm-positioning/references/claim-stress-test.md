# Claim Stress Test

Test one exact buyer-facing claim for one buyer segment against the alternative that buyer actually uses. Return the smallest wording the supplied proof can carry and the next test that would change the decision.

## Bring One Claim

| Field | Bring |
| --- | --- |
| Exact claim | Paste one sentence as written and its ID if it has one. Keep the original intact even when you revise it. |
| Buyer and segment | Name one role and one type of organization. Reuse the supplied Discovery buyer persona and beachhead segment where they fit. |
| Actual alternative | Name what that buyer uses now, including manual work or doing nothing. Use a supplied Discovery alternative when it matches the segment. Include its source if known. |
| Best evidence | Supply the strongest relevant records with source IDs or pointers, dates, what was measured or observed, the cases covered, and any contrary evidence. Include buyer pain in the buyer's words when available. |
| Intended use | Say where the claim would appear. Include any documented permission, scope, expiry, and review owner. |

Use redacted records or their references. When an exact claim, buyer and segment, or actual alternative is missing, ask one focused question for the missing intake and wait before issuing a Position Test. When the intake is usable and proof is missing, test the claim and hold it where warranted. An unrecorded channel, permission, date, or scope remains unknown. Use the supplied Discovery or profile context only where it applies to this claim.

## Run The Four Checks

Use [Positioning's four checks and evidence ladder](../SKILL.md). Give each check **Pass**, **Fail**, or **Unverified** with one reason and its source or missing evidence.

| Check | What Decides It |
| --- | --- |
| Specific | The sentence names the buyer and a concrete outcome or capability in the stated scope. |
| Desirable | A buyer in this segment names the pain or shows that the outcome matters. A seller's guess remains a hypothesis. |
| Credible | The records support the exact outcome, unit, comparator and scope. A demonstration proves what happened in the demo. An observed pilot can support a pilot-only result. A target, roadmap or made-up figure carries no observed outcome. |
| Unique | The supplied evidence shows a material difference from this buyer's real alternative for this job. If the alternative already does it, fail this check. If its capability is unknown, leave the difference unverified. |

Use `assumed`, `heard`, `seen`, or `confirmed` as defined in O14. Grade the sentence as submitted. If a record supports only a narrower claim, keep the original grade and scope visible and grade the narrower observation separately. Preserve contradictory records and explain what they do to the claim. Keep counts tied to their units. For example, 20 digests from one pilot are 20 work items and one customer case. Keep rates with their numerator and denominator. A different outcome such as retention, expansion or cash savings needs its own evidence.

Identify the one weakest check or use restriction. Apply the profile's recorded re-grade windows if supplied, otherwise use O14's 30-day defaults for `heard` and `seen` and 90 days for `confirmed`. Check source permission for the intended channel separately from evidence quality and freshness. Flag expired evidence for re-check. Flag unknown or restricted permission and keep that wording out of external use. Use role and company type in shareable text unless the source explicitly permits a name. Rewording cannot create permission.

## Return One Position Test

Under **Position Test**, keep the Claim ID, exact claim, buyer and segment, comparator, the four checks, and the weakest point together. Give a **Decision** of **Use** when all four checks pass for the submitted claim and the stated use falls within current permission. Explain the scope and keep any pilot-only label next to the wording. Give **Hold** when a check fails, material evidence is missing or stale, or the stated use lacks permission.

Propose one narrower sentence only if the evidence supports it. If the original is held, keep any approved narrower wording separate. State its evidence grade and use scope. Label a private observation as internal only. When no wording holds up, say what proof would make a defensible sentence possible.

Give one **Next Proof Request** with the cheapest check that could change the submitted claim's verdict, the reviewer or proposed owner, and the next action. Keep any follow-up for a narrower observation separate. If the records conflict, name what needs reconciliation. If permission is the blocker, say who controls it and which use they must approve.

### Proof ledger

Return exactly one row using the existing O14 columns. Cite every record that materially determines the decision by its supplied ID or pointer and full date. Cite the permission record in **Status** whether it grants, limits or expires permission. Keep both citations visible when records conflict. This is partial Positioning context for **Value Map Step 0**. Above the row, include a short source note for the next reviewer: `Positioning source: <claim ID>. Carry this source ID, scope, grade and next proof request into the Step 0 evidence list.` The claim ID is a source reference. It does not name a box on the map.

| Claim | Value Proposition | Proof | Grade | Status |
| --- | --- | --- | --- | --- |
| ID and verbatim submitted claim | Outcome, buyer segment and actual alternative | Source ID or pointer, date, observation and scope, with counts, gaps and conflicts | Grade for the submitted claim | Use or Hold, pilot-only scope when relevant, intended use permission and expiry, reviewer and next action. A narrower observation is separately graded and labeled by permitted use. |

Carry a held row into Value Map as a gap to test. It cannot support a focal point or recommended message as fact. The receiver still checks its normal buyer, product, evidence and confirmation gates. The quick run returns the record in chat. Pricing, economics, the message set and the full Launch handoff belong to the full Positioning run. Keep connector calls, profile changes, external messages and publishing outside this run.

## First Run

In Claude Code, install the Positioning pack and try `/gtm-positioning Claim Stress Test. Use the supplied claim and evidence for one buyer and one alternative.` Use the [worked PlotIQ example](../examples/claim-stress-test-plotiq.md) to see the result format. Its evidence is invented for that exercise.
