# Module 2: Identify Content Opportunities Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** Turn one ingested batch (Module 1's batch manifest plus its normalized sources) into a short, human-reviewable list of content opportunities — grounded in Arize's own audience personas and messaging — written to `corpus/opportunities/<date>-<slug>.md` for a human to select from.

**Architecture:** All judgment lives in three markdown files: `corpus/strategy/personas.md`, `corpus/strategy/messaging.md`, and `skills/identify_opportunities.md`. `src/content_automation/opportunities.py` is a thin, deterministic wrapper — it reads the batch manifest and the strategy docs, calls the OpenAI Agents SDK exactly once with `skills/identify_opportunities.md` as the system prompt and a structured `output_type`, then formats the model's structured response into the exact checklist schema Module 3 depends on. `generate_content.py`'s `ingest` subcommand gains the `--formats`/`--num-opportunities` flags and calls this function last, after Module 1's fetch-and-batch step already ran.

**Tech Stack:** OpenAI Agents SDK (`agents.Agent`, `agents.Runner`, structured `output_type` via `pydantic.BaseModel`), `src/content_automation/tracing.py` (`configure_tracing`, `flush`, both already implemented in Module 0), pytest + monkeypatch for the mocked-Agents-SDK unit tests, the `ax` CLI for trace verification.

A note on one apparent tension with `CLAUDE.md`'s "agents never write to the corpus directly" rule: `docs/PLAN.md`'s Module 2 section is explicit that the system's output is `corpus/opportunities/<date>-<slug>.md`, and the pipeline diagram's `H1` box shows a human editing that exact file in place (not a promote-from-scratch step like Module 4's `publish`). `corpus/opportunities/` is therefore a deliberate, PLAN.md-sanctioned exception to the general corpus-is-read-only rule — `corpus/strategy/` and `corpus/published/` remain human-owned/promote-only.

## Global Constraints
- Branch: create and work on `module-2-identify-content-opportunities` off `main` before Task 1 (by the time this module starts, main already has every earlier module merged in).
- Every task ends in exactly one commit. Never batch two tasks into one commit, never leave a task uncommitted.
- No mocks and no stubs in the exit-criteria task. The final verification must call the real OpenAI API using OPENAI_API_KEY from .env, and — for any task that runs an LLM call — confirm a real trace landed in Arize AX (project content-marketing-automation) using the ax CLI, the same way Module 0's tracing was verified (ax spans export / ax projects list, with SSL_CERT_FILE=/etc/ssl/cert.pem set first if needed on macOS).
- Any task that authors a skill file, a corpus/strategy file, a persona, a voice guide, or a rubric (i.e. judgment content, not code) must be preceded by a dedicated research task: a small (≤10-agent) custom Workflow script that fans out parallel research angles and saves cited findings to `docs/research/`, which the authoring task then reads and cites by path before writing a word of judgment content. Tasks 1, 3, and 5 below are the concrete instances of this rule (each is a research task immediately followed by the authoring task it grounds — Task 1 → Task 2, Task 3 → Task 4, Task 5 → Task 6). Never author judgment content from your own unaided opinion.

---

## File Structure

- `docs/research/technical-audience-personas.md` — combined, cited findings on who reads Arize's technical content and how peers frame their technical audience (input to Task 2).
- `corpus/strategy/personas.md` — the two audience personas (technical buyer, hands-on engineer) that ground every skill in this project.
- `docs/research/arize-agent-observability-messaging.md` — combined, cited findings on Arize's own agent-observability positioning, grounded in the six locked demo sources (input to Task 4).
- `corpus/strategy/messaging.md` — Arize's positioning on agent observability, grounded in the locked-in demo source set.
- `docs/research/content-opportunity-rubric.md` — combined, cited findings on what makes a strong B2B technical content angle and how editorial teams evaluate ideas (input to Task 6).
- `skills/identify_opportunities.md` — the system prompt/playbook the OpenAI Agents SDK agent uses to propose content opportunities.
- `src/content_automation/opportunities.py` — `propose_opportunities(batch_path: Path, formats: list[str], num_opportunities: int, opportunities_dir: Path = OPPORTUNITIES_DIR) -> Path`: Module 1's real, minimal (zero-angle) function body replaced with a real Agents SDK call; the signature, parameter names, and types never change. Writes `corpus/opportunities/<date>-<slug>.md` (same basename convention Module 1 already established).
- `tests/test_opportunities.py` — unit tests for `propose_opportunities` with a mocked Agents SDK call.
- `generate_content.py` — modified: only `run_ingest`'s body changes (Module 1 already wired `--formats`/`--num-opportunities` parsing, format validation against `FORMATS`, and the call into `propose_opportunities`); func-based dispatch (`.set_defaults(func=...)` / `args.func(args)`) and the `run_ingest`/`run_generate`/`run_publish` names are untouched.
- `tests/test_generate_content.py` — modified: tests updated so the mocked `propose_opportunities` call sites match its real four-parameter signature (`batch_path`, `formats`, `num_opportunities`, `opportunities_dir`).
- `scripts/verify_module2.sh` — one-off script that runs the real end-to-end `ingest` command against the locked demo source set and checks Arize AX for a trace (exit-criteria evidence).

## Tasks

### Task 1: Research technical GTM audience personas (workflow, max 10 agents)

This task researches who Arize's technical content is actually for, so `corpus/strategy/personas.md` (Task 2) is grounded in evidence rather than guesswork. Five angles, one agent each: (1) who actually reads and engages with Arize's own technical blog/docs; (2) what a technical buyer (VP Eng, Head of AI/ML Platform) cares about when evaluating an observability/tracing tool; (3) what a hands-on engineer (ML engineer, SRE, platform engineer) cares about day to day when adopting one; (4) how LangChain frames and writes to its technical audience; (5) how Anthropic frames and writes to its technical/developer audience.

```javascript
export const meta = {
  name: 'technical-audience-personas-research',
  description: 'Research who reads Arize technical content and how peers frame their technical audience',
  phases: [{ title: 'Research' }],
}
phase('Research')
const ANGLES = [
  { key: 'arize-reader-profile', prompt: "Research who actually reads and engages with Arize AI's technical blog and documentation (arize.com/blog, arize.com/docs) — job titles, seniority, and whether they arrive via search, social, or referral. Cite specific pages, LinkedIn/company data, or public case studies where possible." },
  { key: 'technical-buyer-priorities', prompt: 'Research what a technical buyer (e.g. VP of Engineering, Head of AI/ML Platform, Director of Data Science) evaluating an LLM observability or agent-tracing tool cares about when making a purchase decision — risk, cost of an outage, vendor lock-in, integration effort, procurement process. Cite analyst reports, vendor comparison pages, or buyer-persona research.' },
  { key: 'hands-on-engineer-priorities', prompt: 'Research what a hands-on engineer (ML engineer, SRE, platform engineer) integrating an observability or tracing SDK actually cares about day to day — ease of instrumentation, whether it is open-standard (OpenTelemetry) vs proprietary, debugging workflow, whether docs have runnable code. Cite developer surveys, HN/Reddit discussion, or SDK adoption case studies.' },
  { key: 'langchain-audience-framing', prompt: 'Research how LangChain frames and writes to its technical audience across its blog (blog.langchain.com), docs, and marketing — tone, level of technical depth, who it explicitly addresses (builders vs. buyers). Cite specific LangChain posts/pages.' },
  { key: 'anthropic-audience-framing', prompt: 'Research how Anthropic frames and writes to its technical/developer audience across its engineering blog (anthropic.com/engineering) and docs — tone, level of technical depth, how it balances researcher-facing and engineer-facing content. Cite specific Anthropic posts/pages.' },
]
const results = await parallel(ANGLES.map(a => () =>
  agent(a.prompt, { label: `research:${a.key}` })
))
return results.filter(Boolean)
```

**Files:**
- Create: `docs/research/technical-audience-personas.md`

**Interfaces:**
- Consumes: `CLAUDE.md`'s statement that the audience is "a technical GTM / developer-adjacent audience"; `docs/PLAN.md`'s "What we generate" section (the three formats and their intended readers).
- Produces: `docs/research/technical-audience-personas.md`, required reading for Task 2.

- [ ] **Step 1: Create the module branch**
```bash
git checkout -b module-2-identify-content-opportunities main
```
- [ ] **Step 2: Invoke the workflow and save findings** — Run the Workflow tool with the exact script above. Combine the five agents' results into one markdown file with per-claim citations (source URLs), saved to `docs/research/technical-audience-personas.md`.
- [ ] **Step 3: Commit**
```bash
git add docs/research/technical-audience-personas.md
git commit -m "Add research: technical GTM audience personas"
```

---

### Task 2: Author corpus/strategy/personas.md

**Files:**
- Create: `corpus/strategy/personas.md`
- Test: `tests/test_personas_doc.py`

**Interfaces:**
- Consumes: `docs/research/technical-audience-personas.md` (Task 1, required reading — must be cited by path in this file's header).
- Produces: `corpus/strategy/personas.md`, read by `propose_opportunities` in Task 7 (via `corpus/strategy/*.md` glob) and by every generation skill in Module 3.

- [ ] **Step 1: Write the failing test**
```python
# tests/test_personas_doc.py
from pathlib import Path


def test_personas_doc_cites_research_and_covers_both_personas():
    text = Path("corpus/strategy/personas.md").read_text()
    assert "docs/research/technical-audience-personas.md" in text
    assert "## Technical Buyer" in text
    assert "## Hands-On Engineer" in text
    assert "LangChain" in text
    assert "Anthropic" in text
```
- [ ] **Step 2: Run test, confirm it fails**
```bash
pytest tests/test_personas_doc.py -v
```
Expected failure: `FileNotFoundError: [Errno 2] No such file or directory: 'corpus/strategy/personas.md'`

- [ ] **Step 3: Minimal implementation**
```markdown
<!-- corpus/strategy/personas.md -->
# Audience Personas

Grounded in `docs/research/technical-audience-personas.md`. Every skill in this
project (`skills/identify_opportunities.md` and the three generation skills in
Module 3) should write for one or both of the two personas below, not a vague
"developer audience."

## Technical Buyer

Titles: VP of Engineering, Head of AI/ML Platform, Director of Data Science.
This person is not the one writing code against the tool, but they own the
decision to bring it in and the budget line that pays for it.

What they care about, in priority order:
- **Risk.** What does it cost the business when an agentic feature fails
  silently in production, and does this tool actually reduce that risk?
- **Vendor credibility.** Is this a real, defensible technical position, or a
  marketing repackaging of something they could get for free? Third-party
  validation (a competitor or a neutral standards body saying the same thing)
  matters more to this reader than it does to the hands-on engineer.
- **Integration cost and lock-in.** Does adopting this create a new silo, or
  does it sit on open standards their team already trusts?
- **Procurement-friendly proof.** Case studies, ROI framing, "why now" content
  that a director-level reader can forward internally without translation.

Content this persona responds to: sales-asset-style briefs with a clear
problem/proof/ask structure, and technical explainers that open with a
business-relevant failure story before going deep.

## Hands-On Engineer

Titles: ML engineer, platform engineer, SRE, backend engineer bolting an agent
onto an existing service.

What they care about, in priority order:
- **Does it actually work.** Concrete before/after: a real trace, a real span
  tree, not a diagram of one.
- **Openness over lock-in.** Built on OpenTelemetry rather than a proprietary
  format is a strong trust signal to this reader specifically — it means they
  can leave without re-instrumenting everything.
- **Low-friction instrumentation.** How many lines of code, how invasive, does
  it show up in a normal PR review.
- **Docs with runnable code**, not prose that describes behavior without
  showing it.

Content this persona responds to: long-form technical explainers with real
code and real span/trace examples, and video scripts that show a screen, not a
slide deck.

## What competitors' framing tells us

- **LangChain** writes almost entirely to the hands-on engineer: concrete,
  code-forward, assumes the reader is mid-build right now. It rarely addresses
  a buyer persona directly — the buyer is expected to arrive via the engineer.
- **Anthropic**'s engineering blog splits the difference deliberately: it
  reads as researcher-to-researcher in places, but is written concretely
  enough (specific failure modes, specific numbers) that a platform engineer
  gets full value from it too. This is the model to imitate for the technical
  explainer format in Module 3: buyer-relevant framing at the top, engineer-
  grade specificity all the way through.

## Implication for this pipeline

- `technical_explainer` and `video_script` should default toward the
  **Hands-On Engineer** — show the trace, show the code.
- `sales_asset` should default toward the **Technical Buyer** — lead with the
  risk/cost framing, one proof point, one ask.
- `skills/identify_opportunities.md` should tag each proposed opportunity's
  "why it matters" in terms one of these two personas would recognize, not in
  generic marketing language.
```

- [ ] **Step 4: Run test, confirm it passes**
```bash
pytest tests/test_personas_doc.py -v
```
Expected output: `1 passed`

- [ ] **Step 5: Commit**
```bash
git add corpus/strategy/personas.md tests/test_personas_doc.py
git commit -m "Author corpus/strategy/personas.md from audience research"
```

---

### Task 3: Research Arize's agent-observability messaging (workflow, max 10 agents)

This task researches Arize's own positioning on agent observability, grounded specifically in the six sources locked in under `docs/PLAN.md`'s "Demo source set" section, so `corpus/strategy/messaging.md` (Task 4) is traceable to real material rather than invented claims. Six angles, one per locked source: (1) Anthropic's multi-agent failure modes and LLM-as-judge evaluation; (2) Arize's OpenInference-on-OpenTelemetry positioning; (3) Arize's own catalog of common agent failure modes; (4) LangChain's independent observability stance; (5) the OpenInference spec's `AGENT` span kind; (6) the OpenTelemetry semantic-conventions overview, explicitly flagging the `gen_ai.*` attribute-name caveat already called out in `docs/PLAN.md`.

```javascript
export const meta = {
  name: 'agent-observability-messaging-research',
  description: "Research Arize's own positioning on agent observability, grounded in the locked-in demo source set",
  phases: [{ title: 'Research' }],
}
phase('Research')
const ANGLES = [
  { key: 'anthropic-multiagent-failure-modes', prompt: 'Read https://www.anthropic.com/engineering/multi-agent-research-system and summarize the concrete failure modes it describes (agents spawning too many subagents, picking the wrong tool, duplicating work) and how Anthropic used an LLM-as-judge to evaluate output quality. Quote or closely paraphrase the specific examples, with the URL as citation.' },
  { key: 'arize-otel-positioning', prompt: 'Read https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/ and summarize exactly how Arize positions OpenInference relative to OpenTelemetry (built on top of, not a replacement for). Note any specific technical claims made, with the URL as citation.' },
  { key: 'arize-agent-failure-catalog', prompt: 'Read https://arize.com/blog/common-ai-agent-failures/ and summarize the catalog of common agent failure modes it describes. Note which failure modes overlap with the Anthropic multi-agent post. Cite the URL.' },
  { key: 'langchain-observability-stance', prompt: "Read https://blog.langchain.com/on-agent-frameworks-and-agent-observability/ and summarize LangChain's independent perspective on why agent observability matters. Note where it agrees or disagrees with Arize's framing. Cite the URL." },
  { key: 'openinference-spec-grounding', prompt: 'Read https://arize-ai.github.io/openinference/spec/ and summarize the span kinds it defines, especially the dedicated AGENT span kind, and why that structure matters for tracing agentic systems specifically (vs. plain request/response logging). Cite the URL.' },
  { key: 'otel-semconv-grounding', prompt: 'Read https://opentelemetry.io/docs/specs/semconv/ and summarize its role as a vendor-neutral standard underneath agent-specific tooling. Explicitly flag that specific gen_ai.* attribute names (e.g. gen_ai.agent.id, gen_ai.tool.call.id) are mid-migration to a separate repository and should not be cited as stable — note this caveat clearly. Cite the URL.' },
]
const results = await parallel(ANGLES.map(a => () =>
  agent(a.prompt, { label: `research:${a.key}` })
))
return results.filter(Boolean)
```

**Files:**
- Create: `docs/research/arize-agent-observability-messaging.md`

**Interfaces:**
- Consumes: `docs/PLAN.md`'s "Demo source set (locked in)" section (the six URLs and the citation caveat about `gen_ai.*` attribute names).
- Produces: `docs/research/arize-agent-observability-messaging.md`, required reading for Task 4.

- [ ] **Step 1: Invoke the workflow and save findings** — Run the Workflow tool with the exact script above. Combine the six agents' results into one markdown file with per-claim citations (source URLs), saved to `docs/research/arize-agent-observability-messaging.md`. Explicitly preserve the `gen_ai.*` attribute-name caveat from the OTel semconv angle.
- [ ] **Step 2: Commit**
```bash
git add docs/research/arize-agent-observability-messaging.md
git commit -m "Add research: Arize agent-observability messaging, grounded in the locked demo sources"
```

---

### Task 4: Author corpus/strategy/messaging.md

**Files:**
- Create: `corpus/strategy/messaging.md`
- Test: `tests/test_messaging_doc.py`

**Interfaces:**
- Consumes: `docs/research/arize-agent-observability-messaging.md` (Task 3, required reading — cited by path in this file's header).
- Produces: `corpus/strategy/messaging.md`, read by `propose_opportunities` in Task 7 and by every generation skill in Module 3.

- [ ] **Step 1: Write the failing test**
```python
# tests/test_messaging_doc.py
from pathlib import Path


def test_messaging_doc_cites_research_and_covers_positioning():
    text = Path("corpus/strategy/messaging.md").read_text()
    assert "docs/research/arize-agent-observability-messaging.md" in text
    assert "OpenInference" in text
    assert "OpenTelemetry" in text
    assert "LangChain" in text
    assert "gen_ai." in text  # citation caveat must be carried forward
```
- [ ] **Step 2: Run test, confirm it fails**
```bash
pytest tests/test_messaging_doc.py -v
```
Expected failure: `FileNotFoundError: [Errno 2] No such file or directory: 'corpus/strategy/messaging.md'`

- [ ] **Step 3: Minimal implementation**
```markdown
<!-- corpus/strategy/messaging.md -->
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
```

- [ ] **Step 4: Run test, confirm it passes**
```bash
pytest tests/test_messaging_doc.py -v
```
Expected output: `1 passed`

- [ ] **Step 5: Commit**
```bash
git add corpus/strategy/messaging.md tests/test_messaging_doc.py
git commit -m "Author corpus/strategy/messaging.md grounded in the locked demo sources"
```

---

### Task 5: Research B2B technical content-opportunity rubric (workflow, max 10 agents)

This task researches what makes a content angle worth building and how to specify that judgment clearly enough for an LLM agent to apply it consistently, so `skills/identify_opportunities.md` (Task 6) is grounded rather than improvised. Five angles: (1) what makes a strong B2B technical content hook; (2) how editorial teams evaluate whether a pitch is worth writing; (3) named rubric criteria — specificity, timeliness, provability; (4) how developer-marketing/DevRel teams match an angle to a format; (5) best practices for prompting an LLM to produce structured, gradeable ideation output.

```javascript
export const meta = {
  name: 'content-opportunity-rubric-research',
  description: 'Research what makes a strong B2B technical content angle and how editorial teams evaluate ideas',
  phases: [{ title: 'Research' }],
}
phase('Research')
const ANGLES = [
  { key: 'b2b-technical-hooks', prompt: 'Research what makes a strong B2B technical content angle or hook — specificity over generality, contrarian framing, a concrete failure story vs. an abstract claim. Cite content-strategy or developer-marketing sources.' },
  { key: 'editorial-pitch-evaluation', prompt: 'Research how editorial and content-strategy teams evaluate whether a pitched idea is worth writing — pitch rubrics, headline tests, "so what" tests. Cite editorial style guides or content-strategy playbooks.' },
  { key: 'rubric-criteria-specificity-timeliness-provability', prompt: 'Research concrete, named rubric criteria used in content strategy to score an idea, specifically specificity, timeliness, and provability (can it be backed by a citable source) — find named frameworks or checklists that use these or equivalent criteria. Cite sources.' },
  { key: 'developer-marketing-format-fit', prompt: 'Research how developer-marketing / DevRel teams decide which content format (long-form technical explainer vs. short sales brief vs. video/demo script) fits a given content angle. Cite DevRel or developer-marketing sources.' },
  { key: 'prompting-for-structured-ideation', prompt: 'Research best practices for prompting an LLM agent to output structured, gradeable content-angle proposals (clear required fields, avoiding vague filler ideas, forcing traceability to source material). Cite prompt-engineering or applied-LLM sources.' },
]
const results = await parallel(ANGLES.map(a => () =>
  agent(a.prompt, { label: `research:${a.key}` })
))
return results.filter(Boolean)
```

**Files:**
- Create: `docs/research/content-opportunity-rubric.md`

**Interfaces:**
- Consumes: `docs/PLAN.md`'s Module 2 section ("Which formats it's allowed to suggest," "How many opportunities it proposes," and the opportunities checklist schema).
- Produces: `docs/research/content-opportunity-rubric.md`, required reading for Task 6.

- [ ] **Step 1: Invoke the workflow and save findings** — Run the Workflow tool with the exact script above. Combine the five agents' results into one markdown file with per-claim citations (source URLs), saved to `docs/research/content-opportunity-rubric.md`.
- [ ] **Step 2: Commit**
```bash
git add docs/research/content-opportunity-rubric.md
git commit -m "Add research: B2B technical content-opportunity rubric"
```

---

### Task 6: Author skills/identify_opportunities.md

**Files:**
- Create: `skills/identify_opportunities.md`
- Test: `tests/test_identify_opportunities_skill.py`

**Interfaces:**
- Consumes: `docs/research/content-opportunity-rubric.md` (Task 5, required reading — cited by path in this file's header); `corpus/strategy/personas.md` (Task 2) and `corpus/strategy/messaging.md` (Task 4) by reference (the skill instructs the model to use them, but does not itself read them from disk — `propose_opportunities` in Task 7 loads them and passes their text in as input).
- Produces: `skills/identify_opportunities.md`, used as the `instructions` string for the `agents.Agent` built in Task 7. Its required output fields (`title`, `why_it_matters`, `sources`, `suggested_format`) must match the `Opportunity` Pydantic model defined in Task 7 exactly.

- [ ] **Step 1: Write the failing test**
```python
# tests/test_identify_opportunities_skill.py
from pathlib import Path


def test_identify_opportunities_skill_cites_research_and_rubric():
    text = Path("skills/identify_opportunities.md").read_text()
    assert "docs/research/content-opportunity-rubric.md" in text
    assert "why_it_matters" in text
    assert "suggested_format" in text
    lowered = text.lower()
    assert "specificity" in lowered
    assert "timeliness" in lowered
    assert "provability" in lowered
```
- [ ] **Step 2: Run test, confirm it fails**
```bash
pytest tests/test_identify_opportunities_skill.py -v
```
Expected failure: `FileNotFoundError: [Errno 2] No such file or directory: 'skills/identify_opportunities.md'`

- [ ] **Step 3: Minimal implementation**
```markdown
<!-- skills/identify_opportunities.md -->
# Skill: Identify Content Opportunities

Grounded in `docs/research/content-opportunity-rubric.md`. You are given, in
the user message: the full text of one ingest batch manifest, the full text of
every source in that batch, `corpus/strategy/personas.md`,
`corpus/strategy/messaging.md`, and a "Constraints for this run" block listing
the allowed output formats and exactly how many opportunities to propose.

## Your job

Propose up to the number of content opportunities requested in the
Constraints block — never more, and fewer rather than padding the list if the
sources can't honestly support that many (see the rubric below). Each
opportunity is a distinct content *angle*, not a summary of a source. An
angle names a specific, defensible
claim a piece of content could make, and points at exactly which part of the
provided sources supports that claim.

## Rubric — apply all three to every candidate angle before proposing it

- **Specificity.** Reject angles that could be written about any observability
  tool ("logging is important"). Keep angles that only make sense because of
  what's actually in these specific sources ("Anthropic's own production
  system hit the exact failure mode — subagents duplicating work — that
  Arize's failure-mode catalog independently names").
- **Timeliness.** Prefer angles tied to something concrete and current in the
  sources (a named failure mode, a named technical mechanism, a specific
  disagreement or agreement between sources) over evergreen generalities.
- **Provability.** Every angle must be traceable to specific source file(s) in
  this batch. If you cannot point to a specific passage that supports the
  angle, do not propose it. Do not invent facts, statistics, or attribute
  names not present in the sources — in particular, do not cite specific
  `gen_ai.*` OpenTelemetry attribute names even if you have seen them
  elsewhere; `corpus/strategy/messaging.md` explains why.

## Matching an angle to a persona and a format

Use `corpus/strategy/personas.md` to decide which persona (Technical Buyer or
Hands-On Engineer) an angle speaks to, and let that drive your
`suggested_format`:
- An angle that leads with cost/risk and needs one proof point and one ask →
  `sales_asset` (Technical Buyer).
- An angle that needs real depth, a real trace/span example, or a real
  mechanism explained end to end → `technical_explainer` (Hands-On Engineer).
- An angle that is best shown rather than told (a before/after, a demo moment)
  → `video_script` (Hands-On Engineer).

You may only suggest a format that appears in the "Allowed formats" list in
the Constraints block. Never suggest a format outside that list.

## Output schema — required, exact field names

Return a list of opportunities. Each opportunity has exactly these fields:

- `title` — a short, specific name for the angle (this becomes the
  `## Opportunity: <title>` heading).
- `why_it_matters` — one to two sentences, specific to the sources provided,
  explaining why this angle matters to the persona it targets. Never write a
  generic marketing sentence that could apply to any tool.
- `sources` — a list of the exact source file paths (as given to you in the
  user message, e.g. `ingest/sources/some-post.md`) that ground this angle.
  Must be a subset of the sources actually provided in this run.
- `suggested_format` — exactly one of the formats listed in "Allowed formats."

Do not include any field other than these four. Do not decide `selected` or
`format (human-confirmed)` — those are set by a human after you propose the
angle, never by you.
```

- [ ] **Step 4: Run test, confirm it passes**
```bash
pytest tests/test_identify_opportunities_skill.py -v
```
Expected output: `1 passed`

- [ ] **Step 5: Commit**
```bash
git add skills/identify_opportunities.md tests/test_identify_opportunities_skill.py
git commit -m "Author skills/identify_opportunities.md from content-rubric research"
```

---

### Task 7: Implement propose_opportunities in src/content_automation/opportunities.py

**Files:**
- Modify: `src/content_automation/opportunities.py` (replaces Module 1's placeholder-free minimal stub with the real OpenAI Agents SDK call)
- Test: `tests/test_opportunities.py`

**Interfaces:**
- Consumes:
  - `ingest/batches/<date>-<slug>.md` (Module 1 output, written by `write_batch_manifest`). Schema consumed exactly: YAML frontmatter with fields `batch_slug`, `created_at` (ISO8601 UTC string), `formats`, `num_opportunities` — there is no `date` field anywhere in this schema — followed by a `## Sources` section listing one `- ingest/sources/<slug>.md` line per ingested source.
  - `FORMATS` dict from `src/content_automation/formats.py` (Module 1):
    ```python
    FORMATS = {
        "technical_explainer": "skills/generate_technical_explainer.md",
        "sales_asset": "skills/generate_sales_asset.md",
        "video_script": "skills/generate_video_script.md",
    }
    ```
  - `corpus/strategy/personas.md`, `corpus/strategy/messaging.md` (Tasks 2, 4 — read via `corpus/strategy/*.md` glob).
  - `skills/identify_opportunities.md` (Task 6).
  - `src.content_automation.tracing.configure_tracing()` / `flush()` (Module 0).
- Produces:
  - `corpus/opportunities/<date>-<slug>.md` (same basename as the batch manifest it was built from), one `## Opportunity: <title>` block per proposed opportunity, each with exactly these fields, verbatim: `- why it matters: ...`, `- sources: ...`, `- suggested format: ...`, `- selected: false`, `- format (human-confirmed): `, `- generated: false`.
  - `propose_opportunities(batch_path: Path, formats: list[str], num_opportunities: int, opportunities_dir: Path = OPPORTUNITIES_DIR) -> Path` — Module 1's exact real signature (defined in Task 5 of Module 1's plan); this task replaces only the function *body*, never the signature, parameter names, or types. Returns the `Path` written, consumed by `generate_content.py` in Task 8.

- [ ] **Step 1: Write the failing test**
```python
# tests/test_opportunities.py
from pathlib import Path

import pytest

from content_automation import opportunities as opp_mod
from content_automation.opportunities import propose_opportunities, MAX_OPPORTUNITIES


class FakeRunResult:
    def __init__(self, final_output):
        self.final_output = final_output


@pytest.fixture
def fake_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    (tmp_path / "skills").mkdir()
    (tmp_path / "skills" / "identify_opportunities.md").write_text(
        "# Identify Opportunities skill\n\nPropose content angles.\n"
    )

    (tmp_path / "corpus" / "strategy").mkdir(parents=True)
    (tmp_path / "corpus" / "strategy" / "personas.md").write_text(
        "# Personas\n\nTechnical buyer and hands-on engineer.\n"
    )
    (tmp_path / "corpus" / "strategy" / "messaging.md").write_text(
        "# Messaging\n\nAgent observability requires purpose-built tracing.\n"
    )

    (tmp_path / "ingest" / "sources").mkdir(parents=True)
    (tmp_path / "ingest" / "sources" / "common-ai-agent-failures.md").write_text(
        "# Common AI agent failures\n\nAgents fail silently without tracing.\n"
    )
    (tmp_path / "ingest" / "sources" / "multi-agent-research-system.md").write_text(
        "# Multi-agent research system\n\nSubagents duplicate work without limits.\n"
    )

    (tmp_path / "ingest" / "batches").mkdir(parents=True)
    batch_path = tmp_path / "ingest" / "batches" / "2026-07-19-agent-observability.md"
    batch_path.write_text(
        "---\n"
        "batch_slug: 2026-07-19-agent-observability\n"
        "created_at: 2026-07-19T19:44:23Z\n"
        "formats: technical_explainer,sales_asset,video_script\n"
        "num_opportunities: 3\n"
        "---\n\n"
        "## Sources\n"
        "- ingest/sources/common-ai-agent-failures.md\n"
        "- ingest/sources/multi-agent-research-system.md\n"
    )
    return batch_path


def test_propose_opportunities_writes_checklist_schema(fake_project, monkeypatch):
    batch_path = fake_project

    fake_output = opp_mod.OpportunityBatch(
        opportunities=[
            opp_mod.Opportunity(
                title="Why silent agent failures demand real tracing",
                why_it_matters="Ties directly to the source's point about silent failures.",
                sources=[
                    "ingest/sources/common-ai-agent-failures.md",
                    "ingest/sources/multi-agent-research-system.md",
                ],
                suggested_format="technical_explainer",
            )
        ]
    )

    async def fake_run(agent, input):
        return FakeRunResult(final_output=fake_output)

    monkeypatch.setattr("agents.Runner.run", fake_run)

    result_path = propose_opportunities(
        batch_path,
        formats=["technical_explainer", "sales_asset", "video_script"],
        num_opportunities=3,
    )

    assert result_path == Path("corpus/opportunities/2026-07-19-agent-observability.md")
    text = result_path.read_text()

    assert "## Opportunity: Why silent agent failures demand real tracing" in text
    assert "- why it matters: Ties directly to the source's point about silent failures." in text
    assert (
        "- sources: ingest/sources/common-ai-agent-failures.md, "
        "ingest/sources/multi-agent-research-system.md" in text
    )
    assert "- suggested format: technical_explainer" in text
    assert "- selected: false        <!-- human sets this to true to approve building it -->" in text
    assert (
        "- format (human-confirmed): <!-- leave blank to accept the suggestion, "
        "or write a different format -->" in text
    )
    assert (
        "- generated: false        <!-- the system sets this to true once a draft "
        "has been written; never edit by hand -->" in text
    )


def test_propose_opportunities_clamps_to_hard_cap(fake_project, monkeypatch, capsys):
    batch_path = fake_project

    many = opp_mod.OpportunityBatch(
        opportunities=[
            opp_mod.Opportunity(
                title=f"Angle {i}",
                why_it_matters="reason",
                sources=["ingest/sources/common-ai-agent-failures.md"],
                suggested_format="technical_explainer",
            )
            for i in range(7)
        ]
    )

    async def fake_run(agent, input):
        return FakeRunResult(final_output=many)

    monkeypatch.setattr("agents.Runner.run", fake_run)

    result_path = propose_opportunities(
        batch_path,
        formats=["technical_explainer"],
        num_opportunities=7,
    )

    text = result_path.read_text()
    assert text.count("## Opportunity:") == MAX_OPPORTUNITIES
    captured = capsys.readouterr()
    assert "clamped --num-opportunities from 7 to 5" in captured.out


def test_propose_opportunities_rejects_unknown_format(fake_project):
    with pytest.raises(ValueError, match="Unknown format"):
        propose_opportunities(fake_project, formats=["not_a_real_format"], num_opportunities=3)
```

- [ ] **Step 2: Run test, confirm it fails**
```bash
pytest tests/test_opportunities.py -v
```
Expected failure: `ImportError: cannot import name 'OpportunityBatch' from 'content_automation.opportunities'` (Module 1's stub does not define `Opportunity`/`OpportunityBatch` or call the Agents SDK).

- [ ] **Step 3: Minimal implementation**
```python
# src/content_automation/opportunities.py
"""Module 2: propose content opportunities from an ingested batch.

Reads the batch manifest written by Module 1's write_batch_manifest()
(ingest/batches/<date>-<slug>.md), the strategy docs in corpus/strategy/*.md,
and skills/identify_opportunities.md, then calls the OpenAI Agents SDK to
propose content angles. Writes the result to corpus/opportunities/<date>-<slug>.md
in the checklist schema from docs/PLAN.md.

This replaces ONLY the function body of Module 1's propose_opportunities
(src/content_automation/opportunities.py, Task 5 of Module 1's plan) — the
signature, parameter names, and types are Module 1's and never change here.
"""

from __future__ import annotations

import asyncio
import re
from pathlib import Path

from pydantic import BaseModel

from content_automation.formats import FORMATS
from content_automation.tracing import configure_tracing, flush

SKILL_PATH = Path("skills/identify_opportunities.md")
STRATEGY_DIR = Path("corpus/strategy")
OPPORTUNITIES_DIR = Path("corpus/opportunities")
MAX_OPPORTUNITIES = 5


class Opportunity(BaseModel):
    title: str
    why_it_matters: str
    sources: list[str]
    suggested_format: str


class OpportunityBatch(BaseModel):
    opportunities: list[Opportunity]


def _parse_batch_manifest(batch_path: Path) -> tuple[str, list[str]]:
    """Returns (raw_manifest_text, source_paths) read from the Module 1 batch
    manifest: YAML frontmatter (batch_slug, created_at, formats,
    num_opportunities — there is no 'date' field) followed by a '## Sources'
    section listing '- ingest/sources/<slug>.md' lines.
    """
    text = Path(batch_path).read_text()
    source_paths = re.findall(r"^- (ingest/sources/\S+\.md)\s*$", text, flags=re.MULTILINE)
    return text, source_paths


def _read_strategy_docs() -> str:
    parts = []
    for path in sorted(STRATEGY_DIR.glob("*.md")):
        parts.append(f"### {path}\n\n{path.read_text()}")
    return "\n\n".join(parts)


def propose_opportunities(
    batch_path: Path,
    formats: list[str],
    num_opportunities: int,
    opportunities_dir: Path = OPPORTUNITIES_DIR,
) -> Path:
    """Reads the batch manifest at batch_path plus corpus/strategy/*.md, calls
    the identify_opportunities skill via the OpenAI Agents SDK, and writes
    corpus/opportunities/<date>-<slug>.md (same basename as batch_path).

    Returns the Path written (e.g.
    Path("corpus/opportunities/2026-07-19-agent-observability.md")). Signature
    is Module 1's exact real signature (Task 5 of Module 1's plan) — this
    function only replaces the body Module 1 left as a zero-angle stub.
    """
    configure_tracing()

    invalid = [f for f in formats if f not in FORMATS]
    if invalid:
        raise ValueError(
            f"Unknown format(s) passed to propose_opportunities: {invalid}. "
            f"Valid options: {sorted(FORMATS)}"
        )

    clamped = min(num_opportunities, MAX_OPPORTUNITIES)
    if num_opportunities > MAX_OPPORTUNITIES:
        print(
            f"Note: clamped --num-opportunities from {num_opportunities} to "
            f"{MAX_OPPORTUNITIES} (hard cap)."
        )

    batch_text, source_paths = _parse_batch_manifest(batch_path)
    source_texts = [
        f"### {source_path}\n\n{Path(source_path).read_text()}"
        for source_path in source_paths
    ]
    strategy_text = _read_strategy_docs()
    skill_instructions = SKILL_PATH.read_text()

    user_message = (
        f"## Batch manifest ({Path(batch_path).as_posix()})\n\n{batch_text}\n\n"
        f"## Sources\n\n{chr(10).join(source_texts)}\n\n"
        f"## Strategy reference\n\n{strategy_text}\n\n"
        f"## Constraints for this run\n\n"
        f"Allowed formats: {', '.join(formats)}\n"
        f"Number of opportunities to propose: up to {clamped}\n"
    )

    from agents import Agent, Runner

    agent = Agent(
        name="identify-opportunities",
        instructions=skill_instructions,
        output_type=OpportunityBatch,
    )
    result = asyncio.run(Runner.run(agent, input=user_message))
    proposed: OpportunityBatch = result.final_output

    opportunities_dir.mkdir(parents=True, exist_ok=True)
    output_path = opportunities_dir / Path(batch_path).name

    blocks = []
    for opp in proposed.opportunities[:clamped]:
        blocks.append(
            f"## Opportunity: {opp.title}\n"
            f"- why it matters: {opp.why_it_matters}\n"
            f"- sources: {', '.join(opp.sources)}\n"
            f"- suggested format: {opp.suggested_format}\n"
            f"- selected: false        <!-- human sets this to true to approve building it -->\n"
            f"- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->\n"
            f"- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->\n"
        )

    output_path.write_text("\n".join(blocks))
    flush()
    return output_path
```

- [ ] **Step 4: Run test, confirm it passes**
```bash
pytest tests/test_opportunities.py -v
```
Expected output: `3 passed`

- [ ] **Step 5: Commit**
```bash
git add src/content_automation/opportunities.py tests/test_opportunities.py
git commit -m "Implement propose_opportunities with a real OpenAI Agents SDK call"
```

---

### Task 8: Confirm generate_content.py's run_ingest wiring against the real propose_opportunities

Module 1 already fully implements `run_ingest`: it validates `--formats` against `FORMATS` (imported at module level), clamps `--num-opportunities`, calls `ingest_sources(args.source, formats, num_opportunities)` (Module 1's real orchestration entry point — never `fetch_source`, which does not exist), and calls `propose_opportunities(batch_path, formats, num_opportunities)` — already exactly Task 7's real signature (the new `opportunities_dir` parameter has a default, so this existing call site keeps working unchanged). Dispatch is already func-based (`ingest_parser.set_defaults(func=run_ingest)`, `main()` calling `args.func(args)`), and `FORMATS` is already imported at module level (`from content_automation.formats import FORMATS`) — none of that is touched here. **This task changes no production code in `generate_content.py`.** Its real job is the test suite: Module 1's existing CLI test that runs `run_ingest` end to end (`test_ingest_writes_source_batch_and_opportunities_files`) exercised Module 1's zero-angle `propose_opportunities` stub safely, but now that Task 7 has replaced that function's body with a real OpenAI Agents SDK call, that same test would make a real network fetch and a real, unmocked LLM call inside a unit test. This task fixes that by mocking `propose_opportunities` (and `ingest_sources`, so the test stays offline and fast) at the exact names `generate_content.py` bound them to.

**Files:**
- Modify: `tests/test_generate_content.py` (mock `propose_opportunities`/`ingest_sources` so `run_ingest`'s CLI-level tests no longer make a real network or LLM call now that Task 7 has landed)
- Confirm unchanged: `generate_content.py` — its `run_ingest` body, `build_parser`'s func-based dispatch, and its module-level `FORMATS` import already match the canonical interface exactly.

**Interfaces:**
- Consumes:
  - `propose_opportunities(batch_path: Path, formats: list[str], num_opportunities: int, opportunities_dir: Path = OPPORTUNITIES_DIR) -> Path` (Task 7).
  - `ingest.fetch_source.ingest_sources(sources: list[str], formats: list[str], num_opportunities: int, sources_dir: Path = ..., batches_dir: Path = ...) -> Path` (Module 1's real orchestration entry point).
  - `FORMATS` dict from `content_automation.formats` (Module 1, imported at module level in `generate_content.py`).
  - `run_ingest`, `run_generate`, `run_publish`, `build_parser`, `main` (Module 1's real `generate_content.py` — func-based dispatch via `.set_defaults(func=...)`, unchanged).
- Produces: an updated `tests/test_generate_content.py` that verifies `run_ingest`'s existing wiring (calls `ingest_sources` then `propose_opportunities` with the clamped `num_opportunities` and validated `formats`, prints the opportunities path) without ever calling the real OpenAI API.

Because `generate_content.py` imports these two functions by name at module level (`from ingest.fetch_source import ingest_sources` and `from content_automation.opportunities import propose_opportunities`), the test must patch the names bound inside `generate_content`'s own namespace (`generate_content.ingest_sources`, `generate_content.propose_opportunities`) — patching `ingest.fetch_source.ingest_sources` or `content_automation.opportunities.propose_opportunities` directly would leave `run_ingest`'s already-imported references untouched and the mock would silently never be hit.

- [ ] **Step 1: Write the failing test**
```python
# tests/test_generate_content.py
from pathlib import Path

import pytest

import generate_content


def test_ingest_rejects_unknown_format(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit) as exc_info:
        generate_content.main(
            ["ingest", "--source", "hello world", "--formats", "not_a_real_format"]
        )
    assert "Unknown format(s): not_a_real_format" in str(exc_info.value)


def test_ingest_wiring_uses_mocked_ingest_sources_and_propose_opportunities(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.chdir(tmp_path)

    def fake_ingest_sources(sources, formats, num_opportunities):
        path = Path("ingest/batches/2026-07-19-note.md")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            "batch_slug: 2026-07-19-note\n"
            "created_at: 2026-07-19T19:44:23Z\n"
            f"formats: {','.join(formats)}\n"
            f"num_opportunities: {num_opportunities}\n"
            "---\n\n"
            "## Sources\n- ingest/sources/note.md\n"
        )
        return path

    calls = {}

    def fake_propose_opportunities(batch_path, formats, num_opportunities):
        calls["batch_path"] = batch_path
        calls["formats"] = formats
        calls["num_opportunities"] = num_opportunities
        out = Path("corpus/opportunities/2026-07-19-note.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("## Opportunity: Test\n")
        return out

    # Patch the names bound inside generate_content's own namespace, not the
    # source modules — see the "Interfaces" note above.
    monkeypatch.setattr(generate_content, "ingest_sources", fake_ingest_sources)
    monkeypatch.setattr(generate_content, "propose_opportunities", fake_propose_opportunities)

    exit_code = generate_content.main(
        ["ingest", "--source", "some pasted note", "--num-opportunities", "9"]
    )

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "corpus/opportunities/2026-07-19-note.md" in captured.out
    assert "clamping to 5" in captured.out  # run_ingest clamps 9 down to the hard cap
    assert calls["batch_path"] == Path("ingest/batches/2026-07-19-note.md")
    assert calls["num_opportunities"] == 5
    assert calls["formats"] == ["technical_explainer", "sales_asset", "video_script"]
```

- [ ] **Step 2: Run test, confirm it fails**
```bash
pytest tests/test_generate_content.py -v
```
Expected failure: before this task's mocks are wired up correctly, `test_ingest_wiring_uses_mocked_ingest_sources_and_propose_opportunities` attempts a real call into Task 7's `propose_opportunities` (a real OpenAI Agents SDK call) because Module 1's existing test in this file exercised `run_ingest` unmocked — expect either an OpenAI auth/network error or a hang, not a clean assertion failure. This is the concrete regression Task 8 exists to fix: Task 7 turned a previously-safe zero-angle stub into a real network+LLM call, and any test exercising `run_ingest` end to end must now mock it.

- [ ] **Step 3: Confirm `generate_content.py` needs no change**
Read `generate_content.py`'s `run_ingest`, `build_parser`, and its module-level imports and confirm, by inspection, that:
- `from content_automation.formats import FORMATS` is already at module level (never moved into a handler).
- `run_ingest` already calls `ingest_sources(args.source, formats, num_opportunities)` then `propose_opportunities(batch_path, formats, num_opportunities)` — both already match Task 7's canonical signature exactly (the new `opportunities_dir` parameter has a default, so this 3-positional-argument call site is still correct).
- Dispatch is already func-based (`ingest_parser.set_defaults(func=run_ingest)`, `generate_parser.set_defaults(func=run_generate)`, `publish_parser.set_defaults(func=run_publish)`, `main()` calling `args.func(args)`) — no if/elif branching exists or is added.
No edits are made to `generate_content.py` in this task.

- [ ] **Step 4: Run test, confirm it passes**
```bash
pytest tests/test_generate_content.py -v
```
Expected output: `2 passed`

- [ ] **Step 5: Commit**
```bash
git add tests/test_generate_content.py
git commit -m "Mock propose_opportunities/ingest_sources in CLI tests now that Task 7 made propose_opportunities a real OpenAI Agents SDK call"
```

---

### Task 9: Exit criteria verification

**Files:**
- Create: `scripts/verify_module2.sh`

**Interfaces:**
- Consumes: every artifact produced by Tasks 1–8 (`corpus/strategy/personas.md`, `corpus/strategy/messaging.md`, `skills/identify_opportunities.md`, `propose_opportunities`, the wired `ingest` subcommand), plus `OPENAI_API_KEY`, `ARIZE_SPACE_ID`, `ARIZE_API_KEY`, `ARIZE_PROJECT_NAME` from `.env`.
- Produces: a real `corpus/opportunities/<date>-<slug>.md` file (committed as demo evidence) and a real trace in the `content-marketing-automation` Arize AX project.

- [ ] **Step 1: Write the verification script**
```bash
#!/usr/bin/env bash
# scripts/verify_module2.sh
# One-off script: runs Module 2's real ingest pipeline against the locked-in
# demo source set from docs/PLAN.md, then confirms a trace landed in Arize AX.
# Run with: SSL_CERT_FILE=/etc/ssl/cert.pem bash scripts/verify_module2.sh
set -euo pipefail

python generate_content.py ingest \
  --source https://www.anthropic.com/engineering/multi-agent-research-system \
  --source https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/ \
  --source https://arize.com/blog/common-ai-agent-failures/ \
  --source https://blog.langchain.com/on-agent-frameworks-and-agent-observability/ \
  --source https://arize-ai.github.io/openinference/spec/ \
  --source https://opentelemetry.io/docs/specs/semconv/ \
  --formats technical_explainer,sales_asset,video_script \
  --num-opportunities 3

echo "--- Confirming trace in Arize AX ---"
ax spans export content-marketing-automation --limit 5 --days 1 --stdout
ax projects list --name content-marketing-automation
```

- [ ] **Step 2: Run it for real against the locked-in demo source set**
```bash
chmod +x scripts/verify_module2.sh
SSL_CERT_FILE=/etc/ssl/cert.pem bash scripts/verify_module2.sh
```
Expected output: the `ingest` command prints two lines — `Batch manifest: ingest/batches/2026-07-19-<slug>.md` and `Opportunities file: corpus/opportunities/2026-07-19-<slug>.md` (the exact slug depends on Module 1's slugify logic, but the opportunities file must live under `corpus/opportunities/` and match the batch manifest's basename). Reading that file (`cat corpus/opportunities/2026-07-19-<slug>.md`) must show 3 `## Opportunity: ...` blocks, each with `- why it matters:`, `- sources:` (naming actual `ingest/sources/*.md` files from this run), `- suggested format:` (one of `technical_explainer`, `sales_asset`, `video_script`), `- selected: false`, `- format (human-confirmed):`, and `- generated: false` — the exact wording of each opportunity will vary run to run since it's real model output, but every field name and the checklist structure must match verbatim.

- [ ] **Step 3: Confirm the Arize AX trace for this exact run**
```bash
SSL_CERT_FILE=/etc/ssl/cert.pem ax spans export content-marketing-automation --limit 5 --days 1 --stdout
SSL_CERT_FILE=/etc/ssl/cert.pem ax projects list --name content-marketing-automation
```
Expected output: `ax spans export` prints a non-empty JSON array whose most recent span(s) have a start time from this run and reflect the `identify-opportunities` agent run (an LLM-call span with the batch/strategy/skill content as input and the structured `OpportunityBatch` JSON as output); `ax projects list --name content-marketing-automation` shows the `content-marketing-automation` project row present, confirming the project this run traced into.

- [ ] **Step 4: Read the generated opportunities by eye and judge them** — this is docs/PLAN.md's Module 2 verification requirement ("read the output by eye — does each angle actually trace back to something in the source, and is the suggested format sensible?"), and it is a human judgment call the schema check in Step 2 cannot substitute for. For each of the 3 `## Opportunity:` blocks in the real file from Step 2, check two things:
  - **Traces back to the source** — the `why it matters` text must name a specific claim, mechanism, or failure mode that is actually present in the `sources` files listed, not a generic statement that could apply to any observability tool. Concrete example of what a passing entry looks like for this module's real demo-source output:
    ```markdown
    ## Opportunity: Why silent agent failures demand real tracing, not just logs
    - why it matters: Anthropic's own production multi-agent system hit the exact failure mode — subagents duplicating work — that Arize's failure-mode catalog independently names, making this a provable, not hypothetical, argument for the Hands-On Engineer.
    - sources: ingest/sources/multi-agent-research-system.md, ingest/sources/common-ai-agent-failures.md
    - suggested format: technical_explainer
    ```
    This passes: "subagents duplicating work" is a specific mechanism actually described in `multi-agent-research-system.md`, and it is cross-checked against a second named source rather than asserted alone. A *failing* entry would read like `- why it matters: Observability helps teams catch problems in AI systems before they reach users.` with the same two sources listed — true in general, but it does not depend on anything specific in either source, so it fails the provability/specificity rubric from `skills/identify_opportunities.md` (Task 6) even though the file's syntactic schema is fine. If any of the 3 real opportunities read like the failing example, that is a signal to revisit the skill's rubric wording, not something to pass silently.
  - **Suggested format is sensible** — per `corpus/strategy/personas.md` (Task 2), an angle that leads with a specific mechanism and needs a real trace/span example to land (like the passing example above) should suggest `technical_explainer`, not `sales_asset`; an angle that leads with cost/risk and one proof point should suggest `sales_asset`. Flag (do not silently accept) any opportunity where the suggested format doesn't match this pattern.

- [ ] **Step 5: Hand-edit the file to select one opportunity — the dry run before Module 3** — per docs/PLAN.md's pipeline diagram (the `H1` human checkpoint: "Mark opportunities `selected: true`; Confirm or override the format"), open the real opportunities file from Step 2 in a text editor and hand-edit exactly one entry: set `selected: true` and either leave `format (human-confirmed)` blank to accept the suggestion, or write a different format to override it. Using the passing example from Step 4, the literal before/after diff is:

  Before (as the model wrote it):
  ```markdown
  ## Opportunity: Why silent agent failures demand real tracing, not just logs
  - why it matters: Anthropic's own production multi-agent system hit the exact failure mode — subagents duplicating work — that Arize's failure-mode catalog independently names, making this a provable, not hypothetical, argument for the Hands-On Engineer.
  - sources: ingest/sources/multi-agent-research-system.md, ingest/sources/common-ai-agent-failures.md
  - suggested format: technical_explainer
  - selected: false        <!-- human sets this to true to approve building it -->
  - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
  - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
  ```

  After (human hand-edit — only `selected` and `format (human-confirmed)` change):
  ```markdown
  ## Opportunity: Why silent agent failures demand real tracing, not just logs
  - why it matters: Anthropic's own production multi-agent system hit the exact failure mode — subagents duplicating work — that Arize's failure-mode catalog independently names, making this a provable, not hypothetical, argument for the Hands-On Engineer.
  - sources: ingest/sources/multi-agent-research-system.md, ingest/sources/common-ai-agent-failures.md
  - suggested format: technical_explainer
  - selected: true        <!-- human sets this to true to approve building it -->
  - format (human-confirmed): technical_explainer
  - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
  ```

  Confirm the file still reads correctly after this hand-edit (no broken YAML-ish syntax, the other opportunities left at `selected: false` untouched) — this exact file, with exactly one opportunity marked `selected: true` and confirmed, is what Module 3 will scan for.

- [ ] **Step 6: Commit**
```bash
git add scripts/verify_module2.sh corpus/opportunities/
git commit -m "Add Module 2 exit-criteria verification script and real demo-run output, hand-selected for Module 3"
```