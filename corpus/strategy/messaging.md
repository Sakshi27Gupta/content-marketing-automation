# Messaging: Agent Observability

Grounded in `docs/research/arize-agent-observability-messaging.md` and the six
sources locked in under `docs/PLAN.md`'s "Demo source set" section. Every
generated piece should trace its central claim back to one of these six
sources, not to this file's paraphrase of them.

## Core thesis

Agentic systems fail in ways ordinary software doesn't: a request can succeed
at every individual step (each tool call returns 200, each LLM call returns a
plausible-looking response) and still produce a bad outcome, because the
failure is in the *control flow* — the wrong tool was picked, a subagent
duplicated work another subagent already did, or the system spawned far more
subagents than the task warranted. Anthropic's own account of building a
multi-agent research system names exactly these failure modes, and describes
using an LLM-as-judge to catch them because traditional pass/fail testing
doesn't. Arize's own catalog of common agent failure modes covers overlapping
ground independently. This overlap is itself a messaging asset: two
organizations that build agents for a living, working from different
motivations (Anthropic building the agent, Arize building the observability
layer for agents), arrived at the same list of failure modes.

## Arize's positioning: built on open standards, not a replacement for them

Arize's own explanation of OpenInference is explicit that it sits **on top of**
OpenTelemetry, not instead of it — OpenTelemetry supplies the general-purpose
tracing plumbing (spans, exporters, the wire protocol), and OpenInference adds
the semantic layer an LLM/agent trace specifically needs, including a
dedicated `AGENT` span kind (one of ten defined in the OpenInference spec).
This is the technical answer to "why do agent traces need their own
structure": a plain OpenTelemetry span tells you a function was called and
how long it took; an `AGENT`-kind span additionally carries the structure a
person debugging an agent actually needs — which agent, which step in its
reasoning, which tool it chose and why.

## Third-party validation

LangChain's own blog post on agent frameworks and observability makes a
substantially similar argument, independently. Citing LangChain's post
alongside Arize's own is a deliberate credibility move for the sales-asset
format in particular: "an outside vendor says this too" reads as far less
self-serving than an Arize post alone.

## Citation caveat — carry this forward into every generated piece

The research pass behind the locked-in demo source set explicitly checked, and
ruled out, some specific `gen_ai.*` OpenTelemetry attribute names (e.g.
`gen_ai.agent.id`, `gen_ai.tool.call.id`) — that part of OpenTelemetry's
documentation is mid-migration to a separate repository, and the exact
attribute names didn't hold up under verification. The OpenTelemetry semantic
conventions overview page is still fine to cite in general terms (as the
vendor-neutral standard underneath OpenInference); specific `gen_ai.*`
attribute names must not be pulled from it into generated content.

## Messaging pillars for the generation skills (Module 3)

- "Observability is not logging" — a log line tells you a step happened; a
  trace tells you why the agent chose that step.
- "Purpose-built beats bolted-on" — the `AGENT` span kind exists because
  generic tracing wasn't enough, not as a compatibility afterthought.
- "Open standards, not lock-in" — OpenInference-on-OpenTelemetry, not a
  proprietary format, is the pitch to the Hands-On Engineer persona.
- "The failure modes are structural, not incidental" — silent agent failures
  aren't rare edge cases; Anthropic's own production system hit them.
