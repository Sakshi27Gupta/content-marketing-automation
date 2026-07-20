---
source: ingest/sources/multi-agent-research-system-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/spec-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#anthropics-50-subagent-failure-shows-why-orchestration-needs-observability-not-just-a-framework
format: sales_asset
approved: false
---

## The problem

Anthropic says early agents spawned 50 subagents for simple queries and duplicated work because delegation was vague. That is not a model-quality problem; it is control flow failing in production.

## The angle

Frameworks help, but they do not tell you why an orchestrator over-delegated or sent subagents down the same path. **You need traces that show the full agent call graph, not just the final answer.**

OpenInference defines agent reasoning steps, tool invocations, retrievals, and other AI-specific work as spans on top of OpenTelemetry, so you can inspect the execution path instead of guessing at it.

## Proof point

Anthropic reports that adding full production tracing let them diagnose why agents failed and fix issues systematically.

## The ask

Would you be open to a 20-minute call to see how this maps to your agent traces?
