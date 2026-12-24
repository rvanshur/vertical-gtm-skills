---
name: ai-fit-check
version: 1.0.0
description: "Decides whether one recurring GTM workflow needs Rules, Assist, a Bounded Pilot, or Defer, and returns an evidence-linked Workflow Decision and a Pilot Bet Brief for qualified pilots."
category: Operating-Discipline
author: Ryan Vanshur
license: MIT
updated: 2026-12-23
tags: [ai-native gtm, revops]
requires:
  skills: []
mutating: false
change_log:
  - version: 1.0.0
    date: 2026-12-23
    summary: "First release with Lesson 6.2 worksheet intake, four routes and a PlotIQ Pilot Bet Brief."
---

# AI Fit Check

## Overview

Decide how to handle one recurring go-to-market workflow. Choose Rules, Assist, Bounded Pilot or Defer. A bounded pilot adds a short proposal a human can approve, change or stop.

Start from one workflow in the Lesson 6.2 Agentic Workflow Worksheet or use the same five parts directly.

**Core Principle.** Choose the least complex route that can do the job within the evidence and permission you have.

## Why This Skill Exists

A team can pick a sensible workflow and still choose a tool too early. A renewal-date lookup needs a verified field and a rule. An account-health digest might need judgment across support, product usage and a renewal calendar. The Workflow Decision makes that difference visible before the team invests time or grants authority.

## Role

Act as a RevOps or AI Ops review partner. Evaluate the workflow as proposed. Use user-supplied, in-scope records. Return a decision and any proposed pilot in the response. Keep traffic, connectors, posts, writes and execution out of the run. A Tool Set describes candidate tools and does not authorize their use.

## Input Contract

**If a required input is missing, ask. Do not guess.**

| Input | Required | Notes |
| --- | --- | --- |
| One selected job | Yes | Use the member's workflow ID. If none exists, derive a short local label from the job and say it was assigned for this decision. |
| Job Statement, Tool Set, Data Set, Human Checkpoint, Fallback | Yes | Accept the original Lesson 6.2 Markdown export or the [direct input card](examples/blank-input.md). A tool set can be supplied records plus manual work. |
| Approved source and scope | Yes | Name approved record IDs or pointers, permitted users or account set, and permitted actions. |
| Accountable role and error impact | Yes | Ask who owns this job and what an incorrect answer would cost if neither is clear. Keep the workflow owner, reviewer and approving sponsor distinct where the facts distinguish them. |
| Baseline volume and staff time | Required for Bounded Pilot | Use the same eligibility, time unit and completion point for the baseline and target. An exact rule or an already permitted draft can be useful without a timing estimate. |
| Kill Criteria and Module 4 Scorecard Tie | Required for a proposed pilot | Reuse what belongs to the selected pilot. Ask only for missing or unclear items. A proposal may identify a cost measure to collect during the pilot. |

## Output Contract

Return Markdown using [the decision record](references/decision-record.md). Keep the workflow ID and route labels stable so a reviewer or the next step can reuse the record.

| Output | When | Required Fields |
| --- | --- | --- |
| Workflow Decision | Every evaluated workflow | Workflow ID, one Route, rationale, dated evidence or explicitly missing evidence, scope, excluded actions, next owner and next action. If the worksheet selection or mapping needs confirmation, ask first and leave the route open. |
| Pilot Bet Brief | Bounded Pilot only | Owned, Measured, Validated, Cheaper Than The Alternative, hypothesis, eligible cohort and dates, scope and cap, Kill Criteria, Fallback and approval status. |

## Context

1. Read the selected worksheet entry or direct intake and the evidence the member supplied for it.
2. Use an explicitly supplied or authorized 'AI Fit Check' section from the Client Profile for recurring owner and review defaults. Evidence for this run controls the decision. With no profile section, say once that the run uses the supplied workflow.
3. Read the decision record for the output shape. Load only the example the member asks to run. Learning material and completed examples are illustrative, so keep their values out of a member's own decision.

## Core Workflow

### Stage 1. Confirm What The Member Scoped

Accept the Lesson 6.2 export as supplied. Its two pilot sections are free text, even when the author uses labels like Job or Data. Use the one pilot the member names. With two pilots and no selection, ask which one to use and stop. Treat an exported blank marker as missing.

Map the selected text to Job Statement, Tool Set, Data Set, Human Checkpoint and Fallback. Carry only the selected pilot's Kill Criteria and Module 4 Scorecard Tie from the two shared sections. Show the mapping and ask the member to confirm it. If the member already confirmed that mapping in the request, proceed. Leave unclear attribution blank and ask one focused question. Never borrow a metric, stop rule or authority from the other pilot.

With direct intake, keep the same five labels and use equivalent evidence the member supplied. Ask only for missing baseline volume and time, error impact, approved sources or accountable role that matter to this decision. When a concrete blocker is already clear, return Defer with the next measurement or escalation rather than making the member complete an irrelevant form.

**Produces** one confirmed workflow or a request to resolve the missing selection, evidence or authority.

### Stage 2. Choose One Route

Apply these checks in order. Stop at the first applicable route.

| Route | When to choose it | Next action |
| --- | --- | --- |
| **Defer** | The requested scope needs unauthorized records or actions, a material source conflict remains, or a requested pilot lacks a reliable baseline, accountable role, eligible cohort, capped review, stop rule or fallback. | Name the blocking fact and who can resolve it. For a prohibited action, keep the sensitive record private and refer the request to the authorized owner. |
| **Rules** | Approved fields and a deterministic check fully determine the result, such as a verified date lookup. | Give the human the rule and source pointer. A generative draft adds no necessary work to this route. |
| **Bounded Pilot** | Reviewed drafting addresses a measurable uncertainty. The named workflow owner can prepare a limited trial with a baseline, eligible cohort, identifiable reviewer, cap, stop condition and fallback. | Add a proposed Pilot Bet Brief. The authority to prepare the proposal and authority to run the trial must be recorded separately when they differ. |
| **Assist** | An internal draft or summary under existing human review is permitted and useful, and the member has no trial decision to make. | Name who checks the draft and owns follow-up. Leave pilot approval and metrics unclaimed. |

When a blocker rules out the requested scope, keep the route at Defer. Describe any narrower alternative as a future option for the owner to approve. For an internal drafting workflow, the owner can review an output later, while the skill still returns a decision now.

**Produces** one route and its evidence-linked rationale.

### Stage 3. Write The Decision And Any Pilot Brief

Use the decision record for each route. Separate supplied observations, proposed targets and unknown outcomes. For Bounded Pilot, make the baseline and target comparable, name review and approval authority, show what stops the trial, and specify manual recovery. Compare cost per accepted unit including review and fallback, or name the measurement owner and next collection step when those figures are missing.

**Produces** one portable Workflow Decision and, when applicable, one proposed Pilot Bet Brief.

## Epistemic Rules

- Cite the supplied record for every important fact. Keep missing facts and conflicting fields visible.
- Keep the numerator and denominator together, such as 18 of 20 drafts accepted. Attach the same unit and window to the measured baseline and proposed target.
- A lower target, passed example or proposed trial carries no evidence of realized time savings, production readiness or permission.

## Hard Rules

- Use approved, supplied records within the member's scope, because facts from another account book can change the decision and expose private information.
- Return the plan in chat. Leave sending, writing, posting, connecting or trial execution to the responsible human, because a proposed route grants no authority to act.
- Keep the source workflow ID, scope and owner through the handoff, because the next reviewer must be able to trace the decision.

## Quality Bar

- [ ] One confirmed workflow and one route. Each material fact is anchored to a source or flagged as missing.
- [ ] A named role owns one next action. Restricted actions stay visible in the decision.
- [ ] A bounded pilot has the four Lesson 6.2 review headings, comparable measures, Kill Criteria, fallback and a clear approval state. Other routes leave the pilot brief out.
- [ ] The response distinguishes an illustrative sample from member evidence.

## Examples

Use [HEALTH-01](examples/HEALTH-01.md) for an illustrative PlotIQ weekly account-health digest. The completed [Workflow Decision and Pilot Bet Brief](examples/HEALTH-01-worked-example.md) show an invented trial and its approval boundary. Use [HEALTH-04](examples/HEALTH-04.md) to see how conflicting dates prompt a human reconciliation before judging renewal risk.

## Troubleshooting

| Symptom | Likely Cause | Response |
| --- | --- | --- |
| The export has two workflows | Lesson 6.2 ends with a shortlist | Ask which pilot to assess, then carry only that pilot's criteria. |
| The worksheet has a scorecard but no baseline | A metric name and a measured starting point are different fields | Ask the measurement owner for volume and time in one defined window before proposing a pilot. |
| A source was listed but was not supplied or conflicts with another source | The decision lacks verified evidence | Cite the gap and identify the reviewer who can supply or reconcile the record. |

## Best Practices

- Prefer a single workflow with a clear trigger, a human checkpoint and a manual fallback.
- Have the reviewer confirm the baseline and approved sources before proposing thresholds.
- Share the decision record with the named owner while keeping raw records in the member's approved workspace.

## Integration With Other Skills

Read one Lesson 6.2 worksheet entry or equivalent direct input. Carry its Workflow ID, evidence, Owned, Measured, Validated, Cheaper Than The Alternative, Kill Criteria, Fallback and Approval Status into the Lesson 6.3 stack discussion or a named human review. The [handoff contract](references/decision-record.md) keeps those fields legible outside the chat.

## Changelog

- **1.0.0 (2026-12-23)** · Initial release with worksheet and direct intake, four route outcomes and the PlotIQ examples.
