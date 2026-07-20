# Module 3: Generate Content (three formats) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** Write one on-brand draft per human-selected, not-yet-generated content opportunity, in whichever of the three formats the human confirmed, and flip that opportunity's `generated` field so re-running the command never produces a duplicate.

**Architecture:** Four markdown skill files hold all the judgment — one shared voice/style guide plus one structure guide per output format — while `src/content_automation/generate.py` is a thin orchestrator that parses `corpus/opportunities/*.md`, resolves each selected opportunity's confirmed format against Module 1's `FORMATS` dict, and drives one OpenAI Agents SDK call per opportunity using the matching skill file as the agent's instructions. `generate_content.py`'s `generate` subcommand is the one-line CLI entry point that calls this orchestrator.

**Tech Stack:** Python 3.10+, `agents` (OpenAI Agents SDK — `Agent`, `Runner`), `arize-otel` tracing already wired up in `content_automation.tracing`, `pytest` with `monkeypatch` for TDD (already present in `.venv`, no new dependency declared), the `ax` CLI for Arize AX trace verification.

## Global Constraints
- Branch: create and work on `module-3-generate-content` off `main` before Task 1 (by the time this module starts, `main` already has Module 0, Module 1, and Module 2 merged in — `generate_content.py`, `ingest/fetch_source.py`, `skills/identify_opportunities.md`, and the `corpus/opportunities/*.md` checklist schema all already exist and work).
  ```bash
  git checkout main
  git pull
  git checkout -b module-3-generate-content
  ```
- Every task ends in exactly one commit. Never batch two tasks into one commit, never leave a task uncommitted.
- No mocks and no stubs in the exit-criteria task. The final verification must call the real OpenAI API using `OPENAI_API_KEY` from `.env`, and — for any task that runs an LLM call — confirm a real trace landed in Arize AX (project `content-marketing-automation`) using the `ax` CLI, the same way Module 0's tracing was verified. Tasks 9-11's own unit tests mock the OpenAI Agents SDK (`Runner.run`) deliberately — that is expected and correct for those tasks; only Task 12 is forbidden from mocking anything.
- Any task that authors a skill file, a corpus/strategy file, a persona, a voice guide, or a rubric (i.e. judgment content, not code) must be preceded by a dedicated research task (see the four research tasks below). Never author judgment content from your own unaided opinion.

### Assumed pre-existing interface (Module 1, already on `main`)

This module does not create or modify these — it only reads/extends them. Quoted verbatim from `docs/PLAN.md` and the task brief so later tasks don't have to re-derive them:

```python
# generate_content.py (Module 1, already exists)
FORMATS = {
    "technical_explainer": "skills/generate_technical_explainer.md",
    "sales_asset": "skills/generate_sales_asset.md",
    "video_script": "skills/generate_video_script.md",
}

def run_generate(args: argparse.Namespace) -> int:
    print("not yet implemented (Module 3)")
    return 1

# ...
generate_parser = subparsers.add_parser(
    "generate", help="Generate drafts for every selected opportunity"
)
generate_parser.add_argument(
    "--output", default="scratch/", help="Folder to write drafts into"
)
generate_parser.set_defaults(func=run_generate)

# ...
def main():
    args = parser.parse_args()
    return args.func(args)
```

`generate_content.py` guards its CLI dispatch behind `if __name__ == "__main__":`, so importing it (as this module's tests do) does not parse `sys.argv`. It calls `load_dotenv()` at module level (added during this module's whole-branch review — the original assumption that this was already true turned out to be false). `configure_tracing()` is NOT called at process start; it's called inside `_generate_one` itself (the function that makes the real Agents SDK call), matching Module 2's established pattern — Task 11's `run_generate` must not call `configure_tracing()` at all, only `flush()` after `generate_drafts()` returns. Dispatch is func-based throughout (`.set_defaults(func=...)` plus `args.func(args)` in `main()`) — Task 11 replaces only `run_generate`'s body; it never renames `run_generate`, never introduces a `cmd_generate` name, and never restructures dispatch into `if/elif` branches on `args.command`.

`corpus/opportunities/<date>-<slug>.md` (Module 2's output) uses exactly this per-opportunity checklist shape, quoted verbatim from `docs/PLAN.md`:

```markdown
## Opportunity: Why observability changes how teams ship AI features
- why it matters: ties directly to the source's point about silent failures
- sources: ingest/sources/some-post.md, ingest/sources/related-post.md
- suggested format: technical_explainer
- selected: false        <!-- human sets this to true to approve building it -->
- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
```

---

## File Structure

- `docs/research/voice-and-style.md` — Cited research grounding the shared voice/style guide. (new)
- `docs/research/technical-explainer-structure.md` — Cited research grounding the technical-explainer skill. (new)
- `docs/research/sales-asset-structure.md` — Cited research grounding the sales-asset skill. (new)
- `docs/research/video-script-structure.md` — Cited research grounding the video-script skill. (new)
- `skills/voice_and_style.md` — Shared tone/formatting rules referenced by all three generation skills. (new)
- `skills/generate_technical_explainer.md` — Problem → mechanism → example structure rules for the technical-explainer format. (new)
- `skills/generate_sales_asset.md` — Problem → angle → proof point → ask structure rules for the sales-asset format. (new)
- `skills/generate_video_script.md` — Scene-by-scene, voiceover/on-screen structure rules for the video-script format. (new)
- `src/content_automation/text_utils.py` — `slugify_heading()`, the one shared slugify implementation used everywhere an opportunity anchor is built (imported by this module and, later, Module 4). (new)
- `src/content_automation/generate.py` — Parses `corpus/opportunities/*.md`, resolves each opportunity's confirmed format, calls the matching skill via the OpenAI Agents SDK, writes `scratch/<format>/<date>-<slug>.md`, flips `generated: true` in place. (new)
- `generate_content.py` — Modified: `run_generate` body replaced to call `generate_drafts`.
- `tests/content_automation/test_text_utils.py` — Unit tests for `slugify_heading`. (new)
- `tests/content_automation/test_generate.py` — Unit tests for opportunity parsing, slug generation, and the `generated` flag flip. (new)
- `tests/content_automation/test_generate_drafts.py` — Unit tests for `generate_drafts`, with the OpenAI Agents SDK mocked. (new)
- `tests/test_cli_generate.py` — Unit tests for the `generate` subcommand's CLI wiring. (new)
- `tests/skills/test_voice_and_style.py` — Structural check that the voice/style skill exists and cites its research doc. (new)
- `tests/skills/test_generate_technical_explainer.py` — Structural check for the technical-explainer skill. (new)
- `tests/skills/test_generate_sales_asset.py` — Structural check for the sales-asset skill. (new)
- `tests/skills/test_generate_video_script.py` — Structural check for the video-script skill. (new)

## Tasks

### Task 1: Research voice and style (workflow, max 10 agents)

Five angles, one agent each: (1) Arize's own public blog voice, read directly off the two locked-in demo Arize posts; (2) general B2B technical-marketing voice principles for a developer/technical-buyer audience; (3) how technical writing teams keep multiple formats sounding like one consistent brand voice; (4) how Arize's voice compares to the other two locked-in demo sources (Anthropic's and LangChain's engineering blogs) on the same topic, to find the register common across all three; (5) what tone principles specifically build credibility with a developer audience versus a general business audience. This is a custom Workflow script, not the stock `deep-research` workflow, and stays at 5 agents (well under the 10-agent cap).

**Files:**
- Create: `docs/research/voice-and-style.md`

**Interfaces:**
- Consumes: nothing from earlier tasks — this is the first task in the module.
- Produces: `docs/research/voice-and-style.md`, required reading for Task 2.

- [ ] **Step 1: Define the research angles and the workflow script**

  ```javascript
  export const meta = {
    name: 'voice-and-style-research',
    description: 'Research Arize\'s public blog voice and general B2B technical-marketing voice principles for a shared skills/voice_and_style.md guide.',
    phases: [{ title: 'Research' }],
  }
  phase('Research')
  const ANGLES = [
    { key: 'arize-blog-voice', prompt: 'Read https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/ and https://arize.com/blog/common-ai-agent-failures/ in full. Describe Arize\'s actual public blog voice: sentence length and structure, how technical the vocabulary gets before it explains itself, first/second person usage, how posts open and close, and how headers/lists are used. Quote 3-5 short representative phrases verbatim, each with the URL it came from.' },
    { key: 'b2b-technical-marketing-voice', prompt: 'Research general principles of strong B2B technical-marketing voice for a developer/technical-buyer audience (developer marketing guides, engineering-blog style write-ups from companies like Stripe, Twilio, Segment). Summarize the 5-8 most concretely actionable principles, each with a source URL.' },
    { key: 'cross-format-consistency', prompt: 'Research how technical writing/marketing teams keep multiple content formats (long-form article, one-pager, video script) sounding like one consistent brand voice despite very different structures. Look for named voice-and-tone frameworks (e.g. Mailchimp\'s public voice-and-tone guide) and summarize the mechanism they use (a shared word list, a shared banned-words list, a shared reader stance, etc.), with source URLs.' },
    { key: 'vendor-voice-comparison', prompt: 'Read https://www.anthropic.com/engineering/multi-agent-research-system and https://blog.langchain.com/on-agent-frameworks-and-agent-observability/. Compare their voice to Arize\'s blog voice on the same topic (agent observability/reliability). Identify what register is common across all three (e.g. precise, engineer-to-engineer, evidence-led) versus what differs, with source URLs and short quotes.' },
    { key: 'developer-audience-tone-principles', prompt: 'Research what tone principles specifically build credibility with a developer/technical-buyer audience versus a general business audience (avoiding hype words, showing evidence instead of asserting claims, precise terminology over vague superlatives). Cite 4-6 sources with URLs.' },
  ]
  const results = await parallel(ANGLES.map(a => () =>
    agent(a.prompt, { label: `research:${a.key}` })
  ))
  return results.filter(Boolean)
  ```

- [ ] **Step 2: Run the workflow and save findings** — Invoke the Workflow tool with the exact script above. Once all 5 agents return, combine their findings into `docs/research/voice-and-style.md` with one `##` section per angle (heading = the angle's `key`), each section holding that agent's findings plus every source URL it cited, followed by a final `## Summary for skills/voice_and_style.md` section with 3-6 bullet takeaways that Task 2 must turn into concrete rules. Confirm the file exists: `test -f docs/research/voice-and-style.md && wc -l docs/research/voice-and-style.md` — expect a non-zero line count.

- [ ] **Step 3: Commit**
  ```bash
  git add docs/research/voice-and-style.md
  git commit -m "$(cat <<'EOF'
  Add cited research on Arize's blog voice and B2B technical-marketing tone, grounding the shared voice/style skill.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 2: Author skills/voice_and_style.md

**Files:**
- Create: `skills/voice_and_style.md`
- Test: `tests/skills/test_voice_and_style.py`

**Interfaces:**
- Consumes: `docs/research/voice-and-style.md` (required reading, Task 1).
- Produces: `skills/voice_and_style.md`, read by Tasks 4, 6, 8 (as background for authoring the format skills) and by Task 10's `_generate_one` at `VOICE_AND_STYLE_PATH = "skills/voice_and_style.md"`.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/skills/test_voice_and_style.py
  from pathlib import Path

  RESEARCH_PATH = Path("docs/research/voice-and-style.md")
  SKILL_PATH = Path("skills/voice_and_style.md")


  def test_voice_and_style_skill_cites_research_and_has_required_sections():
      assert RESEARCH_PATH.exists(), "run Task 1 (research) first"
      assert SKILL_PATH.exists(), "skills/voice_and_style.md has not been authored yet"

      text = SKILL_PATH.read_text(encoding="utf-8")
      assert "docs/research/voice-and-style.md" in text
      assert "## Voice principles" in text
      assert "## Formatting rules shared across all three formats" in text
      assert "## How the three formats stay one voice despite different shapes" in text
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/skills/test_voice_and_style.py -q
  ```
  Expected failure: `AssertionError: skills/voice_and_style.md has not been authored yet`

- [ ] **Step 3: Minimal implementation**

  ```markdown
  # Voice and Style

  > Research basis: docs/research/voice-and-style.md — read that file before
  > editing this one; it documents the actual public sources this guide is
  > built from.

  Shared tone and formatting rules for every skill in `skills/generate_*.md`.
  Read this file first, then layer the format-specific skill's structure
  rules on top of it. The goal: a technical explainer, a sales one-pager, and
  a video script generated from the same opportunity should read like they
  came from the same writer, even though their shapes are completely
  different.

  ## Voice principles

  1. **Precise over impressive.** State the mechanism, not the adjective.
     Prefer "traces the call graph across agent handoffs" over "revolutionary
     observability." If a claim can't be traced to a specific source
     sentence, don't make it.
  2. **Second person, engineer to engineer.** Address the reader as "you,"
     the way an engineer explains something to another engineer — not
     "organizations seeking to modernize their AI stack."
  3. **Evidence before assertion.** Every non-obvious claim should point at
     something concrete: a specific failure mode, a specific span kind, a
     specific quote from a source. Cite the source inline when a claim comes
     from one (e.g. "as Anthropic's own engineering team found...").
  4. **Short sentences, plain verbs.** Default to active voice and one idea
     per sentence. Long sentences are allowed only when the idea genuinely
     doesn't split cleanly.
  5. **No unearned superlatives.** Banned unless directly quoting a source:
     "revolutionary," "seamless," "game-changing," "next-generation,"
     "unlock," "supercharge." Say what the thing does instead.
  6. **Show the failure before the fix.** Every format should ground itself
     in a concrete problem before describing a mechanism or making an ask —
     this is what keeps a technical explainer, a sales asset, and a video
     script feeling like the same argument told three ways.

  ## Formatting rules shared across all three formats

  - Use `##` for top-level sections within a draft body (the YAML frontmatter
    header already uses `---`, so body sections start one level down).
  - Prefer bullets over dense paragraphs for anything enumerable (failure
    modes, steps, proof points).
  - Write numbers as numerals (3, not "three") except at the start of a
    sentence.
  - Never invent a statistic, benchmark, or customer name that isn't present
    in the source material passed in. If the source doesn't have a number,
    don't add one.
  - Keep terminology consistent with the source material's own terms (e.g.
    if a source says "span," don't rename it "event" partway through).

  ## How the three formats stay one voice despite different shapes

  - All three open with the same problem framing pulled from the same source
    material — only the depth and next step differ.
  - All three avoid the banned-superlative list above.
  - All three are grounded in the same `sources:` field from the opportunity
    — never introduce a claim that isn't traceable to one of those files or
    to `corpus/published/`.
  - Only the *ending* differs by design: a technical explainer ends with a
    worked example, a sales asset ends with a proof point and an ask, a
    video script ends with an on-screen call-to-action line. Everything
    before that is built from the same voice principles above.
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/skills/test_voice_and_style.py -q
  ```
  Expected output: `1 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add skills/voice_and_style.md tests/skills/test_voice_and_style.py
  git commit -m "$(cat <<'EOF'
  Author skills/voice_and_style.md, the shared voice/formatting guide for all three generation skills.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 3: Research technical explainer structure (workflow, max 10 agents)

Five angles: (1) the problem → mechanism → example pattern itself and where it comes from; (2) real published examples of strong technical explainer posts and their structural pattern; (3) developer-documentation guidance on problem-framing before mechanism; (4) best practice for when/how to use code snippets or concrete examples aimed at engineers; (5) typical length/pacing/heading structure for a "read in under 10 minutes" explainer.

**Files:**
- Create: `docs/research/technical-explainer-structure.md`

**Interfaces:**
- Consumes: nothing new.
- Produces: `docs/research/technical-explainer-structure.md`, required reading for Task 4.

- [ ] **Step 1: Define the research angles and the workflow script**

  ```javascript
  export const meta = {
    name: 'technical-explainer-structure-research',
    description: 'Research what structure makes a strong developer-audience technical explainer.',
    phases: [{ title: 'Research' }],
  }
  phase('Research')
  const ANGLES = [
    { key: 'problem-mechanism-example-pattern', prompt: 'Research the "problem -> mechanism -> example" structural pattern for technical explainers aimed at engineers. Where does this pattern come from, why does it work for a developer audience, and what do the 3 stages typically each need to contain? Cite sources with URLs.' },
    { key: 'real-world-examples', prompt: 'Find and analyze 3-5 real, currently-live examples of strong technical explainer blog posts (e.g. engineering blogs from Stripe, Cloudflare, Segment, or similar companies explaining a technical concept to developers). For each, extract its actual section structure and note the URL.' },
    { key: 'developer-docs-structure', prompt: 'Research how developer-facing technical writing guidance (e.g. Google\'s technical writing courses, Write the Docs community guidance) recommends structuring an explanation: framing the problem before the mechanism, use of headings, and use of examples. Cite sources with URLs.' },
    { key: 'code-example-usage', prompt: 'Research best practices for when and how to include code snippets or concrete worked examples in a technical explainer aimed at engineers, versus when a walkthrough without code is more appropriate. Cite sources with URLs.' },
    { key: 'length-and-pacing', prompt: 'Research typical length, section pacing, and heading structure for a technical explainer meant to be read in under 10 minutes by an engineer. Cite sources with URLs.' },
  ]
  const results = await parallel(ANGLES.map(a => () =>
    agent(a.prompt, { label: `research:${a.key}` })
  ))
  return results.filter(Boolean)
  ```

- [ ] **Step 2: Run the workflow and save findings** — Invoke the Workflow tool with the exact script above. Combine the 5 agents' findings into `docs/research/technical-explainer-structure.md`, one `##` section per angle key plus source URLs, ending with a `## Summary for skills/generate_technical_explainer.md` section of 3-6 bullet takeaways. Confirm: `test -f docs/research/technical-explainer-structure.md && wc -l docs/research/technical-explainer-structure.md`.

- [ ] **Step 3: Commit**
  ```bash
  git add docs/research/technical-explainer-structure.md
  git commit -m "$(cat <<'EOF'
  Add cited research on technical explainer structure for a developer audience.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 4: Author skills/generate_technical_explainer.md

**Files:**
- Create: `skills/generate_technical_explainer.md`
- Test: `tests/skills/test_generate_technical_explainer.py`

**Interfaces:**
- Consumes: `docs/research/technical-explainer-structure.md` (Task 3); `skills/voice_and_style.md` (Task 2).
- Produces: `skills/generate_technical_explainer.md`, read by Task 10's `_generate_one` via `FORMATS["technical_explainer"]`.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/skills/test_generate_technical_explainer.py
  from pathlib import Path

  RESEARCH_PATH = Path("docs/research/technical-explainer-structure.md")
  SKILL_PATH = Path("skills/generate_technical_explainer.md")


  def test_technical_explainer_skill_cites_research_and_has_required_sections():
      assert RESEARCH_PATH.exists(), "run Task 3 (research) first"
      assert SKILL_PATH.exists(), "skills/generate_technical_explainer.md has not been authored yet"

      text = SKILL_PATH.read_text(encoding="utf-8")
      assert "docs/research/technical-explainer-structure.md" in text
      assert "## Required structure: problem -> mechanism -> example" in text
      assert "## The problem" in text
      assert "## How it actually works" in text
      assert "## A worked example" in text
      assert "## Why it matters" in text
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/skills/test_generate_technical_explainer.py -q
  ```
  Expected failure: `AssertionError: skills/generate_technical_explainer.md has not been authored yet`

- [ ] **Step 3: Minimal implementation**

  ```markdown
  # Generate: Technical Explainer

  > Research basis: docs/research/technical-explainer-structure.md — read
  > that file before editing this one.

  Writes a long-form technical explainer for a developer or technical-buyer
  audience, grounded in the opportunity's source material. Read
  `skills/voice_and_style.md` first — this file only adds structure rules,
  not voice rules.

  ## Required structure: problem -> mechanism -> example

  1. **`## The problem`** — Open with the concrete failure or gap the source
     material describes (e.g. an agent silently picking the wrong tool, a
     trace with no span for a sub-agent call). Ground this in a specific
     sentence or claim from one of the `sources:` files, not a generic
     industry statement.
  2. **`## How it actually works`** — Explain the mechanism that addresses
     the problem, at the depth an engineer needs to evaluate it, not
     marketing depth. Name the actual technical primitives from the source
     (e.g. span kinds, the OpenTelemetry/OpenInference relationship)
     precisely — do not soften or generalize a term the source used
     specifically.
  3. **`## A worked example`** — Walk through one concrete scenario end to
     end (a specific agent trace, a specific failure sequence) so the reader
     can see the mechanism apply to something real, not just described in
     the abstract. Prefer a walk-through over a code block if the source
     material doesn't include actual code to draw from — never invent
     example code that isn't grounded in the source.
  4. **`## Why it matters`** — Close with one short paragraph connecting
     back to the opportunity's "why it matters" framing — what changes for
     the reader once they understand this.

  ## Length and pacing

  - Target 700-1100 words total across the four sections above — long
    enough to actually explain the mechanism, short enough to read in one
    sitting.
  - Section 2 (the mechanism) should be the longest section — it's the
    reason someone is reading a technical explainer instead of a sales
    asset.
  - Use a numbered or bulleted list inside section 2 if the mechanism has
    distinct, enumerable parts (e.g. distinct span kinds, distinct failure
    modes) rather than describing them all in one paragraph.

  ## What to avoid

  - Do not open with a company or product name — open with the problem.
  - Do not include a call-to-action or an "ask" — that belongs in the sales
    asset, not here. A technical explainer's job is to be correct and
    complete, not to close a deal.
  - Do not cite a specific `gen_ai.*` OpenTelemetry attribute name unless it
    appears verbatim in one of the ingested source files — some of those
    attribute names are mid-migration and unconfirmed; see the ingestion
    citation caveat in `docs/PLAN.md`.
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/skills/test_generate_technical_explainer.py -q
  ```
  Expected output: `1 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add skills/generate_technical_explainer.md tests/skills/test_generate_technical_explainer.py
  git commit -m "$(cat <<'EOF'
  Author skills/generate_technical_explainer.md with a problem -> mechanism -> example structure.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 5: Research sales asset structure (workflow, max 10 agents)

Five angles: (1) canonical sales enablement one-pager structure; (2) how proof points are chosen/framed in technical/competitive sales collateral; (3) what makes a sales asset actually usable live in a call; (4) effective call-to-action/"ask" framing in B2B one-pagers; (5) how to reference an outside (non-competitor) vendor's material for credibility without disparaging them.

**Files:**
- Create: `docs/research/sales-asset-structure.md`

**Interfaces:**
- Consumes: nothing new.
- Produces: `docs/research/sales-asset-structure.md`, required reading for Task 6.

- [ ] **Step 1: Define the research angles and the workflow script**

  ```javascript
  export const meta = {
    name: 'sales-asset-structure-research',
    description: 'Research what a sales-enablement one-pager needs structurally to be usable by a seller in a real call.',
    phases: [{ title: 'Research' }],
  }
  phase('Research')
  const ANGLES = [
    { key: 'one-pager-structure', prompt: 'Research the canonical structure of a sales-enablement one-pager: problem, angle/differentiator, proof point, call-to-action/ask. Cite sales-enablement frameworks and sources with URLs.' },
    { key: 'proof-point-sourcing', prompt: 'Research how proof points and social proof are typically chosen and framed in competitive or technical sales collateral (e.g. quoting an independent third party rather than only self-reported claims). Cite sources with URLs.' },
    { key: 'seller-usability', prompt: 'Research what makes a sales one-pager actually usable live in a sales call versus only useful read afterward: skimmability, bullet density, handling likely objections in advance. Cite sources with URLs.' },
    { key: 'call-to-action-patterns', prompt: 'Research effective "ask" / next-step framing patterns in B2B sales one-pagers (e.g. a single specific next step versus a vague "learn more"). Cite sources with URLs.' },
    { key: 'competitive-positioning', prompt: 'Research how sales collateral references an outside, non-competitor vendor\'s public material to build credibility (e.g. "even an independent team observed the same thing") without disparaging that vendor by name. Cite sources with URLs.' },
  ]
  const results = await parallel(ANGLES.map(a => () =>
    agent(a.prompt, { label: `research:${a.key}` })
  ))
  return results.filter(Boolean)
  ```

- [ ] **Step 2: Run the workflow and save findings** — Invoke the Workflow tool with the exact script above. Combine the 5 agents' findings into `docs/research/sales-asset-structure.md`, one `##` section per angle key plus source URLs, ending with a `## Summary for skills/generate_sales_asset.md` section of 3-6 bullet takeaways. Confirm: `test -f docs/research/sales-asset-structure.md && wc -l docs/research/sales-asset-structure.md`.

- [ ] **Step 3: Commit**
  ```bash
  git add docs/research/sales-asset-structure.md
  git commit -m "$(cat <<'EOF'
  Add cited research on sales enablement one-pager structure and seller usability.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 6: Author skills/generate_sales_asset.md

**Files:**
- Create: `skills/generate_sales_asset.md`
- Test: `tests/skills/test_generate_sales_asset.py`

**Interfaces:**
- Consumes: `docs/research/sales-asset-structure.md` (Task 5); `skills/voice_and_style.md` (Task 2).
- Produces: `skills/generate_sales_asset.md`, read by Task 10's `_generate_one` via `FORMATS["sales_asset"]`.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/skills/test_generate_sales_asset.py
  from pathlib import Path

  RESEARCH_PATH = Path("docs/research/sales-asset-structure.md")
  SKILL_PATH = Path("skills/generate_sales_asset.md")


  def test_sales_asset_skill_cites_research_and_has_required_sections():
      assert RESEARCH_PATH.exists(), "run Task 5 (research) first"
      assert SKILL_PATH.exists(), "skills/generate_sales_asset.md has not been authored yet"

      text = SKILL_PATH.read_text(encoding="utf-8")
      assert "docs/research/sales-asset-structure.md" in text
      assert "## Required structure: problem -> angle -> proof point -> ask" in text
      assert "## The problem" in text
      assert "## The angle" in text
      assert "## Proof point" in text
      assert "## The ask" in text
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/skills/test_generate_sales_asset.py -q
  ```
  Expected failure: `AssertionError: skills/generate_sales_asset.md has not been authored yet`

- [ ] **Step 3: Minimal implementation**

  ```markdown
  # Generate: Sales Asset

  > Research basis: docs/research/sales-asset-structure.md — read that file
  > before editing this one.

  Writes a short sales-enablement one-pager a seller can actually use live
  in a call or paste into an email. Read `skills/voice_and_style.md` first
  — this file only adds structure rules, not voice rules.

  ## Required structure: problem -> angle -> proof point -> ask

  1. **`## The problem`** — 2-3 sentences max. The pain point the buyer
     recognizes immediately, grounded in the opportunity's source material.
  2. **`## The angle`** — 2-4 sentences on why this problem is more than it
     looks like, and why the specific angle in this opportunity is the
     right way to think about it. This is the seller's talking point, not a
     feature list.
  3. **`## Proof point`** — One concrete, sourced piece of evidence: a
     quote, a specific finding, or a specific named example from the
     `sources:` files (e.g. Anthropic's own account of a multi-agent
     failure mode, or LangChain's independent take, since the outside
     vendor source exists specifically to make this section more credible
     than an all-Arize brief would be). Never fabricate a customer name,
     number, or quote that isn't in the source material.
  4. **`## The ask`** — One sentence, one concrete next step (a call, a
     demo, a specific follow-up question to raise) — never more than one
     ask per asset.

  ## Formatting for usability in a live call

  - Total length: under 200 words across all four sections — a seller must
    be able to scan it in the seconds before or during a call.
  - Every section is bullets or 1-3 short sentences, never a dense
    paragraph.
  - Bold the single sentence in "The angle" that's the actual talking
    point, so it's visible at a glance.
  - If the source material includes a competing or independent vendor's
    point (e.g. the LangChain source in this project's demo set), use it to
    reinforce credibility ("even an outside team observed the same
    thing") — never to disparage that vendor by name.

  ## What to avoid

  - Do not explain the underlying mechanism in technical depth — that's the
    technical explainer's job. A seller needs the headline, not the
    internals.
  - Do not include more than one proof point — a one-pager with three
    stacked proof points stops being scannable in a live call.
  - Do not write a generic ask like "learn more" — make it a specific,
    concrete next step.
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/skills/test_generate_sales_asset.py -q
  ```
  Expected output: `1 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add skills/generate_sales_asset.md tests/skills/test_generate_sales_asset.py
  git commit -m "$(cat <<'EOF'
  Author skills/generate_sales_asset.md with a problem -> angle -> proof point -> ask structure.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 7: Research video script structure (workflow, max 10 agents)

Five angles: (1) scene-heading/numbering conventions for short explainer/demo video scripts; (2) how voiceover narration and on-screen text are typically split in a script format; (3) runtime pacing guidelines (words/seconds per scene) for a 60-90 second technical video; (4) structure specific to software/technical demo videos versus generic marketing video; (5) industry-standard script formatting for short-form video.

**Files:**
- Create: `docs/research/video-script-structure.md`

**Interfaces:**
- Consumes: nothing new.
- Produces: `docs/research/video-script-structure.md`, required reading for Task 8.

- [ ] **Step 1: Define the research angles and the workflow script**

  ```javascript
  export const meta = {
    name: 'video-script-structure-research',
    description: 'Research how short technical explainer/demo video scripts are structured: scene headings, voiceover vs on-screen text, runtime pacing.',
    phases: [{ title: 'Research' }],
  }
  phase('Research')
  const ANGLES = [
    { key: 'scene-heading-conventions', prompt: 'Research conventions for scene headings/numbering in short (under 2 minute) explainer or demo video scripts. Cite sources with URLs.' },
    { key: 'voiceover-vs-onscreen-text', prompt: 'Research how voiceover narration and on-screen text/captions are typically split in a short-form script format (e.g. two-column AV script conventions). Cite sources with URLs.' },
    { key: 'runtime-pacing', prompt: 'Research pacing guidelines (words per minute, seconds per scene) for a 60-90 second technical explainer or demo video script. Cite sources with URLs.' },
    { key: 'demo-video-structure', prompt: 'Research the structure specifically used for software/technical demo videos (hook, problem, product moment, call-to-action) as distinct from a generic brand marketing video. Cite sources with URLs.' },
    { key: 'script-formatting-standards', prompt: 'Research industry-standard script formatting for short-form video (screenplay-style scene headings vs. two-column AV script) and how it applies to a technical marketing video. Cite sources with URLs.' },
  ]
  const results = await parallel(ANGLES.map(a => () =>
    agent(a.prompt, { label: `research:${a.key}` })
  ))
  return results.filter(Boolean)
  ```

- [ ] **Step 2: Run the workflow and save findings** — Invoke the Workflow tool with the exact script above. Combine the 5 agents' findings into `docs/research/video-script-structure.md`, one `##` section per angle key plus source URLs, ending with a `## Summary for skills/generate_video_script.md` section of 3-6 bullet takeaways. Confirm: `test -f docs/research/video-script-structure.md && wc -l docs/research/video-script-structure.md`.

- [ ] **Step 3: Commit**
  ```bash
  git add docs/research/video-script-structure.md
  git commit -m "$(cat <<'EOF'
  Add cited research on short technical video script structure and pacing.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 8: Author skills/generate_video_script.md

**Files:**
- Create: `skills/generate_video_script.md`
- Test: `tests/skills/test_generate_video_script.py`

**Interfaces:**
- Consumes: `docs/research/video-script-structure.md` (Task 7); `skills/voice_and_style.md` (Task 2).
- Produces: `skills/generate_video_script.md`, read by Task 10's `_generate_one` via `FORMATS["video_script"]`.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/skills/test_generate_video_script.py
  from pathlib import Path

  RESEARCH_PATH = Path("docs/research/video-script-structure.md")
  SKILL_PATH = Path("skills/generate_video_script.md")


  def test_video_script_skill_cites_research_and_has_required_sections():
      assert RESEARCH_PATH.exists(), "run Task 7 (research) first"
      assert SKILL_PATH.exists(), "skills/generate_video_script.md has not been authored yet"

      text = SKILL_PATH.read_text(encoding="utf-8")
      assert "docs/research/video-script-structure.md" in text
      assert "## Required format: numbered scenes, voiceover and on-screen text split" in text
      assert "**Voiceover:**" in text
      assert "**On-screen:**" in text
      assert "## Runtime pacing" in text
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/skills/test_generate_video_script.py -q
  ```
  Expected failure: `AssertionError: skills/generate_video_script.md has not been authored yet`

- [ ] **Step 3: Minimal implementation**

  ```markdown
  # Generate: Video Script

  > Research basis: docs/research/video-script-structure.md — read that
  > file before editing this one.

  Writes a scene-by-scene script for a short (60-90 second) technical
  explainer or demo video, grounded in the opportunity's source material.
  Read `skills/voice_and_style.md` first — this file only adds structure
  rules, not voice rules.

  ## Required format: numbered scenes, voiceover and on-screen text split

  Write the whole script as a sequence of `## Scene N` headings (number
  them sequentially starting at 1). Each scene must contain exactly these
  two labeled lines:

  ```
  ## Scene 1
  **Voiceover:** <what is spoken aloud in this scene>
  **On-screen:** <what text or visual appears on screen — kept short enough
  to read in the scene's runtime>
  ```

  ## Required scene sequence

  1. **Scene 1 — Hook.** One sentence naming the problem, spoken as a
     question or a concrete failure a viewer would recognize. On-screen:
     the problem stated in under 8 words.
  2. **Scene 2 — Problem, one level deeper.** Ground the hook in the
     specific failure mode from the source material (e.g. an agent silently
     picking the wrong tool). On-screen: a short label naming the failure
     mode.
  3. **Scene 3 — The mechanism, in one beat.** The single clearest sentence
     that explains how the mechanism addresses the problem — not the full
     explanation from the technical explainer, just the one idea that fits
     in video pacing. On-screen: a simple diagram description or the one
     key term.
  4. **Scene 4 — Concrete moment.** One specific example, trace, or
     scenario from the source material, described the way a demo would show
     it on screen. On-screen: the specific detail (e.g. a span name, a
     failure label).
  5. **Scene 5 — Close.** One sentence connecting back to why this matters,
     ending with a single on-screen call-to-action line.

  ## Runtime pacing

  - Target 4-5 scenes, 12-18 seconds of spoken voiceover per scene, for a
    total runtime of roughly 60-90 seconds — note the estimated total
    runtime in one line at the very top of the draft body, above Scene 1,
    e.g. `**Estimated runtime:** ~75 seconds`.
  - Keep each `**Voiceover:**` line to one or two short sentences — video
    pacing does not tolerate long sentences the way a written explainer
    does.
  - Keep each `**On-screen:**` line short enough to actually read in that
    scene's runtime (a rough rule: under 8 words per 3 seconds of scene
    time).

  ## What to avoid

  - Do not write dialogue between multiple speakers — this is a single
    voiceover script, not a multi-person scene.
  - Do not describe camera angles or production direction — on-screen lines
    describe *content* (text/visual), not cinematography.
  - Do not exceed 5 scenes — longer scripts stop being a "short explainer"
    and need a different format entirely.
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/skills/test_generate_video_script.py -q
  ```
  Expected output: `1 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add skills/generate_video_script.md tests/skills/test_generate_video_script.py
  git commit -m "$(cat <<'EOF'
  Author skills/generate_video_script.md with numbered scenes and voiceover/on-screen split.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 9: Shared slugify helper, opportunity parsing, and generated-flag flip

**Files:**
- Create: `src/content_automation/text_utils.py` — the one shared `slugify_heading()` implementation for this whole codebase.
- Create: `src/content_automation/generate.py`
- Test: `tests/content_automation/test_text_utils.py`
- Test: `tests/content_automation/test_generate.py`

**Interfaces:**
- Consumes: `corpus/opportunities/*.md` checklist schema exactly as Module 2 produces it — literal fields `## Opportunity: <title>`, `- why it matters: ...`, `- sources: ...`, `- suggested format: ...`, `- selected: true|false`, `- format (human-confirmed): ...`, `- generated: true|false` (quoted above under "Assumed pre-existing interface").
- Produces: `slugify_heading(title)` in `src/content_automation/text_utils.py` — the one shared slugify implementation in this codebase; every place that turns an opportunity's `## Opportunity: <title>` heading into an anchor imports this exact function, including Module 4 when it recomputes an anchor to match against (Module 4 must import it from here rather than defining its own). `parse_opportunities(path)` and `_flip_generated(path, anchor)` in `src/content_automation/generate.py` are built on top of it. All three are consumed by Task 10's `generate_drafts`.

- [ ] **Step 1: Write the failing test for the shared slugify helper**

  ```python
  # tests/content_automation/test_text_utils.py
  from content_automation.text_utils import slugify_heading


  def test_slugify_heading_matches_plan_example():
      assert (
          slugify_heading("Why observability changes how teams ship AI features")
          == "why-observability-changes-how-teams-ship-ai-features"
      )


  def test_slugify_heading_strips_punctuation_and_collapses_whitespace():
      assert (
          slugify_heading("  Hello, World!!   Multiple   Spaces  ")
          == "hello-world-multiple-spaces"
      )
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/content_automation/test_text_utils.py -q
  ```
  Expected failure: `ModuleNotFoundError: No module named 'content_automation.text_utils'`

- [ ] **Step 3: Minimal implementation**

  ```python
  # src/content_automation/text_utils.py
  """Shared text-transformation helpers.

  slugify_heading() is the one slugify implementation in this codebase.
  Every place that turns an opportunity's '## Opportunity: <title>' heading
  into an anchor imports this exact function — Module 3's generate.py below,
  and later Module 4 when it recomputes an anchor to match against — so the
  same input always produces the same output.
  """

  import re


  def slugify_heading(title: str) -> str:
      """Lowercase, strip characters outside [a-z0-9\\s-], collapse
      whitespace runs to a single '-', and strip leading/trailing '-'.
      """
      slug = title.strip().lower()
      slug = re.sub(r"[^a-z0-9\s-]", "", slug)
      slug = re.sub(r"\s+", "-", slug).strip("-")
      return slug
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/content_automation/test_text_utils.py -q
  ```
  Expected output: `2 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add src/content_automation/text_utils.py tests/content_automation/test_text_utils.py
  git commit -m "$(cat <<'EOF'
  Add the shared slugify_heading() helper in content_automation/text_utils.py, the one anchor-slugging implementation used across this codebase.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

- [ ] **Step 6: Write the failing test for opportunity parsing and the generated-flag flip**

  ```python
  # tests/content_automation/test_generate.py
  import textwrap

  from content_automation.generate import parse_opportunities, _flip_generated


  FIXTURE = textwrap.dedent("""\
      ## Opportunity: Why observability changes how teams ship AI features
      - why it matters: ties directly to the source's point about silent failures
      - sources: ingest/sources/some-post.md, ingest/sources/related-post.md
      - suggested format: technical_explainer
      - selected: true
      - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
      - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

      ## Opportunity: The hidden cost of agent failures nobody logs
      - why it matters: pairs the Arize and Anthropic failure-mode material into one pain-point angle
      - sources: ingest/sources/arize-common-failures.md, ingest/sources/anthropic-multi-agent.md
      - suggested format: sales_asset
      - selected: true
      - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
      - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
      """)


  def test_parse_opportunities_reads_both_blocks(tmp_path):
      path = tmp_path / "2026-07-19-demo.md"
      path.write_text(FIXTURE)

      opportunities = parse_opportunities(str(path))

      assert len(opportunities) == 2
      first, second = opportunities
      assert first["title"] == "Why observability changes how teams ship AI features"
      assert first["anchor"] == "why-observability-changes-how-teams-ship-ai-features"
      assert first["sources"] == "ingest/sources/some-post.md, ingest/sources/related-post.md"
      assert first["suggested_format"] == "technical_explainer"
      assert first["selected"] is True
      assert first["format_confirmed"] == ""
      assert first["generated"] is False
      assert second["suggested_format"] == "sales_asset"


  def test_flip_generated_only_changes_target_block(tmp_path):
      path = tmp_path / "2026-07-19-demo.md"
      path.write_text(FIXTURE)

      _flip_generated(str(path), "why-observability-changes-how-teams-ship-ai-features")

      updated = path.read_text()
      opportunities = parse_opportunities(str(path))
      assert opportunities[0]["generated"] is True
      assert opportunities[1]["generated"] is False
      assert updated.count("- generated: false") == 1
      assert updated.count("- generated: true") == 1
  ```

- [ ] **Step 7: Run test, confirm it fails**
  ```bash
  python -m pytest tests/content_automation/test_generate.py -q
  ```
  Expected failure: `ModuleNotFoundError: No module named 'content_automation.generate'`

- [ ] **Step 8: Minimal implementation**

  ```python
  # src/content_automation/generate.py
  """Module 3: parse corpus/opportunities/*.md (Module 2's checklist schema).

  generate_drafts(), the orchestration entry point that calls the OpenAI
  Agents SDK, is added in a later task — this file starts with just the
  deterministic parsing and in-place field-flip logic. Anchors are built
  with the one shared slugify_heading() helper from
  content_automation.text_utils — this file never defines its own slugify
  implementation.
  """

  import re

  from content_automation.text_utils import slugify_heading

  _OPPORTUNITY_BLOCK_RE = re.compile(r"(?ms)^## Opportunity: .*?(?=^## Opportunity: |\Z)")


  def _strip_comment(value):
      return value.split("<!--")[0].strip()


  def parse_opportunities(path):
      """Parse one corpus/opportunities/<date>-<slug>.md file (Module 2's
      checklist schema) into a list of dicts, one per '## Opportunity:' block.
      """
      with open(path, "r", encoding="utf-8") as f:
          text = f.read()

      opportunities = []
      for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
          block = match.group(0)
          heading_line, _, body = block.partition("\n")
          title = heading_line[len("## Opportunity: "):].strip()

          def field(pattern):
              m = re.search(pattern, body)
              return _strip_comment(m.group(1)) if m else ""

          why_it_matters = field(r"(?m)^-\s*why it matters:\s*(.*)$")
          sources = field(r"(?m)^-\s*sources:\s*(.*)$")
          suggested_format = field(r"(?m)^-\s*suggested format:\s*(.*)$")
          selected = field(r"(?m)^-\s*selected:\s*(\w+)") == "true"
          format_confirmed = field(r"(?m)^-\s*format \(human-confirmed\):\s*(.*)$")
          generated = field(r"(?m)^-\s*generated:\s*(\w+)") == "true"

          opportunities.append(
              {
                  "title": title,
                  "anchor": slugify_heading(title),
                  "why_it_matters": why_it_matters,
                  "sources": sources,
                  "suggested_format": suggested_format,
                  "selected": selected,
                  "format_confirmed": format_confirmed,
                  "generated": generated,
                  "source_file": path,
              }
          )
      return opportunities


  def _flip_generated(path, anchor):
      """Set '- generated: false' to '- generated: true' for exactly the
      opportunity block whose slugified heading matches `anchor`, leaving
      every other block in the file untouched.
      """
      with open(path, "r", encoding="utf-8") as f:
          text = f.read()

      for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
          block = match.group(0)
          heading_line = block.split("\n", 1)[0]
          title = heading_line[len("## Opportunity: "):].strip()
          if slugify_heading(title) == anchor:
              new_block = re.sub(
                  r"(?m)^(-\s*generated:\s*)false(.*)$",
                  r"\1true\2",
                  block,
                  count=1,
              )
              text = text[: match.start()] + new_block + text[match.end():]
              break

      with open(path, "w", encoding="utf-8") as f:
          f.write(text)
  ```

- [ ] **Step 9: Run test, confirm it passes**
  ```bash
  python -m pytest tests/content_automation/test_generate.py -q
  ```
  Expected output: `2 passed`

- [ ] **Step 10: Commit**
  ```bash
  git add src/content_automation/generate.py tests/content_automation/test_generate.py
  git commit -m "$(cat <<'EOF'
  Add opportunity parsing and in-place generated-flag flip for Module 3.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 10: generate_drafts orchestration and OpenAI Agents SDK call

**Files:**
- Modify: `src/content_automation/generate.py` (add `_generate_one`, `_generate_drafts_async`, `generate_drafts`)
- Test: `tests/content_automation/test_generate_drafts.py`

**Interfaces:**
- Consumes: `FORMATS` dict from `generate_content.py` (Module 1, quoted above); `parse_opportunities`/`_flip_generated` from `src/content_automation/generate.py` and `slugify_heading` from `src/content_automation/text_utils.py` (both Task 9); `skills/voice_and_style.md` (Task 2) and `skills/generate_technical_explainer.md` / `skills/generate_sales_asset.md` / `skills/generate_video_script.md` (Tasks 4, 6, 8); `ingest/sources/*.md` (Module 1); `corpus/published/*.md` (optional — empty until Module 4 runs). Uses `agents.Agent` / `agents.Runner.run` (confirmed signature: `Runner.run(starting_agent, input) -> RunResult` with `.final_output`, an async classmethod).
- Produces: `generate_drafts(output_dir="scratch/")` in `src/content_automation/generate.py`, consumed by Task 11's `run_generate`. Writes `scratch/<format>/<date>-<slug>.md` with this exact header — field names `source`, `opportunity`, `format`, `approved`, verbatim:
  ```
  ---
  source: <opp["sources"], copied verbatim — comma-joined if the opportunity draws from more than one file>
  opportunity: <opp["source_file"]>#<opp["anchor"]>
  format: <confirmed_format>
  approved: false
  ---
  ```
  Note: PLAN.md's own header example shows a single-file `source:` case; this task keeps the field name exactly `source` (singular, per PLAN.md) and populates its value verbatim from the opportunity's `sources:` field rather than renaming or splitting it.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/content_automation/test_generate_drafts.py
  import textwrap
  from datetime import date

  import pytest

  import generate_content
  from content_automation import generate as generate_module


  OPPORTUNITY_FIXTURE = textwrap.dedent("""\
      ## Opportunity: Why observability changes how teams ship AI features
      - why it matters: ties directly to the source's point about silent failures
      - sources: ingest/sources/some-post.md
      - suggested format: technical_explainer
      - selected: true
      - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
      - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
      """)


  class _FakeResult:
      def __init__(self, text):
          self.final_output = text


  async def _fake_run(agent, prompt):
      return _FakeResult("## Why it breaks\n\nBody text generated by the fake agent.\n")


  def test_generate_drafts_writes_header_and_flips_flag(tmp_path, monkeypatch):
      monkeypatch.chdir(tmp_path)
      (tmp_path / "corpus" / "opportunities").mkdir(parents=True)
      (tmp_path / "corpus" / "published").mkdir(parents=True)
      (tmp_path / "ingest" / "sources").mkdir(parents=True)
      (tmp_path / "skills").mkdir()

      opp_path = tmp_path / "corpus" / "opportunities" / "2026-07-19-demo.md"
      opp_path.write_text(OPPORTUNITY_FIXTURE)
      (tmp_path / "ingest" / "sources" / "some-post.md").write_text("# Some post\n\nSource body.")
      (tmp_path / "skills" / "voice_and_style.md").write_text("# Voice and style\n\nBe direct.")
      (tmp_path / "skills" / "generate_technical_explainer.md").write_text(
          "# Technical explainer skill\n\nUse problem -> mechanism -> example."
      )

      monkeypatch.setattr(
          generate_content,
          "FORMATS",
          {"technical_explainer": "skills/generate_technical_explainer.md"},
      )
      monkeypatch.setattr(generate_module.Runner, "run", _fake_run)

      written = generate_module.generate_drafts(output_dir="scratch")

      assert len(written) == 1
      today = date.today().isoformat()
      expected_path = f"scratch/technical_explainer/{today}-why-observability-changes-how-teams-ship-ai-features.md"
      assert written[0] == expected_path

      draft_text = (tmp_path / expected_path).read_text()
      assert draft_text.startswith("---\n")
      assert "source: ingest/sources/some-post.md" in draft_text
      assert (
          "opportunity: corpus/opportunities/2026-07-19-demo.md"
          "#why-observability-changes-how-teams-ship-ai-features" in draft_text
      )
      assert "format: technical_explainer" in draft_text
      assert "approved: false" in draft_text
      assert "Body text generated by the fake agent." in draft_text

      updated_opportunity_text = opp_path.read_text()
      assert "- generated: true" in updated_opportunity_text


  def test_generate_drafts_raises_on_unknown_format(tmp_path, monkeypatch):
      monkeypatch.chdir(tmp_path)
      (tmp_path / "corpus" / "opportunities").mkdir(parents=True)
      (tmp_path / "ingest" / "sources").mkdir(parents=True)

      bad_fixture = OPPORTUNITY_FIXTURE.replace(
          "suggested format: technical_explainer", "suggested format: podcast_episode"
      )
      (tmp_path / "corpus" / "opportunities" / "2026-07-19-demo.md").write_text(bad_fixture)
      (tmp_path / "ingest" / "sources" / "some-post.md").write_text("# Some post\n\nSource body.")

      monkeypatch.setattr(
          generate_content,
          "FORMATS",
          {"technical_explainer": "skills/generate_technical_explainer.md"},
      )

      with pytest.raises(ValueError, match="podcast_episode"):
          generate_module.generate_drafts(output_dir="scratch")
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/content_automation/test_generate_drafts.py -q
  ```
  Expected failure: `AttributeError: module 'content_automation.generate' has no attribute 'generate_drafts'`

- [ ] **Step 3: Minimal implementation** — append to `src/content_automation/generate.py` (full resulting file):

  ```python
  # src/content_automation/generate.py
  """Module 3: generate one draft per selected, ungenerated opportunity.

  Reads every file in corpus/opportunities/ (Module 2's output schema),
  resolves each selected opportunity's confirmed output format against the
  FORMATS dict in generate_content.py (Module 1), calls the matching
  skills/generate_*.md skill through the OpenAI Agents SDK, and writes
  scratch/<format>/<date>-<slug>.md. Flips that opportunity's `generated`
  field to true in place once its draft has been written.
  """

  import asyncio
  import glob
  import os
  import re
  from datetime import date

  from agents import Agent, Runner

  from content_automation.text_utils import slugify_heading

  OPPORTUNITIES_GLOB = "corpus/opportunities/*.md"
  VOICE_AND_STYLE_PATH = "skills/voice_and_style.md"
  PUBLISHED_DIR = "corpus/published"

  _OPPORTUNITY_BLOCK_RE = re.compile(r"(?ms)^## Opportunity: .*?(?=^## Opportunity: |\Z)")


  def _strip_comment(value):
      return value.split("<!--")[0].strip()


  def parse_opportunities(path):
      """Parse one corpus/opportunities/<date>-<slug>.md file (Module 2's
      checklist schema) into a list of dicts, one per '## Opportunity:' block.
      """
      with open(path, "r", encoding="utf-8") as f:
          text = f.read()

      opportunities = []
      for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
          block = match.group(0)
          heading_line, _, body = block.partition("\n")
          title = heading_line[len("## Opportunity: "):].strip()

          def field(pattern):
              m = re.search(pattern, body)
              return _strip_comment(m.group(1)) if m else ""

          why_it_matters = field(r"(?m)^-\s*why it matters:\s*(.*)$")
          sources = field(r"(?m)^-\s*sources:\s*(.*)$")
          suggested_format = field(r"(?m)^-\s*suggested format:\s*(.*)$")
          selected = field(r"(?m)^-\s*selected:\s*(\w+)") == "true"
          format_confirmed = field(r"(?m)^-\s*format \(human-confirmed\):\s*(.*)$")
          generated = field(r"(?m)^-\s*generated:\s*(\w+)") == "true"

          opportunities.append(
              {
                  "title": title,
                  "anchor": slugify_heading(title),
                  "why_it_matters": why_it_matters,
                  "sources": sources,
                  "suggested_format": suggested_format,
                  "selected": selected,
                  "format_confirmed": format_confirmed,
                  "generated": generated,
                  "source_file": path,
              }
          )
      return opportunities


  def _flip_generated(path, anchor):
      """Set '- generated: false' to '- generated: true' for exactly the
      opportunity block whose slugified heading matches `anchor`, leaving
      every other block in the file untouched.
      """
      with open(path, "r", encoding="utf-8") as f:
          text = f.read()

      for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
          block = match.group(0)
          heading_line = block.split("\n", 1)[0]
          title = heading_line[len("## Opportunity: "):].strip()
          if slugify_heading(title) == anchor:
              new_block = re.sub(
                  r"(?m)^(-\s*generated:\s*)false(.*)$",
                  r"\1true\2",
                  block,
                  count=1,
              )
              text = text[: match.start()] + new_block + text[match.end():]
              break

      with open(path, "w", encoding="utf-8") as f:
          f.write(text)


  async def _generate_one(opp, confirmed_format, skill_path, output_dir):
      with open(VOICE_AND_STYLE_PATH, "r", encoding="utf-8") as f:
          voice_and_style = f.read()
      with open(skill_path, "r", encoding="utf-8") as f:
          format_skill = f.read()

      source_paths = [s.strip() for s in opp["sources"].split(",") if s.strip()]
      source_blocks = []
      for source_path in source_paths:
          with open(source_path, "r", encoding="utf-8") as f:
              source_blocks.append(f"### {source_path}\n\n{f.read()}")
      sources_block = "\n\n".join(source_blocks)

      published_blocks = []
      if os.path.isdir(PUBLISHED_DIR):
          for pub_path in sorted(glob.glob(os.path.join(PUBLISHED_DIR, "*.md"))):
              with open(pub_path, "r", encoding="utf-8") as f:
                  published_blocks.append(f"### {pub_path}\n\n{f.read()}")
      published_block = (
          "\n\n".join(published_blocks) if published_blocks else "(nothing published yet)"
      )

      instructions = f"{voice_and_style}\n\n---\n\n{format_skill}"
      prompt = (
          f"# Opportunity: {opp['title']}\n\n"
          f"Why it matters: {opp['why_it_matters']}\n\n"
          f"## Source material\n\n{sources_block}\n\n"
          f"## Previously published pieces (voice/consistency reference)\n\n{published_block}\n\n"
          "Write the body of the draft now, following the format skill's structure "
          "exactly. Do not include the '---' YAML frontmatter header — that is "
          "added separately by the caller."
      )

      agent = Agent(name=f"generate-{confirmed_format}", instructions=instructions)
      result = await Runner.run(agent, prompt)
      body = result.final_output.strip()

      slug = slugify_heading(opp["title"])
      today = date.today().isoformat()
      format_dir = os.path.join(output_dir, confirmed_format)
      os.makedirs(format_dir, exist_ok=True)
      draft_path = os.path.join(format_dir, f"{today}-{slug}.md")

      opportunity_field = f"{opp['source_file']}#{opp['anchor']}"
      header = (
          "---\n"
          f"source: {opp['sources']}\n"
          f"opportunity: {opportunity_field}\n"
          f"format: {confirmed_format}\n"
          "approved: false\n"
          "---\n\n"
      )

      with open(draft_path, "w", encoding="utf-8") as f:
          f.write(header + body + "\n")

      return draft_path


  async def _generate_drafts_async(output_dir):
      from generate_content import FORMATS  # Module 1's single source of truth

      written = []
      for opp_path in sorted(glob.glob(OPPORTUNITIES_GLOB)):
          for opp in parse_opportunities(opp_path):
              if not opp["selected"] or opp["generated"]:
                  continue

              confirmed_format = opp["format_confirmed"] or opp["suggested_format"]
              if confirmed_format not in FORMATS:
                  raise ValueError(
                      f"Unknown format {confirmed_format!r} for opportunity "
                      f"{opp['title']!r} in {opp_path}. Valid formats: "
                      f"{sorted(FORMATS)}"
                  )

              skill_path = FORMATS[confirmed_format]
              draft_path = await _generate_one(opp, confirmed_format, skill_path, output_dir)
              _flip_generated(opp_path, opp["anchor"])
              written.append(draft_path)

      return written


  def generate_drafts(output_dir="scratch/"):
      """Scan corpus/opportunities/ for selected, ungenerated opportunities and
      write one scratch/<format>/<date>-<slug>.md draft per entry (Module 3's
      entry point, called by generate_content.py's `generate` subcommand).
      """
      return asyncio.run(_generate_drafts_async(output_dir))
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/content_automation/test_generate_drafts.py -q
  ```
  Expected output: `2 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add src/content_automation/generate.py tests/content_automation/test_generate_drafts.py
  git commit -m "$(cat <<'EOF'
  Add generate_drafts orchestration: resolves confirmed format, calls the OpenAI Agents SDK, writes scratch drafts.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 11: Wire the generate subcommand in generate_content.py

**Files:**
- Modify: `generate_content.py` (already created and merged by Module 1; replace only the body of the existing `run_generate(args: argparse.Namespace) -> int` handler — currently `print("not yet implemented (Module 3)"); return 1` — with a real implementation. The signature, the `func=run_generate` wiring on the `generate` subparser, and `main()`'s `args.func(args)` dispatch are untouched — this task never renames `run_generate`, never introduces a `cmd_generate` function, and never replaces func-based dispatch with `if/elif` branches. The existing `generate` subparser already registers `--output` with default `"scratch/"` per PLAN.md's CLI table; this task does not touch subparser registration. `FORMATS` is already available as a module-level attribute on `generate_content` per Module 1 — this task does not add its own import of `FORMATS`, since `run_generate` never references it directly (only `generate_drafts`, inside `content_automation/generate.py`, resolves against `FORMATS`).)
- Test: `tests/test_cli_generate.py`

**Interfaces:**
- Consumes: `generate_content.py`'s existing `run_generate` stub and `generate` argparse subparser (Module 1); `generate_drafts` from `src/content_automation/generate.py` (Task 10); `content_automation.tracing.flush` (Module 0, already exists — `configure_tracing()` was already called once at process start by `generate_content.py`'s `main()`, per the Global Constraints note; this task must not call `configure_tracing()` again, only `flush()` after generation so traces are sent before the process exits).
- Produces: `generate_content.py`'s `generate` subcommand now writes real drafts — consumed by end users running `python generate_content.py generate` and, downstream, by Module 4's `publish` command reading `scratch/`.

- [ ] **Step 1: Write the failing test**

  ```python
  # tests/test_cli_generate.py
  import argparse

  import generate_content
  from content_automation import generate as generate_module
  from content_automation import tracing as tracing_module


  def test_run_generate_prints_written_paths(monkeypatch, capsys):
      monkeypatch.setattr(
          generate_module,
          "generate_drafts",
          lambda output_dir: [f"{output_dir}/technical_explainer/2026-07-19-demo.md"],
      )
      monkeypatch.setattr(tracing_module, "flush", lambda: None)

      args = argparse.Namespace(output="scratch")
      result = generate_content.run_generate(args)

      captured = capsys.readouterr()
      assert captured.out.strip() == "scratch/technical_explainer/2026-07-19-demo.md"
      assert result == 0


  def test_run_generate_prints_message_when_nothing_selected(monkeypatch, capsys):
      monkeypatch.setattr(generate_module, "generate_drafts", lambda output_dir: [])
      monkeypatch.setattr(tracing_module, "flush", lambda: None)

      args = argparse.Namespace(output="scratch")
      result = generate_content.run_generate(args)

      captured = capsys.readouterr()
      assert "No selected, ungenerated opportunities found." in captured.out
      assert result == 0
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python -m pytest tests/test_cli_generate.py -q
  ```
  Expected failure: `assert 1 == 0` (the Module 1 stub's `return 1`, since `run_generate`'s body hasn't been replaced yet)

- [ ] **Step 3: Minimal implementation** — replace `run_generate`'s body in `generate_content.py` (signature unchanged):

  ```python
  def run_generate(args: argparse.Namespace) -> int:
      from content_automation.generate import generate_drafts
      from content_automation.tracing import flush

      written = generate_drafts(output_dir=args.output)
      flush()
      if not written:
          print("No selected, ungenerated opportunities found.")
          return 0
      for path in written:
          print(path)
      return 0
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python -m pytest tests/test_cli_generate.py -q
  ```
  Expected output: `2 passed`

- [ ] **Step 5: Commit**
  ```bash
  git add generate_content.py tests/test_cli_generate.py
  git commit -m "$(cat <<'EOF'
  Wire the generate subcommand to generate_drafts, replacing Module 1's not-yet-implemented run_generate stub.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```

---

### Task 12: Exit criteria verification

Real end-to-end run: re-ingest the six locked-in demo sources for real (Module 1 + Module 2's already-merged `ingest` command), hand-select opportunities to guarantee all three formats are covered, generate for real against the real OpenAI API, run a supplementary same-opportunity/three-format check matching docs/PLAN.md's literal verification method, and confirm real traces landed in Arize AX.

- [ ] **Step 1: Re-run ingest against the locked-in demo sources**

  ```bash
  cd /Users/sakshi/Documents/arize-ai

  python generate_content.py ingest \
    --source https://www.anthropic.com/engineering/multi-agent-research-system \
    --source https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/ \
    --source https://arize.com/blog/common-ai-agent-failures/ \
    --source https://blog.langchain.com/on-agent-frameworks-and-agent-observability/ \
    --source https://arize-ai.github.io/openinference/spec/ \
    --source https://opentelemetry.io/docs/specs/semconv/ \
    --num-opportunities 5

  OPPS_FILE=$(ls -t corpus/opportunities/*.md | head -1)
  echo "$OPPS_FILE"
  cat "$OPPS_FILE"
  ```
  Expected: exits 0; `$OPPS_FILE` is a new path like `corpus/opportunities/2026-07-19-observability-and-tracing-for-ai-agents.md`; `cat` shows 3-5 `## Opportunity:` blocks, each with a `suggested format:` of `technical_explainer`, `sales_asset`, or `video_script`.

- [ ] **Step 2: Hand-edit the opportunities file to guarantee all three formats are selected**

  ```bash
  python3 - <<'PY'
  import re
  import glob

  path = sorted(glob.glob("corpus/opportunities/*.md"))[-1]
  text = open(path, encoding="utf-8").read()

  pattern = re.compile(r"(?ms)^## Opportunity: .*?(?=^## Opportunity: |\Z)")
  matches = list(pattern.finditer(text))
  formats_needed = ["technical_explainer", "sales_asset", "video_script"]

  for i in reversed(range(len(matches))):
      m = matches[i]
      block = m.group(0)
      block = re.sub(r"(?m)^-\s*selected:\s*false", "- selected: true", block, count=1)
      if i < len(formats_needed):
          block = re.sub(
              r"(?m)^(-\s*format \(human-confirmed\):\s*).*$",
              r"\1" + formats_needed[i],
              block,
              count=1,
          )
      text = text[: m.start()] + block + text[m.end():]

  open(path, "w", encoding="utf-8").write(text)
  print(f"{path}: selected {min(len(matches), len(formats_needed))} opportunities, "
        f"confirmed formats {formats_needed[:len(matches)]}")
  PY

  cat "$OPPS_FILE"
  ```
  Expected: prints e.g. `corpus/opportunities/2026-07-19-....md: selected 3 opportunities, confirmed formats ['technical_explainer', 'sales_asset', 'video_script']`; `cat` now shows `selected: true` and a non-blank `format (human-confirmed):` on the first three opportunities.

- [ ] **Step 3: Run generate for real (real OpenAI API call)**

  ```bash
  python generate_content.py generate --output scratch/
  ```
  Expected: prints one path per selected opportunity, e.g.:
  ```
  scratch/technical_explainer/2026-07-19-<slug>.md
  scratch/sales_asset/2026-07-19-<slug>.md
  scratch/video_script/2026-07-19-<slug>.md
  ```

- [ ] **Step 4: Show the three real generated draft files' content and confirm structure**

  ```bash
  for f in scratch/technical_explainer/2026-07-19-*.md scratch/sales_asset/2026-07-19-*.md scratch/video_script/2026-07-19-*.md; do
    echo "=== $f ==="
    cat "$f"
    echo
  done

  grep -l "^## How it actually works" scratch/technical_explainer/2026-07-19-*.md
  grep -l "^## The ask" scratch/sales_asset/2026-07-19-*.md
  grep -l "\*\*Voiceover:\*\*" scratch/video_script/2026-07-19-*.md
  ```
  Expected: each `cat` shows a `---` frontmatter header with `source:`, `opportunity:`, `format:`, `approved: false`, followed by real generated body text following that format's required structure; each `grep -l` prints the matching file path (confirming the structural requirement from that format's skill is present).

- [ ] **Step 5: Supplementary check — same opportunity, all three formats, read side by side**

  Steps 1-4 covered three *different* opportunities, one format each — good pipeline
  coverage, but it does not exercise docs/PLAN.md's Module 3 "How to verify it"
  method: *"Generate one piece per format from the same opportunity and read them
  side by side — do they sound consistent, and does each one actually follow its
  format's structure?"* This step does exactly that: it takes ONE single real
  opportunity entry from `$OPPS_FILE` and calls `_generate_one` — the
  per-opportunity single-draft generation function — three times directly,
  overriding the format argument each call, deliberately bypassing the normal
  one-opportunity-one-format pipeline scan (`generate_drafts`/`_generate_drafts_async`)
  solely for this verification. It does not touch any `generated:` flag, since it
  never goes through `_generate_drafts_async`.

  ```bash
  python3 - <<'PY'
  import asyncio
  import glob

  from content_automation.generate import parse_opportunities, _generate_one
  from generate_content import FORMATS

  path = sorted(glob.glob("corpus/opportunities/*.md"))[-1]
  opp = parse_opportunities(path)[0]  # one single real opportunity, reused below


  async def main():
      paths = []
      for fmt in ["technical_explainer", "sales_asset", "video_script"]:
          draft_path = await _generate_one(
              opp, fmt, FORMATS[fmt], "scratch/voice_consistency_check"
          )
          paths.append(draft_path)
      return paths


  written = asyncio.run(main())
  print(f"Opportunity used for all three: {opp['title']!r}")
  for p in written:
      print(p)
  PY
  ```
  Expected: prints the shared opportunity title, then three paths, one per format,
  e.g.:
  ```
  Opportunity used for all three: 'Why observability changes how teams ship AI features'
  scratch/voice_consistency_check/technical_explainer/2026-07-19-<slug>.md
  scratch/voice_consistency_check/sales_asset/2026-07-19-<slug>.md
  scratch/voice_consistency_check/video_script/2026-07-19-<slug>.md
  ```

  Now read all three side by side:

  ```bash
  for f in scratch/voice_consistency_check/technical_explainer/*.md \
           scratch/voice_consistency_check/sales_asset/*.md \
           scratch/voice_consistency_check/video_script/*.md; do
    echo "=== $f ==="
    cat "$f"
    echo
  done

  grep -l "^## How it actually works" scratch/voice_consistency_check/technical_explainer/*.md
  grep -l "^## The ask" scratch/voice_consistency_check/sales_asset/*.md
  grep -l "\*\*Voiceover:\*\*" scratch/voice_consistency_check/video_script/*.md
  ```
  Expected: each `grep -l` prints its file's path (confirming that format's required
  structure is present even when all three are generated from the identical
  opportunity and source material). Reading the three `cat` outputs side by side,
  confirm by eye: (a) voice consistency — same tone, same terminology, no unearned
  superlatives, recognizably the same writer across all three, per
  `skills/voice_and_style.md`; and (b) structural correctness — each draft follows
  its own format skill's required section structure exactly, not a blend of two
  formats.

- [ ] **Step 6: Confirm the generated flags flipped**

  ```bash
  grep -c "generated: true" "$OPPS_FILE"
  ```
  Expected: `3` (or however many opportunities were selected in Step 2) — unaffected
  by Step 5's supplementary check, which never flips a `generated:` flag.

- [ ] **Step 7: Confirm real traces landed in Arize AX**

  ```bash
  SSL_CERT_FILE=/etc/ssl/cert.pem ax projects list --name content-marketing-automation

  SSL_CERT_FILE=/etc/ssl/cert.pem ax spans export content-marketing-automation --days 1 --limit 20 --stdout
  ```
  Expected: `ax projects list` shows the `content-marketing-automation` project in its table. `ax spans export ... --stdout` prints JSON containing spans from this run, including at least 3 agent-run spans whose name/attributes reference `generate-technical_explainer`, `generate-sales_asset`, and `generate-video_script` (the `Agent(name=...)` values set in `_generate_one`), timestamped within the last hour. Since `configure_tracing()` is called inside `_generate_one` itself (not only at a higher orchestration layer), Step 5's supplementary check — which calls `_generate_one` directly — is traced too and its spans are included here as well.

- [ ] **Step 8: Commit the demo run's artifacts**
  ```bash
  git add ingest/sources ingest/batches corpus/opportunities scratch
  git commit -m "$(cat <<'EOF'
  Record a real end-to-end Module 3 run: ingest, opportunity selection, generated drafts for all three formats, and a same-opportunity three-format voice-consistency check.

  Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
  EOF
  )"
  ```