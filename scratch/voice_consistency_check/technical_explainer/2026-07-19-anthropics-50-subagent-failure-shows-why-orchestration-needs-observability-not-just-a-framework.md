---
source: ingest/sources/multi-agent-research-system-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/spec-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#anthropics-50-subagent-failure-shows-why-orchestration-needs-observability-not-just-a-framework
format: technical_explainer
approved: false
---

## The problem

Anthropic’s early multi-agent research system hit a control-flow failure, not a model-quality failure. The team says some early agents spawned 50 subagents for simple queries, searched endlessly for nonexistent sources, and duplicated work because delegation was vague. That is the kind of bug you do not find by looking at the final answer alone. You find it by seeing what the orchestrator told each agent to do, what each subagent actually did, and where the work branched or repeated.

That matters because multi-agent systems are non-deterministic between runs, even with identical prompts. The same query can produce different tool choices, different search depth, and different handoff patterns. If you only have a framework, you have the runtime shape. If you do not have traces, you do not have the why.

OpenInference is built for that gap. It standardizes AI work on top of OpenTelemetry traces, so LLM calls, agent steps, tool invocations, and retrieval operations all show up with consistent span kinds and attributes. In other words: the framework runs the system, but observability explains the system.

## How it actually works

Anthropic’s architecture is an orchestrator-worker pattern: a lead agent plans the task, then spawns subagents that search in parallel and return findings. That sounds simple until the query is underspecified. Their own post shows the failure mode clearly: “research the semiconductor shortage” was vague enough that one subagent looked at the 2021 automotive chip crisis while 2 others duplicated work on 2025 supply chains. The problem was not that the model could not search. The problem was that the control flow did not carry enough specificity.

OpenInference gives you the trace structure needed to inspect that control flow. A trace is a tree of spans; the root span represents the agent turn, and child spans represent LLM calls, tool use, retrieval, and other steps. Each span has a kind, such as `AGENT`, `LLM`, `TOOL`, or `RETRIEVER`, so a viewer can distinguish orchestration from model calls and from external work. That distinction matters when an agent “did the wrong thing” because the failure may sit in the orchestrator’s delegation, not in the subagent’s search.

A few parts matter most:

- **Agent spans** show the reasoning step that decided to delegate. If a lead agent spawns too many children, the trace makes that visible.
- **Tool spans** show which external systems were called and in what order. If an agent searched the web when the needed context was in Slack, the trace exposes the mismatch.
- **Retrieval spans** show whether the system pulled relevant context or just burned time on bad candidates.
- **Token and timing attributes** show when a simple query turned into an expensive chain of work.

Anthropic says they also used observability to monitor agent decision patterns and interaction structures without inspecting conversation contents. That is the right level for debugging this class of system. You want the control graph, not just the text.

What did not work was vague delegation. Their own lesson is blunt: short instructions were often enough for subagents to misread the task or duplicate each other’s searches. “Teach the orchestrator how to delegate” is not a prompt tweak in the abstract. It is a control-plane requirement. Without clear objectives, output formats, tool guidance, and task boundaries, the agent graph becomes noisy fast.

## A worked example

Take Anthropic’s “simple query” failure. The lead agent receives a request and chooses to research it with subagents. In the broken version, the delegation is too loose: one subagent checks an older chip crisis, 2 others investigate current supply chains, and the system keeps going long after it has enough evidence. From the outside, you only see a slow or wrong answer. In the trace, you see the shape of the mistake.

A useful trace would show:

1. **One root `AGENT` span** for the orchestrator.
2. **Many child `AGENT` spans** for subagents, far more than the query justified.
3. **Repeated `RETRIEVER` or `TOOL` spans** with overlapping search terms.
4. **Long-running branches** that keep expanding after the lead agent already has enough information.
5. **A final answer span** that was assembled from duplicated or off-target work.

That pattern tells you something a framework cannot: the system is over-delegating, not under-performing. If the subagents all return the same kind of result, the fix is not “try a better model.” The fix is to tighten the orchestrator’s task decomposition and stop the branch explosion.

OpenInference makes that diagnosis possible because the trace preserves the path, not just the endpoint. A single span can show the agent kind, the tool used, the duration, and the token cost. Put together, that lets you answer the practical debugging questions: Did the lead agent spawn too many workers? Did workers get the same brief? Did they search the wrong place? Did they keep going after the answer was already there?

That is the concrete value here. The framework gives you multi-agent behavior. The traces tell you when the behavior turned into waste.

## Why it matters

If orchestration is the failure, observability is the fix. A multi-agent framework can create parallel work, but only traces can show whether that parallelism was useful, duplicated, or completely misdirected. Once you can see the control flow, you can tune delegation, cap unnecessary branching, and debug the system as a system. That is how agent quality gets better in production.
