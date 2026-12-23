# Start Here

**AI Fit Check** helps you decide how to handle one recurring GTM workflow. Try the supplied PlotIQ case before giving it your own records.

## Claude Code

1. Extract the ZIP. Copy its 'ai-fit-check' folder to '.claude/skills/ai-fit-check' in the workspace where you run Claude Code. Keep the examples and references inside the skill folder.
2. In a fresh session, run '/ai-fit-check' with the request below. The folder's 'SKILL.md' defines the workflow and the references give the output shape.
3. Check your result against [the worked example](examples/HEALTH-01-worked-example.md). You should get 'HEALTH-01', **Bounded Pilot**, and a **Proposed** Pilot Bet Brief. The decision should cite the manual baseline, keep the draft inside the CSM's book and name a human next step.

## First Request

> /ai-fit-check Run the supplied PlotIQ HEALTH-01 direct example. Use only the records in the example inside this skill folder. Return the Workflow Decision and, if the route qualifies, the Pilot Bet Brief.

For your own workflow, provide the Markdown export from Lesson 6.2 and name the pilot to assess, or use the [direct input card](examples/blank-input.md). Confirm the skill's mapping before it recommends a route. Use synthetic or redacted records when trying it for the first time.

The skill proposes decisions in chat. The reviewer owns any follow-up, write or trial.
