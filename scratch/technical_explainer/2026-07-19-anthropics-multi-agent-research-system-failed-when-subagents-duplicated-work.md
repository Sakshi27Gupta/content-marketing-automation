---
source: ingest/sources/multi-agent-research-system-4.md, ingest/sources/common-ai-agent-failures-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#anthropics-multi-agent-research-system-failed-when-subagents-duplicated-work
format: technical_explainer
approved: false  # human sets this to true to publish it
evaluation:
  # scores are 1-5, written by the system's judges; informational for the human reviewer
  voice_and_style:
    score: 4
    summary: "Strong evidence-driven structure and clean technical tone; the main miss is one unsupported “why it matters” claim about observability being the failure mode rather than just an inference from the source."
  persuasiveness:
    score: 4
    summary: "Concrete hook and single takeaway are strong, with good Anthropic evidence, but the piece stays slightly generic on the downstream use case and could be more shareable with a sharper, more specific operator-facing payoff."
---

## The problem

Multi-agent research fails in a very specific way: subagents do not know where one job ends and another begins. Anthropic says that when the lead agent gave short instructions like “research the semiconductor shortage,” subagents misinterpreted the task or performed the exact same searches as other agents. In one case, one subagent explored the 2021 automotive chip crisis while 2 others duplicated work on current 2025 supply chains.

That is not a cosmetic prompt issue. It is a control-flow bug. When task boundaries are vague, agents burn tokens on duplicate searches, slow the loop down, and still miss coverage the user expected. Anthropic built the Research system because open-ended research is path-dependent and cannot be hardcoded into a fixed pipeline, but the same flexibility that makes the system useful also makes coordination fragile.

This is why observability matters here. The failure is not “the model was bad.” The failure is that the system could not show who was doing what, when, and why. Without that, duplicated effort looks like progress until the bill arrives.

## How it actually works

Anthropic’s Research system uses an orchestrator-worker pattern. A lead agent plans the research process, then spawns subagents that search in parallel. The lead agent has a broader view; subagents are meant to act like specialized filters, each exploring a distinct slice of the question and returning findings for synthesis.

That architecture only works if the work is actually divided. Anthropic found that vague prompts caused coordination failures, so they added explicit delegation rules:

- **Objective.** Each subagent needs a specific task, not just a topic name.
- **Output format.** The lead agent should say what the subagent must return.
- **Tools and sources.** The prompt should narrow which tools and sources fit the job.
- **Task boundaries.** Subagents need clear separation so they do not re-run the same searches.

Anthropic also learned that effort has to scale with query complexity. Simple fact-finding may need 1 agent with 3-10 tool calls, while complex research may need more than 10 subagents with divided responsibilities. That matters because agents are non-deterministic systems, so they do not reliably self-allocate work the way a well-tuned human team would.

The surprise was how quickly things broke when boundaries were underspecified. Early agents spawned 50 subagents for simple queries, searched endlessly for nonexistent sources, or distracted each other with too many updates. In other words, the orchestration layer became part of the problem. The system needed heuristics, not just more autonomy.

Anthropic’s broader production lesson matches the same pattern: agent systems are stateful, errors compound, and debugging requires tracing the decision path rather than staring at logs. You need to see the trajectory. That is the only way to tell duplicate work from useful parallelism.

## A worked example

Take Anthropic’s example query: identify all the board members of companies in the Information Technology S&P 500. A single agent can try to solve that by searching sequentially, but the result is slow and brittle. It has to keep one context window in mind while it hunts across many companies, and the search path becomes dominated by whichever lead it follows first.

A multi-agent system handles this differently. The lead agent decomposes the problem into narrower tasks and assigns them to subagents. One subagent might search a subset of companies, another might verify board membership, and another might continue on a different branch of the list. Each subagent works in parallel and returns a compressed result to the lead agent, which then synthesizes the final answer.

The failure Anthropic describes appears when those boundaries are too vague. If one subagent is told only to “research the semiconductor shortage,” it may chase the automotive chip crisis while other subagents independently search current supply chains. The system still looks busy. It is just busy twice.

That is the important operational lesson. Parallelism only helps when the division of labor is explicit enough that each agent explores a different part of the space. Otherwise, you get repeated searches, wasted tool calls, and a false sense of coverage. The system is not just doing more work. It is doing the same work more than once.

## Why it matters

For technical teams, this is the warning sign: if your subagents can duplicate work, they can also duplicate cost and delay without failing loudly. The fix is not “add more agents.” It is to make task boundaries, delegation, and tracing precise enough that the system can be inspected before it becomes expensive.
