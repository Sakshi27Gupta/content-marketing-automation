## Opportunity: Anthropic’s 50-subagent failure shows why orchestration needs observability, not just a framework
- why it matters: Anthropic says early agents spawned 50 subagents for simple queries and duplicated work because the orchestrator’s delegation was vague. That gives the Hands-On Engineer a concrete reason to inspect traces: the failure is in control flow, not model quality.
- sources: ingest/sources/multi-agent-research-system-4.md, ingest/sources/on-agent-frameworks-and-agent-observability-4.md, ingest/sources/spec-2.md
- suggested format: technical_explainer
- selected: true        <!-- human sets this to true to approve building it -->
- format (human-confirmed): technical_explainer
- generated: true        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: OpenInference’s `AGENT` span kind exists because generic OTEL spans can’t explain agent reasoning
- why it matters: The spec explicitly says OpenInference adds AI-specific meaning on top of OpenTelemetry, including an `AGENT` span kind for reasoning steps. That makes a strong technical-buying case: this is not vendor logging, it is the semantic layer needed to interpret agent traces.
- sources: ingest/sources/spec-2.md, ingest/sources/the-role-of-opentelemetry-in-llm-observability-4.md, ingest/sources/semconv-2.md
- suggested format: sales_asset
- selected: true        <!-- human sets this to true to approve building it -->
- format (human-confirmed): sales_asset
- generated: true        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: Token spend, not clever prompts, explains most multi-agent gains in Anthropic’s research system
- why it matters: Anthropic says token usage alone explains 80% of BrowseComp variance and that multi-agent systems use about 15× more tokens than chats. That is a useful engineering angle for explaining why parallelism helps—and why cost control matters as much as accuracy.
- sources: ingest/sources/multi-agent-research-system-4.md
- suggested format: technical_explainer
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: OpenTelemetry collector routing can split LLM traces from APM traces without rewriting instrumentation
- why it matters: Arize describes a pattern where attributes plus collector processor logic route traces to the right backend, avoiding broad instrumentation changes. That matters to the Hands-On Engineer because it turns observability integration into a routing problem instead of a re-instrumentation project.
- sources: ingest/sources/the-role-of-opentelemetry-in-llm-observability-4.md, ingest/sources/spec-2.md, ingest/sources/semconv-2.md
- suggested format: technical_explainer
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: SpanIDs are non-deterministic, so late evals and user feedback need a join strategy
- why it matters: Arize’s OTel piece says spanIDs are only available at instantiation and recommends patterns like keeping them in memory or joining on a deterministic ID. That gives engineers a concrete implementation problem to solve when they want to attach evals or thumbs-up/down data after the fact.
- sources: ingest/sources/the-role-of-opentelemetry-in-llm-observability-4.md, ingest/sources/spec-2.md
- suggested format: video_script
- selected: true        <!-- human sets this to true to approve building it -->
- format (human-confirmed): video_script
- generated: true        <!-- the system sets this to true once a draft has been written; never edit by hand -->
