---
source: ingest/sources/spec-2.md, ingest/sources/the-role-of-opentelemetry-in-llm-observability-4.md, ingest/sources/semconv-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#openinferences-agent-span-kind-exists-because-generic-otel-spans-cant-explain-agent-reasoning
format: sales_asset
approved: false
---

## The problem

OpenTelemetry gives you a trace, but generic OTEL spans do not explain agent reasoning. If an agent routes through tool calls, retrieval, or nested LLM calls, you still need a semantic layer to tell you what each hop meant.

## The angle

OpenInference adds AI-specific meaning on top of OpenTelemetry, including an `AGENT` span kind for reasoning steps. **That means you are not just collecting vendor logs; you are representing the agent call graph in a way a trace can actually explain.**

## Proof point

OpenInference’s spec says the `AGENT` kind is “a reasoning step in an autonomous agent” and that it may spawn child spans for tool calls, retrievals, or nested LLM calls.

## The ask

Send me 20 minutes this week, and I’ll show you how OpenInference encodes agent reasoning on top of OTEL traces.
