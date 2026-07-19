## Opportunity: Anthropic’s 50-subagent bug shows why delegation needs trace-level observability
- why it matters: Anthropic says early agents spawned 50 subagents for simple queries, duplicated work, and wasted effort when task boundaries were vague. That gives the Hands-On Engineer a concrete failure mode to debug and the Technical Buyer a proof point that agent quality depends on observability into delegation, not just model quality.
- sources: ingest/sources/multi-agent-research-system-3.md, ingest/sources/on-agent-frameworks-and-agent-observability-3.md
- suggested format: technical_explainer
- selected: true        <!-- human sets this to true to approve building it -->
- format (human-confirmed): technical_explainer
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: OpenTelemetry alone is too generic for agent traces; OpenInference adds the agent-specific semantic layer
- why it matters: The spec says OpenTelemetry gives the generic tracing plumbing, while OpenInference adds AI-specific structure like an `AGENT` span kind, tool calls, retrievals, and reasoning steps. This is a clean sales case for the Technical Buyer: it frames Arize’s approach as standards-based, not lock-in, while explaining why generic traces are not enough for agents.
- sources: ingest/sources/spec.md, ingest/sources/semconv.md, ingest/sources/the-role-of-opentelemetry-in-llm-observability-3.md
- suggested format: sales_asset
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

## Opportunity: LLM teams need span IDs or deterministic IDs to join delayed evals and user feedback
- why it matters: Arize’s OTel article says evals and thumbs-up/thumbs-down signals often arrive later, so they must be joined back to existing traces using a spanID, in-memory storage, or a deterministic ID. That makes a practical engineering story for showing how observability data stays actionable after the request is over.
- sources: ingest/sources/the-role-of-opentelemetry-in-llm-observability-3.md, ingest/sources/spec.md
- suggested format: video_script
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
