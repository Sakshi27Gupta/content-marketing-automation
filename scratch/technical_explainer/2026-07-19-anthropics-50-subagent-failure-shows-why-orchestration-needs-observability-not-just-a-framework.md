---
source: ingest/sources/multi-agent-research-system-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/spec-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#anthropics-50-subagent-failure-shows-why-orchestration-needs-observability-not-just-a-framework
format: technical_explainer
approved: false
---

## The problem

Anthropic’s research system hit a simple but expensive failure: early agents spawned 50 subagents for queries that didn’t need that much work, repeated searches, and kept updating each other into confusion. The issue wasn’t model quality. It was control flow. When delegation is vague, the orchestrator can’t tell whether work is divided cleanly or duplicated in parallel.

That matters because multi-agent systems are not just “a bigger model call.” They are a chain of reasoning steps, tool calls, and handoffs. If the lead agent over-delegates, or delegates badly, you can end up with wasted tokens, noisy traces, and answers that look busy but not better. You cannot debug that from the final text alone.

LangChain makes the same point from the observability side: with agents, the app logic is documented in traces, not code. Anthropic says the same thing in production terms — users report that agents are “not finding obvious information,” but the real question is whether the agent used bad queries, poor sources, or hit tool failures. That is the gap observability closes.

## How it actually works

OpenInference is the layer that makes this inspectable. It is a semantic convention specification built on OpenTelemetry, so every trace is still a valid OTLP trace, but the spans carry AI-specific meaning. That matters because generic tracing can tell you that “something happened”; it cannot tell you whether the thing was an LLM call, a tool execution, a retriever query, or an agent step.

The model is straightforward:

- **Traces** record the full execution path from user input through every agent step to the final response.
- **Spans** represent atomic work: one LLM call, one tool execution, one retrieval query, one embedding generation.
- **Span kinds** classify the work. `AGENT` marks a reasoning step, `TOOL` marks external execution, `RETRIEVER` marks search, `LLM` marks a model call, and so on.

That classification is what lets you see orchestration failures instead of just latency. If an `AGENT` span spawns 50 child spans for a routine query, the trace makes the over-delegation visible. If two subagents are issuing the same `RETRIEVER` work, the trace shows duplicated paths. If a `TOOL` span is missing where you expected one, you know the orchestrator never delegated properly.

Anthropic’s own lesson is the same: “Think like your agents.” They built simulations with the exact prompts and tools, then watched agents work step by step. That revealed failure modes like continuing after enough results, using overly verbose searches, and picking the wrong tools. They also found that vague instructions made subagents duplicate work or miss boundaries entirely. One example: a subagent explored the 2021 automotive chip crisis while 2 others duplicated work on current 2025 supply chains.

What did not work was leaving delegation implicit. “Research the semiconductor shortage” is not enough. The lead agent needs an objective, an output format, source guidance, and clear task boundaries. Otherwise, the system spends effort coordinating itself instead of solving the query.

## A worked example

Imagine a user asks for a current market summary on AI agent companies. The lead agent decides this is a research task and spawns subagents. With vague delegation, each subagent searches broadly, because nothing tells them how to divide the territory. One searches company press pages, another searches news, a third searches the same sources again with slightly different wording. The trace shows a burst of parallel `RETRIEVER` spans, but no real division of labor.

Now compare that with a trace instrumented using OpenInference. The root span is the lead `AGENT`. Under it, you see one planning step, then several child spans with specific `AGENT` or `RETRIEVER` kinds. Each subagent has a bounded task: one explores funding, one explores product launches, one checks company lists from primary sources. The trace no longer just says “the agent researched.” It shows how the work was partitioned.

That is where debugging becomes concrete. If a subagent keeps issuing the same query pattern, you can see the repeated `RETRIEVER` spans. If the lead agent is overconfident and keeps adding more subagents, you can see the expansion in the span tree before the token bill arrives. If the final answer misses an obvious company, you can trace whether the omission came from bad search, bad delegation, or bad synthesis.

Anthropic says they eventually embedded scaling rules into prompts: 1 agent and 3-10 tool calls for simple fact-finding, 2-4 subagents for direct comparisons, more than 10 subagents only for complex research. Those rules are only useful if you can verify whether the system followed them. The trace is the proof. And when the trace is wrong, you know the orchestration is wrong.

## Why it matters

The main lesson is that agent failures often live in the control layer, not the model. A framework can help you orchestrate work, but observability tells you whether the orchestration is sensible. For the Hands-On Engineer, that means the first debugging question is no longer “did the model know enough?” It is “what did the agent actually do?”
