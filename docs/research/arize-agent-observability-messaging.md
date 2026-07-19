# Research: Arize's Agent-Observability Messaging

Grounded in the six sources locked in under `docs/PLAN.md`'s "Demo source set"
section. Six research angles, one per source, run in parallel via a
custom Workflow script (6 agents, within the 10-agent cap). Feeds
`corpus/strategy/messaging.md` (Task 4).

## 1. Anthropic's multi-agent failure modes and LLM-as-judge evaluation

Source: https://www.anthropic.com/engineering/multi-agent-research-system

Concrete failure modes Anthropic reports from building its multi-agent
research system:

- **Spawning too many subagents / not knowing when to stop.** "Early agents
  made errors like spawning 50 subagents for simple queries, scouring the web
  endlessly for nonexistent sources, and distracting each other with
  excessive updates."
- **Duplicated work from vague task decomposition.** "One subagent explored
  the 2021 automotive chip crisis while 2 others duplicated work investigating
  current 2025 supply chains, without an effective division of labor." The
  lesson: the lead agent must decompose tasks with explicit, non-overlapping
  objectives.
- **Wrong tool choice.** "An agent searching the web for context that only
  exists in Slack is doomed from the start." Bad tool descriptions send
  agents down completely wrong paths.
- **Low-quality source bias.** "Human testers noticed that our early agents
  consistently chose SEO-optimized content farms over authoritative but less
  highly-ranked sources like academic PDFs or personal blogs."

LLM-as-judge methodology: a single LLM judge (not multiple specialized
judges) scored each output 0.0–1.0 plus a pass/fail grade against a rubric
of factual accuracy, citation accuracy, completeness, source quality, and
tool efficiency — "found that a single LLM call with a single prompt ... was
the most consistent and aligned with human judgements." This let them
"scalably evaluate hundreds of outputs." Caveat: automated judging didn't
catch everything — human testers, not the LLM judge, spotted the SEO-content
bias, so Anthropic kept human review in the loop alongside the rubric.

## 2. Arize's OpenInference-on-OpenTelemetry positioning

Source: https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/

Core positioning: "OpenInference is built on the foundations of OTel, but
with some extra special LLM sauce" — "OpenInference is basically OTel, but
at Arize, we added some extra semantic conventions (attributes) that are
specific to the LLM observability world." Specific technical claims:

- OpenInference adds semantic conventions (attributes) only — no new span
  model, transport, or data format.
- Attributes like `llm.input_message` sit alongside standard OTel fields
  (`start_time`, `end_time`) — additive, not a replacement schema.
- Backward/forward compatible: "those extra semantic attributes in
  OpenInference will just become custom attributes in that new OTel
  compatible back end. They are completely compatible."
- Reuses existing OTel exporters/receivers into Arize Phoenix — no bespoke
  transport tooling.

## 3. Arize's own catalog of common agent failure modes

Source: https://arize.com/blog/common-ai-agent-failures/

Eight recurring failure modes: retrieval noise/context overload,
hallucinated tool-call arguments, recursive loops/inefficient trajectories,
guardrail failures on sensitive actions (cites the Replit "Rogue Agent"
incident, July 2025, running `DROP TABLE` despite explicit instructions not
to), pre-training bias overriding retrieved context, unhandled external API
schema/error changes, instruction drift in long sessions, and
code-generation safety.

**Overlap with the Anthropic post (independent convergence):** context
window strain (Arize's "lost in the middle" ≈ Anthropic's "information loss
in relay"), tool misuse/hallucination, wasteful/inefficient execution
(Arize's "polling tax" ≈ Anthropic's "tool overuse"), cascading/unpredictable
failures, instruction fragility, and — most notably — both independently
make the meta-point that deterministic testing/observability fails here:
Arize frames it as "HTTP 200s masking silent failures needing trace-level
instrumentation"; Anthropic frames it as agents being "non-deterministic
between runs, even with identical prompts."

## 4. LangChain's independent observability stance

Source: https://blog.langchain.com/on-agent-frameworks-and-agent-observability/
(Harrison Chase)

Core argument: agents are non-deterministic systems, so debugging/testing/
monitoring can't be bolted on after the fact. Key line: "with agents, your
app logic is documented in traces, not code" — traces are "the foundation
for agent debugging, monitoring, evals, and more." LangSmith is positioned
as framework-agnostic (works with AutoGen, CrewAI, OpenAI Agents SDK, raw
OpenTelemetry, etc.), citing customers who use LangSmith without adopting
LangChain's own orchestration frameworks.

**Does not mention Arize by name.** Where it agrees with Arize's framing:
both treat observability as framework-agnostic by design, and both treat
tracing as the foundational primitive evals/monitoring build on. Where it
diverges: LangChain's piece is scoped to the engineering workflow only (no
governance/compliance/audit-trail framing, which shows up more in how Arize
positions observability for regulated use cases), and is framed from the
vantage of a framework vendor defending its own ecosystem rather than as a
standalone observability argument.

## 5. The OpenInference spec's AGENT span kind

Source: https://arize-ai.github.io/openinference/spec/

Ten span kinds: LLM, AGENT, CHAIN, TOOL, RETRIEVER, RERANKER, EMBEDDING,
GUARDRAIL, EVALUATOR, PROMPT. AGENT is defined as "a reasoning step in an
autonomous agent. May spawn child spans for tool calls, retrievals, or
nested LLM calls." Key distinctions:

- **AGENT vs. LLM:** an LLM span is one model call; AGENT is the
  orchestrating reasoning loop that may issue multiple LLM calls.
- **AGENT vs. CHAIN:** CHAIN is for *deterministic* sequences with fixed
  execution paths; AGENT is reserved for *autonomous* reasoning where the
  path isn't fixed in advance.

"Every OpenInference trace is a valid OTLP trace" — it defines a concrete
attribute schema and span-kind taxonomy on top of OpenTelemetry, it doesn't
invent a new protocol. Why this matters vs. plain request/response logging:
plain logging collapses everything an agent did into an opaque black box;
the AGENT span kind (as a nestable, first-class kind distinct from CHAIN and
LLM) gives debuggability (walk the parent-child tree to find which tool call
caused a bad outcome), cost/latency attribution to a specific sub-step, and
a way to distinguish autonomous from deterministic parts of a system at a
glance.

## 6. OpenTelemetry semantic conventions overview — with citation caveat

Source: https://opentelemetry.io/docs/specs/semconv/

Semantic conventions define "a common set of (semantic) attributes which
provide meaning to data when collecting, producing, and consuming it,"
across HTTP, databases, messaging, and generative AI/agents. This is the
vendor-neutral layer underneath any given agent framework or observability
vendor (Arize, LangSmith, etc.) — shared naming so a trace from one
framework, viewed in a different vendor's UI, uses the same attribute names.

**⚠️ Citation caveat — carry this forward into every generated piece:** the
Generative AI section of the main semantic-conventions docs has been moved
wholesale to a separate repository (`open-telemetry/semantic-conventions-genai`).
The page shows only a "Moved to the OpenTelemetry GenAI semantic conventions
repository" redirect note. Specific attribute names like `gen_ai.agent.id`
or `gen_ai.tool.call.id` — that you might see in blog posts or older spec
snapshots — **should NOT be treated as stable, canonical identifiers right
now**. They are actively being redefined/relocated as the GenAI conventions
get spun out into their own repo. **Do not cite specific `gen_ai.*`
attribute names in any generated content** — the general semconv page is
still fine to cite as the vendor-neutral standard underneath OpenInference,
but not for specific attribute names.
