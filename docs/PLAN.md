# Content Marketing Automation — Build Plan

**Goal:** Build a small system that reads source material, finds good content ideas
in it, and writes three kinds of marketing content from those ideas, with a human
checking the output before anything is treated as final.

**Architecture:** Five separate pieces — a thin runtime, a set of ingestion scripts,
a folder of human-owned reference material, a set of markdown playbooks that hold
the actual writing instructions, and a pipeline script that runs them in order. Each
piece can be built and tested on its own. See `CLAUDE.md` for the reasoning behind
this separation.

**Tech stack:** Python, the OpenAI Agents SDK, MCP for tool calls, and Arize AX for
tracing and evaluation. See `pyproject.toml` for exact package versions.

## What the assignment requires

This plan follows the take-home assignment prompt directly (kept local-only, not
committed to this repo). The four numbered requirements in that document map to
Modules 1 through 4 below. The deliverables are this git repository (code,
prompts, setup instructions, architecture notes, and a README covering how the
system works, what tradeoffs were made, and what would be improved next) plus a
45-minute walkthrough.

## Decisions made up front

**What we ingest.** Three source types, chosen to cover the assignment's examples
without adding audio/video transcription infrastructure to a short prototype:

1. **A URL** — a blog post, a product doc page, or a GitHub README.
2. **Pasted text** — a transcript, an interview, or founder notes copied in
   directly. This is our stand-in for podcasts and video, since transcribing audio
   is out of scope for a prototype like this.
3. **A local PDF** — a whitepaper, a deck, or a one-pager.

**A single ingest run takes multiple sources, not one.** A real content angle is
almost never built from a single link — it comes from a blog post plus a related
post plus a founder's own notes. So `ingest` accepts the `--source` flag more than
once in the same run, and every source given in that run is treated as one shared
batch of context for everything downstream. See Module 1 for exactly how this
works and how each generated piece stays able to point back to the specific
source it drew from.

**The source type is detected automatically, not asked for.** Typing `url`,
`text`, or `pdf` for every single source adds friction without adding
information — the answer is almost always obvious from the string itself. See
Module 1 for the exact detection rule.

## Demo source set (locked in)

The topic for the demo run is **observability and tracing for AI agents** — why
agentic systems fail in ways ordinary software doesn't, and why that requires
purpose-built tracing rather than plain logging. This was chosen because it's
directly relevant to Arize's own product, and because it gives every one of the
three output formats a natural angle to work from. All six sources below were
found and checked as currently live via a dedicated research pass before being
locked in here.

**Links (4):**

1. `https://www.anthropic.com/engineering/multi-agent-research-system` —
   Anthropic's own engineering account of building a multi-agent system:
   concrete failure modes (agents spawning too many subagents, picking the
   wrong tool, duplicating work) and how they used an LLM-as-judge to evaluate
   output quality. The strongest narrative material of the set — useful for the
   "why this is hard" hook in all three formats.
2. `https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/` —
   Arize's own explanation of how OpenInference is built on top of
   OpenTelemetry, not a replacement for it. Grounds the technical explainer in
   Arize's actual product positioning.
3. `https://arize.com/blog/common-ai-agent-failures/` — Arize's own catalog of
   common agent failure modes. Pairs naturally with the Anthropic piece for a
   pain-point angle in the sales asset.
4. `https://blog.langchain.com/on-agent-frameworks-and-agent-observability/` —
   LangChain's independent perspective on agent observability. Included
   specifically so the batch isn't all-Arize — an outside vendor making the same
   point strengthens the sales asset's credibility.

**Docs (2):**

1. `https://arize-ai.github.io/openinference/spec/` — the OpenInference spec
   itself, defining ten span kinds including a dedicated `AGENT` kind. The
   clearest technical answer to "why do agent traces need their own structure,"
   and the main grounding for the technical explainer.
2. `https://opentelemetry.io/docs/specs/semconv/` — OpenTelemetry's semantic
   conventions overview, for vendor-neutral standards grounding underneath the
   Arize-specific material above.

**A citation caveat to carry into ingestion.** The research pass that found
these sources also checked, and explicitly ruled out, some specific
`gen_ai.*` OpenTelemetry attribute names (e.g. `gen_ai.agent.id`,
`gen_ai.tool.call.id`) — that part of OpenTelemetry's documentation is
mid-migration to a separate repository and the exact attribute names didn't
hold up under verification. The semantic-conventions overview page above is
still fine to cite in general terms; specific attribute names should not be
pulled from it into generated content.

**What we generate.** Three formats, all aimed at a technical GTM audience:

1. **Technical explainers** — a written piece that explains a concept or product
   angle in enough depth for an engineer or technical buyer to follow, built as
   problem → mechanism → worked example.
2. **Sales enablement assets** — a full one-pager a member of the sales team can
   actually work from, not a five-line stub. It carries the problem, the angle
   (a single comparative talking point), one or more independently verifiable
   proof points, a short talk track the rep can say out loud, two or three
   discovery questions, the likeliest objections paired with approved responses,
   and one specific next-step ask. It is designed as a leave-behind read
   start-to-finish, not a glance-and-go call card.
3. **Video scripts** — a scene-by-scene storyboard for a 60-second demo video
   suitable for a product landing page. Every scene carries an exact timestamp,
   the visual/on-screen action a producer would actually shoot or screen-record,
   the on-screen text, and the voiceover — so the script is production-ready
   rather than a rough outline.

**Why these three.** They are different enough in structure and audience that each
one needs its own skill file, which demonstrates the "fat skills" idea properly —
a shared voice guide but genuinely different generation logic per format.

**Every generated piece is scored, not just written.** Two independent judgement
rubrics run over the pipeline — voice-and-style adherence, and
persuasiveness/shareworthiness — so the system measures whether a piece is not
only *correct* but *worth a technical reader forwarding and a seller leading
with*. The same persuasiveness rubric also scores each content idea at the
opportunity stage. See the "Evaluation" notes under Modules 2 and 3 for exactly
where each one runs and what it writes.

## Architecture diagram

This shows the five layers from `CLAUDE.md` and how they connect. Each layer is
color-coded and only ever talks to the layers directly next to it — there is no
layer that reaches across the whole system, which is what keeps each one
independently replaceable.

```mermaid
flowchart TB
    classDef harness fill:#e8eef7,stroke:#4a6fa5,stroke-width:1px,color:#1a1a1a
    classDef ingest fill:#eaf5ea,stroke:#4a8f4a,stroke-width:1px,color:#1a1a1a
    classDef corpus fill:#fdf3e0,stroke:#c9922c,stroke-width:1px,color:#1a1a1a
    classDef skills fill:#f3e8fa,stroke:#8a4fae,stroke-width:1px,color:#1a1a1a

    subgraph HARNESS["LAYER 1 — Harness (thin runtime)"]
        RUNTIME["generate_content.py\nsubcommands: ingest / generate / publish"]
    end

    subgraph INGEST["LAYER 2 — Ingest (thin, deterministic code)"]
        FETCH["fetch_source.py\nauto-detects url / pdf / text\naccepts multiple sources per run"]
    end

    subgraph SKILLS["LAYER 3 — Skills (fat, markdown playbooks)"]
        OPP["identify_opportunities.md"]
        GENSET["generate_technical_explainer.md\ngenerate_sales_asset.md\ngenerate_video_script.md"]
        EVAL["voice_and_style.md\nevaluate_persuasiveness.md\n(score ideas + drafts)"]
        REVIEW["review_rubric.md"]
    end

    subgraph CORPUS["LAYER 4 — Corpus (human-owned, read-only to agents)"]
        STRATEGY["strategy/"]
        PUBLISHED["published/"]
        INDEX["index.md"]
    end

    RUNTIME --> FETCH
    FETCH --> OPP
    OPP --> GENSET
    GENSET --> EVAL
    EVAL --> REVIEW
    EVAL -. "same rubric scores the idea" .-> OPP
    CORPUS -. "read-only reference" .-> SKILLS

    class HARNESS harness
    class INGEST ingest
    class SKILLS skills
    class CORPUS corpus
```

The one dotted arrow is deliberate: it is the *only* place the corpus connects to
anything, and it only ever points outward from the corpus into the skills layer,
never the other way. Nothing in this system writes to the corpus directly — see
the pipeline flow below for how new content actually gets in there.

## Pipeline flow

This is the same system shown as a sequence of steps over time, split into two
lanes: what the system does on its own, and where a human has to act before
anything proceeds. The lane a step sits in is the answer to "who is responsible
for this."

```mermaid
flowchart TB
    classDef sys fill:#eaf5ea,stroke:#4a8f4a,stroke-width:1px,color:#1a1a1a
    classDef human fill:#fde8e8,stroke:#c94a4a,stroke-width:1px,color:#1a1a1a

    subgraph S1["SYSTEM — ingest"]
        A["Take one or more sources\n(URLs, PDFs, pasted text)"] --> B["Detect type, normalize to markdown,\ngroup into one batch"]
        B --> C["Propose 3-5 content opportunities,\neach with a suggested format\nand an advisory idea score"]
    end

    subgraph H1["HUMAN — decide what to build"]
        D["Mark opportunities selected: true\nConfirm or override the format"]
    end

    subgraph S2["SYSTEM — generate + evaluate"]
        E["Write one draft per selected opportunity,\nusing the confirmed format"] --> E2["Score each draft on voice + persuasiveness,\nwrite the scores into its header"]
    end

    subgraph H2["HUMAN — decide what to publish"]
        F["Read each draft\nMark approved: true if it's ready"]
    end

    subgraph S3["SYSTEM — publish"]
        G["Move approved drafts,\nupdate corpus/published/ and index.md"]
    end

    S1 --> H1 --> S2 --> H2 --> S3
    G -. "becomes reference material for the next ingest" .-> A

    class S1,S2,S3 sys
    class H1,H2 human
```

Two things to notice. First, there are exactly two human checkpoints, and they
make different decisions: H1 decides **what gets built at all** (the system never
generates something nobody picked, and a human can overrule the system's format
guess), and H2 decides **whether a finished draft is good enough to publish**.
Second, the dotted arrow at the bottom closes the loop — an approved piece
becomes part of the corpus that grounds the *next* ingest run, which is how the
system keeps a consistent voice and avoids repeating itself over time instead of
starting from nothing on every run. See `CLAUDE.md` for why this matters (the
persistent-corpus model).

## Modules

Each module is a self-contained unit of work with its own deliverable and its own
test. Build and demo them in order, but each one should work and be explainable on
its own — that is the point of the module split.

### Module 0 — Harness foundation and tracing (done)

**What it is.** The project skeleton, dependency list, and Arize AX tracing setup.

**Status.** Complete. `src/content_automation/tracing.py` wires up
`configure_tracing()` (for the OpenAI Agents SDK) and `configure_mcp_tracing()`
(for MCP server/client processes). Verified working — see `scripts/verify_tracing.py`
and the `content-marketing-automation` project in Arize AX.

### Module 1 — Ingest

**What it is.** One deterministic entry point, `ingest/fetch_source.py`, that
takes one or more sources given in the same run, works out what each one is, and
turns all of them into clean markdown files that share a single batch record. No
LLM calls anywhere in this module — this layer's job is normalization, not
judgment.

**How the source type is detected.** No `--source-type` flag exists. Each source
string is checked against these rules, in order, and the first match wins:

1. Starts with `http://` or `https://` → **url**. Fetch the page and convert the
   main content to markdown.
2. Is a path to a file that exists on disk and ends in `.pdf` → **pdf**. Extract
   the text and convert it to markdown.
3. Is a path to a file that exists on disk (anything else, e.g. `.txt`, `.md`) →
   **text**. Read the file as pasted text.
4. Anything else → **text**, treating the string itself as inline pasted content
   (so a short note can be passed directly on the command line without a file).

**Multiple sources become one batch.** Every `--source` given in the same
`ingest` call is written to its own file under `ingest/sources/<slug>.md` (each
with a header recording its type, its original location, and the date), and all
of them are also listed together in one batch manifest,
`ingest/batches/<date>-<batch-slug>.md`. Module 2 reads the whole batch, not one
source at a time — that manifest is what lets one content angle be grounded in a
blog post, a related post, and a set of notes all at once.

**Rejected idea: automatically following sub-links.** We considered having the
system crawl a page's outbound links on its own. We are not doing this. A crawl
has no natural stopping point (how many links deep, which ones are actually
relevant, what happens at a paywall or login page), which breaks the rule that
ingestion should be deterministic and cost-bounded. Passing the specific
sub-links you care about as additional `--source` values gets the same result
with a predictable, bounded cost — see the CLI example below.

**Files.**
- `ingest/fetch_source.py` — the type-detection and normalization logic described
  above, called once per source in a run.
- `ingest/sources/<slug>.md` — one normalized file per source (output).
- `ingest/batches/<date>-<batch-slug>.md` — the manifest grouping one run's
  sources together (output).

**How to verify it.** Run one `ingest` call with three sources of three different
types at once (a real blog URL, a short pasted note, and the assignment PDF) and
check: each produces a correctly-typed file under `ingest/sources/`, and the batch
manifest lists all three.

### Module 2 — Identify content opportunities

**What it is.** A skill, `skills/identify_opportunities.md`, that reads the whole
batch manifest from Module 1 (every source ingested in that run, plus the
strategy docs in `corpus/strategy/`), and proposes a short list of content
angles — each one naming a theme, why it matters to the audience, which specific
source file(s) it draws from, and which output format fits it best.

**Why this is a skill, not code.** Spotting a good angle in a document requires
judgment about what is interesting and relevant. That is exactly the kind of work
that belongs in a markdown playbook read by the model, not in a scripted rule.

**Which formats it's allowed to suggest.** Format names are not free text
anywhere in this system. `generate_content.py` defines one lookup table that both
the CLI and this skill read from:

```python
FORMATS = {
    "technical_explainer": "skills/generate_technical_explainer.md",
    "sales_asset": "skills/generate_sales_asset.md",
    "video_script": "skills/generate_video_script.md",
}
```

`ingest` takes an optional `--formats` flag (comma-separated, checked against
this table immediately — an unknown name fails the command right away with the
list of valid options, before any LLM call runs). If given, the skill only
proposes angles in that subset. If omitted, all three are eligible, which is the
default. Because every format in the table has exactly one matching skill file,
it is not possible to end up with a suggested or confirmed format that has
nothing to generate it.

**How many opportunities it proposes.** `ingest` also takes an optional
`--num-opportunities` flag. Whatever number is requested, the skill never
proposes more than a hard cap of 5 — if more are requested, the run prints a
one-line note that it clamped the number and proceeds, rather than failing or
silently ignoring the request. The default when the flag is omitted is 3. The cap
exists because every opportunity is something a human personally reads and
flags — an unbounded list defeats the point of a fast, reviewable pipeline.

**Output.** A markdown file per batch, `corpus/opportunities/<date>-<slug>.md`.
Each angle is written as a checklist item the human fills in — the system
proposes a format, it does not decide one:

```markdown
## Opportunity: Why observability changes how teams ship AI features
- why it matters: ties directly to the source's point about silent failures
- sources: ingest/sources/some-post.md, ingest/sources/related-post.md
- suggested format: technical_explainer
- idea score: 4/5 — strong outside-credibility hook, one clear takeaway
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
```

The `sources` field is what lets every later step — generation, review, and
publishing — point back to exactly which ingested material grounded a given
piece, even when several sources were ingested together in one batch.

**Evaluation at this stage — an advisory idea score.** As it proposes each
angle, the skill also applies a second rubric, `skills/evaluate_persuasiveness.md`,
and records a 1-5 `idea score` plus a one-line rationale. The score answers a
different question than the specificity/timeliness/provability gates already in
the skill: those gates decide whether an angle is *grounded enough to propose at
all*; the idea score estimates whether it is *persuasive and worth sharing* — the
kind of angle a technical reader would forward or a seller would lead with. The
score is **advisory only**: it never drops an angle, never re-orders the file, and
never auto-selects anything. It exists so the human scanning the opportunities
file has a quick signal for which angles are strongest before deciding what to
set `selected: true`. The same rubric, applied to a finished draft rather than an
idea, produces the generation-stage scores in Module 3 — one rubric, two stages.

**This is the point where a human, not the system, chooses what gets built.**
Nothing in Module 3 runs against an opportunity until a person has set
`selected: true` in this file, and the format actually used is whatever the human
writes under "format (human-confirmed)" — the system's "suggested format" is only
ever a starting recommendation.

**How to verify it.** Run it against one ingested source and read the output by
eye — does each angle actually trace back to something in the source, and is the
suggested format sensible? Then hand-edit the file to select one angle and confirm
it reads correctly before Module 3 is built.

### Module 3 — Generate content (three formats)

**What it is.** Three skills, one per format, each reading a human-selected
opportunity plus `skills/voice_and_style.md` and relevant entries from
`corpus/published/`, and writing a draft to `scratch/`. This module does not take
a specific opportunity as input from the person running it — it scans every file
in `corpus/opportunities/` on its own, finds every entry marked `selected: true`
and not yet `generated: true`, and processes each one automatically. It always
uses the human-confirmed format, not the system's original suggestion, when the
two differ. After writing a draft for an opportunity, it flips that opportunity's
`generated` field to `true`, so re-running the same command later only picks up
newly selected opportunities instead of writing duplicate drafts.

**Files.**
- `skills/voice_and_style.md` — shared tone and formatting rules, referenced by all
  three generation skills so the outputs feel like they came from the same source.
  It is also read as a rubric by the voice-and-style judge at evaluation time.
- `skills/generate_technical_explainer.md`
- `skills/generate_sales_asset.md`
- `skills/generate_video_script.md`
- `skills/evaluate_persuasiveness.md` — the persuasiveness/shareworthiness rubric.
  It has two modes: scoring a content *idea* (used in Module 2) and scoring a
  finished *draft* (used here, by the persuasiveness judge).

**Why three separate skill files instead of one with a format switch.** Each
format has a genuinely different structure (a long-form explainer versus a
scene list versus a short sales brief), and keeping them separate makes each one
easy to edit without touching the others — this is the "iterate per module" property
the assignment and this plan both care about.

**Output.** One markdown file per generated piece,
`scratch/<format>/<date>-<slug>.md`, with a header noting which opportunity and
which source it came from, the human-facing `approved` flag used in Module 2, and
the two evaluation scores written by the judges (see below):

```markdown
---
source: ingest/sources/some-post.md
opportunity: corpus/opportunities/2026-07-19-some-post.md#why-observability-changes-how-teams-ship-ai-features
format: technical_explainer
approved: false  # human sets this to true to publish it
evaluation:
  # scores are 1-5, written by the system's judges; informational for the human reviewer
  voice_and_style:
    score: 4
    summary: "Consistent second-person voice; one hype word slipped into the close."
  persuasiveness:
    score: 3
    summary: "Solid proof point, but the takeaway is buried under setup."
---
```

The whole header is valid YAML, so Module 4's `publish` step (and any future
code evaluator) can parse the scores directly rather than scraping them out of
prose.

**Evaluation at this stage — two independent judges, run in parallel.** After a
draft's body is written, two separate judge agents score it before it is saved:

- The **voice-and-style judge** reads `skills/voice_and_style.md` as its rubric and
  scores how well the draft holds the fixed voice (1-5) with a one-line summary.
- The **persuasiveness judge** reads `skills/evaluate_persuasiveness.md` (draft
  mode) and scores how persuasive and share-worthy the piece is (1-5) with a
  one-line summary.

They are deliberately *independent of the generator* — a separate agent grading
finished work, not the writer grading its own homework — and they run
concurrently, so the extra latency is one judge call, not two. Their scores and
summaries are written into the `evaluation:` block above. This is **annotate-only**:
a low score never blocks or regenerates a draft. It is a signal the human reads at
review time (Module 4) alongside the draft itself, exactly the way the idea score
informs selection in Module 2. This replaces the earlier throwaway approach of
regenerating the same opportunity in all three formats just to eyeball voice
consistency — the scores now travel with each real draft instead.

**How to verify it.** Generate one piece per format from selected opportunities
and read each one against its own header: does the voice-and-style summary match
what you see, does the persuasiveness summary point at a real strength or weakness,
and does each draft actually follow its format's structure?

### Module 4 — Human review and publish

**What it is.** A person reads a draft in `scratch/` and, if it's good enough,
sets `approved: true` in that draft's header — the same pattern as `selected` in
Module 2, so there is one consistent way to signal a human decision throughout the
whole pipeline. A `publish` command then does the moving, automatically:

```bash
python generate_content.py publish
```

This scans every file under `scratch/`, finds every one marked `approved: true`,
moves each one to `approved/`, appends a copy to `corpus/published/`, and adds a
line to `corpus/index.md`. Drafts left at `approved: false` are simply left where
they are — there is no reject action to run, leaving a draft alone is the rejection.

**Files.**
- `skills/review_rubric.md` — the checklist a human (or, optionally, an
  LLM-as-judge evaluator — see the Arize section below) uses to decide whether a
  draft is worth setting `approved: true`: does it match the source, does it match
  the voice guide, does it hit the format's required structure.
- `scripts/publish.py` — the scan-and-move logic behind the `publish` subcommand.

**How to verify it.** Set `approved: true` on one draft from Module 3, run
`publish`, and confirm the file now appears in both `approved/` and
`corpus/published/`, that `corpus/index.md` lists it, and that a second draft left
at `approved: false` was not moved.

## Desired end state

The command line has three subcommands, matching the three system actions in the
diagrams above. None of them take a filename typed in by hand — each one derives
its own inputs by scanning the project's folders for files carrying the right
flag. The human's only job is editing those flags in a text editor between steps;
the human never has to look up or copy a path.

**Step 1 — ingest one or more sources and propose opportunities:**

```bash
python generate_content.py ingest \
  --source https://arize.com/blog/some-post \
  --source https://arize.com/blog/related-post \
  --source docs/notes.txt \
  --formats technical_explainer,video_script \
  --num-opportunities 3
```

| Argument | Meaning | Default |
|---|---|---|
| `--source` | A URL, a file path, or inline text. Repeatable — pass it once per source | at least one required |
| `--formats` | Comma-separated subset of `technical_explainer`, `sales_asset`, `video_script` to consider | all three |
| `--num-opportunities` | How many angles to propose, capped at 5 | 3 |

Source type is never asked for — it's detected per source using the rule in
Module 1. This writes one file per source under `ingest/sources/`, one batch
manifest under `ingest/batches/`, and one opportunities file under
`corpus/opportunities/`, and prints the path to the opportunities file so it's
easy to open — but that path is never passed back into the tool by hand. Nothing
is generated yet.

**Human step (no command) — open the opportunities file and, for each angle
worth building, set `selected: true` and either accept the suggested format or
write a different one under `format (human-confirmed)`.**

**Step 2 — generate everything currently selected:**

```bash
python generate_content.py generate [--output scratch/]
```

| Argument | Meaning | Default |
|---|---|---|
| `--output` | Folder to write drafts into | `scratch/` |

No file to name and no opportunity to point at — this command scans every file in
`corpus/opportunities/`, finds every entry marked `selected: true` and not yet
`generated: true`, and writes one draft per entry into `scratch/<format>/`. Each
draft is scored by the voice-and-style and persuasiveness judges before it is
saved, and the scores are written into the draft's `evaluation:` header. It prints
the paths it wrote and marks each opportunity `generated: true` so a second run of
the same command does nothing (there is nothing new to pick up).

**Human step (no command) — read the drafts under `scratch/` and set
`approved: true` in the header of each one worth publishing.**

**Step 3 — publish everything currently approved:**

```bash
python generate_content.py publish [--output approved/]
```

| Argument | Meaning | Default |
|---|---|---|
| `--output` | Folder approved drafts are moved into | `approved/` |

This scans `scratch/`, finds every draft marked `approved: true`, moves it into
`approved/`, copies it into `corpus/published/`, and adds a line to
`corpus/index.md`. Anything still marked `approved: false` is left untouched in
`scratch/` for further review or editing.

## How Arize AX fits into this system

This is based on direct research against Arize's own documentation
(`arize.com/docs/ax/...`), done before writing this plan.

**Tracing — already set up, keep using it.** The OpenAI Agents SDK instrumentation
automatically produces a trace tree for every agent run: a top-level span for the
run, wrapping spans for each LLM call, with prompts, responses, and token counts
attached, plus tool-call spans whenever a tool is actually used. This is useful
during development (seeing exactly what the agent did at each pipeline stage) and
during the presentation (showing a real trace instead of describing the pipeline
in the abstract). Source: `arize.com/docs/ax/integrations/llm-providers/openai/openai-agents-sdk-tracing`.

**MCP tracing — instrument both sides if MCP tools are used.** The MCP instrumentor
only carries trace context between a client and a server; it does not generate
telemetry by itself. If any ingestion or generation step calls out to an MCP tool
server, both the calling code and the tool server need their own instrumentation,
or that part of the trace will show a gap. Source:
`arize.com/docs/phoenix/integrations/python/mcp-tracing`.

**Evaluators — used at generation and review.** Arize AX supports two kinds:

- *LLM-as-judge evaluators* score subjective qualities using a second model and a
  prompt template. These fit voice match, persuasiveness, and factual grounding —
  whether a generated piece sounds right, whether it would actually persuade, and
  whether it accurately reflects the source. This system already applies this
  pattern in-pipeline: the two generation-stage judges (voice-and-style and
  persuasiveness, see Module 3) and the idea scorer (Module 2) are LLM-as-judge
  evaluators whose scores are written into the artifacts themselves, so their
  traces show up in Arize AX next to the generation calls they grade.
- *Code evaluators* run plain Python checks (regex match, keyword presence, valid
  JSON) and fit objective, structural checks — for example, confirming a video
  script actually has scene headings with timestamps, or a sales asset contains a
  call to action. The `evaluation:` header being valid YAML makes these easy to
  add later.

Recommendation for this prototype: wire up one code evaluator per format to check
structure, and one LLM-as-judge evaluator (adapted from the built-in Hallucination
or Q&A Correctness template) to check that generated content doesn't drift from
its source. This gives the review step in Module 4 a second, automated signal
alongside human judgment, without building a large evaluation system.
Source: `arize.com/docs/ax/evaluate/evaluators/llm-as-a-judge` and
`arize.com/docs/ax/evaluate/code-evaluations`.

**Datasets and experiments — small, optional addition.** Arize AX lets you build a
small "golden dataset" (a handful of source examples plus the content angles you'd
expect from them) and run different prompt versions of a generation skill against
it as an "experiment," with results compared side by side. Worth doing in
miniature — five to ten examples for one format, most likely the technical
explainer — to show that the system's output quality can be measured and compared,
not just eyeballed. This is not required for the core pipeline to work, and should
be treated as a stretch goal if time is short. Source:
`arize.com/docs/ax/develop/datasets-and-experiments`.

**Prompt Hub — optional, not required.** Arize AX has a Prompt Hub for storing and
versioning prompts outside of code. For a short-lived prototype, keeping prompts as
version-controlled skill files in this repository is simpler and just as
transparent, so this plan does not depend on Prompt Hub. It's worth a one-line
mention in the presentation as a known alternative, not something to build.

**Tracing the build process itself — bonus, for the presentation.** Arize's
`coding-harness-tracing` project (`github.com/Arize-ai/coding-harness-tracing`)
captures a coding agent's own session — prompts, file edits, shell commands, tool
calls — as a trace, the same way the app traces its own runs. If time allows,
running this alongside the app's own Arize project makes for a strong presentation
moment: one platform showing both how the system was built and how it behaves at
runtime. This is a nice-to-have, not a requirement for the core deliverable.

## What is deliberately out of scope

- Video and audio ingestion (transcription pipelines). Pasted text is the stand-in.
- Automatically crawling a page's outbound links. Unbounded cost and relevance —
  pass the specific sub-links you want as additional `--source` values instead.
  See Module 1 for the full reasoning.
- A vector database for retrieval. `corpus/index.md` plus grep is enough at this
  size — see `CLAUDE.md` for the reasoning.
- A web UI. The CLI in "Desired end state" above is the whole interface.
- Multi-user review workflows. One human approves or rejects; that's the whole
  review model for a prototype.

These should be named explicitly in the README as tradeoffs, not left as silent
gaps — the assignment specifically asks for "communication and tradeoff awareness."
