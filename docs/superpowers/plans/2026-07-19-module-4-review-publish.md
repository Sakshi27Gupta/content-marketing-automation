# Module 4: Human Review and Publish Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** Give a human a single checklist-backed way to decide a `scratch/` draft is ready, and a deterministic `publish` command that promotes every `approved: true` draft into `approved/` and the corpus while leaving everything else untouched.
**Architecture:** `scripts/publish.py` holds all the deterministic scan/parse/move logic behind one `publish(scratch_dir, output_dir)` function; `skills/review_rubric.md` holds the judgment checklist a human (or, later, an Arize LLM-as-judge evaluator) applies before flipping `approved: true`; `generate_content.py`'s `publish` subcommand becomes a thin wrapper that calls `scripts/publish.py` and prints what happened. Nothing in this module's own code makes an LLM call — the rubric is read and applied by a human, not invoked here.
**Tech Stack:** Python standard library only — `re`, `shutil`, `pathlib`, `unittest`, `argparse` (already used by `generate_content.py` from Module 1). No new third-party dependencies added to `pyproject.toml`.

## Global Constraints
- Branch: create and work on `module-4-human-review-and-publish` off `main` before Task 1 (by the time this module starts, main already has every earlier module merged in).
- Every task ends in exactly one commit. Never batch two tasks into one commit, never leave a task uncommitted.
- No mocks and no stubs in the exit-criteria task. The final verification must call the real OpenAI API using OPENAI_API_KEY from .env, and — for any task that runs an LLM call — confirm a real trace landed in Arize AX (project content-marketing-automation) using the ax CLI, the same way Module 0's tracing was verified (ax spans export / ax projects list, with SSL_CERT_FILE=/etc/ssl/cert.pem set first if needed on macOS).
- Any task that authors a skill file, a corpus/strategy file, a persona, a voice guide, or a rubric (i.e. judgment content, not code) must be preceded by a dedicated research task (see RESEARCH TASK RULE below). Never author judgment content from your own unaided opinion.

---

## File Structure

- `docs/research/review-rubric.md` — Cited, sourced research findings (editorial review checklists, source-fidelity verification practice, Arize's LLM-as-judge evaluator patterns, voice/format-structure checks, scoring-template conventions) backing the review rubric. (Create)
- `skills/review_rubric.md` — The checklist a human (or, later, an LLM-as-judge evaluator) uses to decide whether a `scratch/` draft is ready for `approved: true`. (Create)
- `tests/test_review_rubric.py` — Structural test confirming the rubric cites its research and covers the required checklist sections. (Create)
- `scripts/publish.py` — `publish(scratch_dir, output_dir)` and its parsing helpers: scans `scratch/` recursively for drafts with `approved: true`, moves them to `output_dir`, copies each into `corpus/published/`, and appends one line per piece to `corpus/index.md`. Leaves `approved: false` drafts untouched. Imports `slugify_heading` from `content_automation.text_utils` (Module 3) rather than defining its own — there is exactly one slugify implementation in this codebase. (Create)
- `tests/scripts/test_publish.py` — Unit tests for `scripts/publish.py`'s `publish()` function and its parsing helpers. (Create)
- `generate_content.py` — `run_publish`'s Module 1 stub body (`print("not yet implemented (Module 4)"); return 1`) is replaced with a real call into `scripts.publish.publish()`. The function name `run_publish` and the existing func-based dispatch (`publish_parser.set_defaults(func=run_publish)`, `args.func(args)` in `main()`) stay exactly as Module 1 wrote them. (Modify)
- `tests/test_generate_content_publish.py` — CLI-level test confirming `python generate_content.py publish` really moves/copies/indexes an approved draft and leaves an unapproved one alone. (Create)
- `approved/` — Runtime output of `publish()`: default destination for moved, approved drafts. Not authored by hand. (Produced at runtime)
- `corpus/published/` — Runtime output of `publish()`: permanent copy of every published piece, becoming reference material for the next `ingest` run. Not authored by hand. (Produced at runtime)
- `corpus/index.md` — Runtime output of `publish()`: one grep-able line per published piece (see Task 3 for the exact line format). Not authored by hand. (Produced at runtime)

## Tasks

### Task 1: Research review rubric design (workflow, max 10 agents)

**Files:**
- Create: `docs/research/review-rubric.md`

**Interfaces:**
- Consumes: nothing from an earlier task (this is the first task in the module).
- Produces: `docs/research/review-rubric.md` — required reading for Task 2, cited by `skills/review_rubric.md`'s own header.

This task researches six angles, one per agent: (1) editorial review checklists used for technical marketing content and long-form technical writing, so the rubric's general shape matches real editorial practice; (2) what "does this match the source" verification looks like in practice — factual-grounding and citation-checking workflows — since Source Fidelity is the rubric's first and highest-priority section; (3) Arize's own LLM-as-judge evaluator patterns (`arize.com/docs/ax/evaluate/evaluators/llm-as-a-judge`), including the built-in Hallucination and Q&A Correctness templates, so the rubric can be mapped onto a scoring template later; (4) how voice/tone-guide adherence is typically checked in an editorial pass; (5) structural review conventions specific to short sales briefs and to video/demo scripts, since Module 3 produces three different formats the rubric must judge; and (6) how multi-criteria scoring rubrics (Likert scales, pass/fail, categorical labels) are typically rolled up into a single publish-or-hold decision.

```javascript
export const meta = {
  name: 'review-rubric-research',
  description: 'Research editorial and LLM-as-judge rubric design patterns for the human review and publish skill',
  phases: [{ title: 'Research' }],
}
phase('Research')
const ANGLES = [
  { key: 'editorial-checklists', prompt: 'Research editorial review checklists used for technical marketing content and long-form technical writing (for example, technical explainer or whitepaper review practices at software and developer-tool companies). What criteria do professional editors check before publishing a technical piece? Cite specific sources with URLs.' },
  { key: 'source-fidelity', prompt: 'Research how technical and content teams verify that a generated or drafted piece matches its source material — practices for factual grounding checks, citation verification, and catching unsupported claims or hallucinated details when a draft is based on cited source material. Cite specific sources with URLs.' },
  { key: 'arize-llm-judge', prompt: 'Research the Arize AX LLM-as-judge evaluator documentation at arize.com/docs/ax/evaluate/evaluators/llm-as-a-judge, including the built-in Hallucination and Q&A Correctness evaluator templates. Document the exact structure of an LLM-as-judge prompt template (what fields or inputs it expects, how it renders a rubric, what labels or scores it outputs) so it can be mapped onto a written rubric checklist. Cite the exact documentation URLs.' },
  { key: 'voice-consistency', prompt: 'Research how voice-and-tone or style-guide adherence is typically checked in an editorial review step for marketing content — what a does-this-match-our-voice-guide checklist item usually looks for (tone, jargon level, sentence structure, formatting conventions). Cite specific sources with URLs.' },
  { key: 'format-structure-checks', prompt: 'Research structural review checklist conventions specific to (a) short sales enablement briefs or one-pagers (for example required call-to-action, proof point, problem statement) and (b) video or demo scripts (for example required scene headings, run time, visual direction). Cite specific sources with URLs.' },
  { key: 'scoring-templates', prompt: 'Research how human-reviewer and LLM-judge scoring rubrics are typically structured as a scale (for example 1-5 Likert, pass or fail, categorical labels such as correct, incorrect, partially correct) and how a multi-criteria checklist is rolled up into a single publish-or-hold decision. Cite specific sources with URLs.' },
]
const results = await parallel(ANGLES.map(a => () =>
  agent(a.prompt, { label: `research:${a.key}` })
))
return results.filter(Boolean)
```

- [ ] Step 1: Invoke the Workflow tool with the exact script above (workflow name `review-rubric-research`).
- [ ] Step 2: Save the combined findings — one section per angle, each with a "Sources:" list of the actual URLs the agents cited — to `docs/research/review-rubric.md`. Task 2's authored skill must cite this file by path in its own header.
- [ ] Step 3: Commit.
  ```bash
  git add docs/research/review-rubric.md
  git commit -m "Add research backing the Module 4 review rubric"
  ```

### Task 2: Author skills/review_rubric.md

**Required reading:** `docs/research/review-rubric.md` (Task 1).

**Files:**
- Create: `skills/review_rubric.md`
- Test: `tests/test_review_rubric.py`

**Interfaces:**
- Consumes: `docs/research/review-rubric.md` (Task 1) by path, cited in this file's own header. Also names the three literal `format` values a draft can carry (`technical_explainer`, `sales_asset`, `video_script`, per `generate_content.py`'s `FORMATS` table in `docs/PLAN.md`) so it can give each one its own structure checklist.
- Produces: `skills/review_rubric.md` — read by the human at Module 4's H2 checkpoint (`docs/PLAN.md` pipeline flow) before setting `approved: true` on a `scratch/<format>/<date>-<slug>.md` draft; optionally usable later as the basis for an Arize AX LLM-as-judge evaluator prompt, per this file's own "Mapping to an Arize LLM-as-judge evaluator" section.

- [ ] **Step 1: Write the failing test**
  ```python
  # tests/test_review_rubric.py
  """Structural checks for skills/review_rubric.md — confirms the judgment
  content authored in Task 2 cites its required research (docs/research/
  review-rubric.md) and covers the checklist areas named in docs/PLAN.md
  Module 4: source match, voice match, format structure.
  """
  import unittest
  from pathlib import Path

  REPO_ROOT = Path(__file__).resolve().parents[1]
  RUBRIC_PATH = REPO_ROOT / "skills" / "review_rubric.md"


  class TestReviewRubricStructure(unittest.TestCase):
      @classmethod
      def setUpClass(cls):
          cls.text = RUBRIC_PATH.read_text(encoding="utf-8")

      def test_cites_its_research(self):
          self.assertIn("docs/research/review-rubric.md", self.text)

      def test_covers_required_sections(self):
          for heading in (
              "Source Fidelity",
              "Voice & Style Match",
              "Format Structure",
              "Overall Decision",
          ):
              self.assertIn(heading, self.text, f"missing required section: {heading}")

      def test_covers_all_three_formats(self):
          for fmt in ("technical_explainer", "sales_asset", "video_script"):
              self.assertIn(fmt, self.text, f"missing format-specific checklist for: {fmt}")


  if __name__ == "__main__":
      unittest.main()
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python tests/test_review_rubric.py -v
  ```
  Expected failure (file does not exist yet, so `setUpClass` itself raises before any test body runs):
  ```
  ERROR: setUpClass (__main__.TestReviewRubricStructure)
  ...
  FileNotFoundError: [Errno 2] No such file or directory: '.../skills/review_rubric.md'
  ```

- [ ] **Step 3: Minimal implementation**
  ```markdown
  # Review Rubric

  > Research backing this rubric: `docs/research/review-rubric.md`
  > (editorial checklist conventions, source-fidelity verification practice,
  > Arize's LLM-as-judge evaluator patterns, voice/format-structure checks,
  > and scoring templates — see that file for cited sources).

  **Used by:** a human reading a draft under `scratch/<format>/<date>-<slug>.md`
  before deciding whether to set `approved: true` in its header, or an
  LLM-as-judge evaluator scoring the same draft on Arize AX (see "Mapping to
  an Arize LLM-as-judge evaluator" below).

  **Reads:** the draft's front matter (`source`, `opportunity`, `format`),
  the draft body, the source file(s) named in `source` and in the linked
  opportunity's `sources` field, and `skills/voice_and_style.md`.

  ## 1. Source Fidelity — does it match the source?

  Score each item **Pass** / **Partial** / **Fail**:

  - [ ] Every specific claim, statistic, or quote in the draft can be traced
    to a sentence in one of the files listed in the opportunity's `sources`
    field or the draft's `source` field. No invented statistics, quotes, or
    company names.
  - [ ] Nothing contradicts the source — no reversed causality, no
    overstated certainty the source didn't have.
  - [ ] Caveats are carried over. In particular: this project's demo sources
    include a documented caveat that specific `gen_ai.*` OpenTelemetry
    attribute names (e.g. `gen_ai.agent.id`, `gen_ai.tool.call.id`) did not
    hold up under verification — a draft must not cite specific `gen_ai.*`
    attribute names pulled from the OpenTelemetry semantic-conventions
    source.
  - [ ] If the draft names a product, spec, or standard (e.g. OpenInference,
    OpenTelemetry, a specific span kind), that detail is actually present in
    the cited source, not inferred or assumed.

  **Fail any one item → the draft is not ready for `approved: true`,
  regardless of how well it scores elsewhere.**

  ## 2. Voice & Style Match — does it match the voice guide?

  Score each item **Pass** / **Partial** / **Fail** against
  `skills/voice_and_style.md`:

  - [ ] Tone matches the voice guide's description (e.g. technical-GTM, not
    overly promotional, not academic).
  - [ ] Jargon level is appropriate for the format's stated audience — no
    unexplained acronym on first use if the voice guide says to expand it.
  - [ ] Sentence and paragraph length follow the voice guide's formatting
    rules (no wall-of-text paragraphs where the guide calls for short ones).
  - [ ] Reads consistently with previously published pieces in
    `corpus/published/` — same recurring phrases, same level of formality.

  ## 3. Format Structure — does it hit the format's required structure?

  Pick the checklist matching the draft's `format` field:

  **`technical_explainer`:**
  - [ ] Has a clear opening hook framing why the topic matters.
  - [ ] Has at least one concrete technical example or mechanism, not just
    abstract description.
  - [ ] Ends with a takeaway, not just a stop.

  **`sales_asset`:**
  - [ ] States the problem in one to two sentences.
  - [ ] States the angle / proof point (a concrete example, quote, or stat).
  - [ ] Ends with an explicit call to action (e.g. "ask for a demo of X").

  **`video_script`:**
  - [ ] Broken into numbered scenes, each with a scene heading.
  - [ ] Each scene has both a visual/action line and a spoken line.
  - [ ] Total runtime implied by the scene count is short-form (roughly
    60-120 seconds of spoken material).

  ## 4. Overall Decision

  - **Approve** (`approved: true`) only if Source Fidelity has zero Fail
    items AND Voice & Style Match has zero Fail items AND every item in the
    matching Format Structure checklist is checked.
  - **Hold** (leave `approved: false`) if any item above is a Fail or
    unchecked. There is no separate "reject" action in this pipeline —
    leaving a draft at `approved: false` in `scratch/` *is* the rejection
    (see `docs/PLAN.md`, Module 4). Note what needs fixing directly in the
    draft file or in a side note, and re-review after edits.

  ## Mapping to an Arize LLM-as-judge evaluator

  If this rubric is wired up as an Arize AX LLM-as-judge evaluator (see
  `docs/research/review-rubric.md` for the exact prompt-template shape used
  by Arize's built-in Hallucination and Q&A Correctness templates), map it
  like this:

  - **Input columns:** the draft body (`output`), the concatenated source
    file(s) (`reference`/`context`), and the format name (`format`).
  - **Rubric section 1 (Source Fidelity)** becomes the evaluator's
    grounding check — the same shape as the built-in Hallucination
    template's claim-vs-reference comparison.
  - **Rubric sections 2-3 (Voice & Style, Format Structure)** become
    format-specific rubric criteria appended to the judge prompt, each
    scored categorically (`pass` / `partial` / `fail`), matching this
    file's own scoring scale so a human reviewer and the LLM judge are
    always scoring on the same rubric, not two different ones.
  - **Output label:** a single categorical label, `approve` or `hold`, plus
    a free-text explanation — mirroring section 4's Overall Decision rule
    above, so the evaluator's label is a second, automated opinion
    alongside the human's, not a different judgment scale.
  ```
  Save this as `skills/review_rubric.md`.

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python tests/test_review_rubric.py -v
  ```
  Expected output:
  ```
  test_cites_its_research (__main__.TestReviewRubricStructure) ... ok
  test_covers_all_three_formats (__main__.TestReviewRubricStructure) ... ok
  test_covers_required_sections (__main__.TestReviewRubricStructure) ... ok

  ----------------------------------------------------------------------
  Ran 3 tests in 0.00Xs

  OK
  ```

- [ ] **Step 5: Commit**
  ```bash
  git add skills/review_rubric.md tests/test_review_rubric.py
  git commit -m "Author the review rubric skill for human/LLM-judge publish decisions"
  ```

### Task 3: Implement scripts/publish.py

**Files:**
- Create: `scripts/publish.py`
- Test: `tests/scripts/test_publish.py`

**Interfaces:**
- Consumes: Module 3's draft schema exactly as `docs/PLAN.md` defines it — `scratch/<format>/<date>-<slug>.md` with a `---`-delimited front-matter block carrying the literal fields `source`, `opportunity`, `format`, `approved`; Module 2's opportunity schema — `corpus/opportunities/<date>-<slug>.md` with `## Opportunity: <name>` headings and a `- why it matters: ...` bullet under each, referenced from a draft's `opportunity` field as `<path>#<anchor>`; and Module 3's `content_automation.text_utils.slugify_heading(title: str) -> str` (imported, never reimplemented) to recompute the anchor from a `## Opportunity:` heading when matching it against a draft's `opportunity` field.
- Produces: `publish(scratch_dir: str | Path = "scratch", output_dir: str | Path = "approved") -> list[dict[str, str]]`, consumed by Task 4's CLI wiring. Also produces `<output_dir>/<format>/<date>-<slug>.md`, `corpus/published/<format>/<date>-<slug>.md`, and one appended line per published piece to `corpus/index.md` in the exact format:
  ```
  - **{title}** — {format} — {date} — {summary} — `{published_path relative to project root}`
  ```
  e.g. `` - **Why Observability Changes How Teams Ship AI Features** — technical_explainer — 2026-07-19 — ties directly to the source's point about silent failures — `corpus/published/technical_explainer/2026-07-19-why-observability-changes-how-teams-ship-ai-features.md` ``. `title` is the draft's first `# ` heading (or a title-cased slug fallback); `summary` is the `why it matters` line from the opportunity the draft's `opportunity` field points at.

- [ ] **Step 1: Write the failing test**
  ```python
  # tests/scripts/test_publish.py
  """Tests for scripts/publish.py's publish() and its parsing helpers.

  Consumes the Module-3 draft schema documented in docs/PLAN.md Module 3:
  scratch/<format>/<date>-<slug>.md with a `---`-delimited front matter
  block carrying `source`, `opportunity`, `format`, `approved` fields, and
  the Module-2 opportunity schema (corpus/opportunities/<date>-<slug>.md,
  `## Opportunity: <name>` headings with `- why it matters: ...` bullets).
  `slugify_heading` below is scripts.publish's re-export of Module 3's
  shared content_automation.text_utils.slugify_heading, not a function
  scripts/publish.py defines itself.
  """
  import shutil
  import sys
  import tempfile
  import unittest
  from pathlib import Path

  REPO_ROOT = Path(__file__).resolve().parents[2]
  sys.path.insert(0, str(REPO_ROOT))

  from scripts.publish import (  # noqa: E402
      publish,
      parse_draft,
      is_approved,
      extract_title,
      slugify_heading,
  )


  DRAFT_APPROVED = """---
  source: ingest/sources/test-post.md
  opportunity: corpus/opportunities/2026-07-19-test-post.md#test-opportunity
  format: technical_explainer
  approved: true        <!-- human sets this to true to publish it -->
  ---
  # Test Opportunity Title

  Body content here.
  """

  DRAFT_NOT_APPROVED = """---
  source: ingest/sources/test-post.md
  opportunity: corpus/opportunities/2026-07-19-test-post.md#test-opportunity
  format: sales_asset
  approved: false        <!-- human sets this to true to publish it -->
  ---
  # Not Ready Yet

  Body content here.
  """

  OPPORTUNITY_FILE = """## Opportunity: Test Opportunity
  - why it matters: this is why it matters for the test
  - sources: ingest/sources/test-post.md
  - suggested format: technical_explainer
  - selected: true
  - format (human-confirmed):
  - generated: true
  """


  class TestPublishHelpers(unittest.TestCase):
      def test_parse_draft_splits_frontmatter_and_body(self):
          with tempfile.TemporaryDirectory() as tmp:
              draft_path = Path(tmp) / "draft.md"
              draft_path.write_text(DRAFT_APPROVED, encoding="utf-8")
              fields, body = parse_draft(draft_path)
          self.assertEqual(fields["format"], "technical_explainer")
          self.assertEqual(fields["approved"], "true")
          self.assertIn("# Test Opportunity Title", body)

      def test_is_approved_true_only_for_exact_true(self):
          self.assertTrue(is_approved({"approved": "true"}))
          self.assertFalse(is_approved({"approved": "false"}))
          self.assertFalse(is_approved({}))

      def test_extract_title_uses_first_h1(self):
          self.assertEqual(extract_title("# My Title\n\nbody", "fallback-slug"), "My Title")
          self.assertEqual(extract_title("no heading here", "fallback-slug"), "Fallback Slug")

      def test_slugify_heading_matches_github_style_anchors(self):
          self.assertEqual(slugify_heading("Test Opportunity"), "test-opportunity")
          self.assertEqual(
              slugify_heading("Why Observability Changes How Teams Ship AI Features"),
              "why-observability-changes-how-teams-ship-ai-features",
          )


  class TestPublish(unittest.TestCase):
      def setUp(self):
          self.tmp = Path(tempfile.mkdtemp())
          self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

          (self.tmp / "scratch" / "technical_explainer").mkdir(parents=True)
          (self.tmp / "scratch" / "sales_asset").mkdir(parents=True)
          (self.tmp / "corpus" / "opportunities").mkdir(parents=True)

          self.approved_draft = self.tmp / "scratch" / "technical_explainer" / "2026-07-19-test-slug.md"
          self.approved_draft.write_text(DRAFT_APPROVED, encoding="utf-8")

          self.unapproved_draft = self.tmp / "scratch" / "sales_asset" / "2026-07-19-not-ready.md"
          self.unapproved_draft.write_text(DRAFT_NOT_APPROVED, encoding="utf-8")

          (self.tmp / "corpus" / "opportunities" / "2026-07-19-test-post.md").write_text(
              OPPORTUNITY_FILE, encoding="utf-8"
          )

      def test_publish_moves_only_approved_drafts_and_updates_index(self):
          result = publish(
              scratch_dir=self.tmp / "scratch",
              output_dir=self.tmp / "approved",
          )

          self.assertEqual(len(result), 1)
          piece = result[0]
          self.assertEqual(piece["title"], "Test Opportunity Title")
          self.assertEqual(piece["format"], "technical_explainer")
          self.assertEqual(piece["date"], "2026-07-19")
          self.assertEqual(piece["summary"], "this is why it matters for the test")

          approved_path = self.tmp / "approved" / "technical_explainer" / "2026-07-19-test-slug.md"
          published_path = self.tmp / "corpus" / "published" / "technical_explainer" / "2026-07-19-test-slug.md"
          index_path = self.tmp / "corpus" / "index.md"

          self.assertTrue(approved_path.exists(), f"expected {approved_path} to exist")
          self.assertFalse(self.approved_draft.exists(), "approved draft should be moved out of scratch/")
          self.assertTrue(published_path.exists(), f"expected {published_path} to exist")

          expected_line = (
              "- **Test Opportunity Title** — technical_explainer — 2026-07-19 — "
              "this is why it matters for the test — "
              "`corpus/published/technical_explainer/2026-07-19-test-slug.md`"
          )
          index_text = index_path.read_text(encoding="utf-8")
          self.assertIn(expected_line, index_text)

          # The unapproved draft is left exactly where it was.
          self.assertTrue(self.unapproved_draft.exists(), "unapproved draft must not be moved")
          published_unapproved = (
              self.tmp / "corpus" / "published" / "sales_asset" / "2026-07-19-not-ready.md"
          )
          self.assertFalse(published_unapproved.exists(), "unapproved draft must not be copied to corpus/published")
          self.assertNotIn("Not Ready Yet", index_text)


  if __name__ == "__main__":
      unittest.main()
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python tests/scripts/test_publish.py -v
  ```
  Expected failure (`scripts/publish.py` does not exist yet, so the module-level import fails immediately):
  ```
  Traceback (most recent call last):
    File ".../tests/scripts/test_publish.py", line 15, in <module>
      from scripts.publish import (
  ModuleNotFoundError: No module named 'scripts.publish'
  ```

- [ ] **Step 3: Minimal implementation**
  ```python
  # scripts/publish.py
  """Scan scratch/ for drafts marked approved: true and publish them.

  Consumes the draft schema Module 3 produces at
  scratch/<format>/<date>-<slug>.md:

      ---
      source: ingest/sources/<slug>.md
      opportunity: corpus/opportunities/<date>-<slug>.md#<anchor>
      format: <format>
      approved: true        <!-- human sets this to true to publish it -->
      ---
      # <Title>
      ...body markdown...

  Produces, for every draft with approved: true:
      <output_dir>/<format>/<date>-<slug>.md      -- moved draft (default output_dir: approved/)
      corpus/published/<format>/<date>-<slug>.md  -- copy for the corpus
      corpus/index.md                             -- one appended line per published piece

  Drafts with approved: false, or with no parseable front matter, are left
  exactly where they are under scratch/.

  Anchor slugs (used to match a draft's `opportunity` field against a
  `## Opportunity:` heading) are computed with the shared
  `content_automation.text_utils.slugify_heading`, the same function
  Module 3 uses when it first generates those anchors — this module never
  defines its own independent slugify implementation.
  """
  from __future__ import annotations

  import re
  import shutil
  from datetime import date
  from pathlib import Path

  from content_automation.text_utils import slugify_heading

  FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)
  DATE_SLUG_RE = re.compile(r"(\d{4}-\d{2}-\d{2})-(.+)")

  INDEX_HEADER = (
      "# Corpus Index\n\n"
      "One line per published piece: **title** — format — date — summary — path.\n\n"
  )


  def parse_draft(path: Path) -> tuple[dict[str, str], str]:
      """Split a Module-3 draft file into its front-matter dict and body.

      Front-matter lines are `key: value`, optionally followed by a
      trailing `<!-- ... -->` HTML comment (as used for the `approved`
      field), which is stripped before the value is stored. Raises
      ValueError if the file has no `---`-delimited front-matter block, so
      a malformed file is skipped by publish() rather than crashing the
      whole run.
      """
      text = path.read_text(encoding="utf-8")
      match = FRONTMATTER_RE.match(text)
      if not match:
          raise ValueError(f"{path}: no front matter block found")
      header, body = match.group(1), match.group(2)
      fields: dict[str, str] = {}
      for line in header.splitlines():
          if not line.strip() or ":" not in line:
              continue
          key, _, value = line.partition(":")
          fields[key.strip()] = value.split("<!--")[0].strip()
      return fields, body


  def is_approved(fields: dict[str, str]) -> bool:
      """True only when the draft's `approved` field is exactly `true`."""
      return fields.get("approved", "").strip().lower() == "true"


  def extract_title(body: str, fallback_slug: str) -> str:
      """The draft's first `# ` heading, or a title-cased slug if none exists."""
      for line in body.splitlines():
          if line.startswith("# "):
              return line[2:].strip()
      return fallback_slug.replace("-", " ").title()


  # slugify_heading itself is not defined here — it is imported at the top
  # of this file from content_automation.text_utils (Module 3), so this
  # module's anchor matching always uses the exact same slug function
  # Module 3 used to generate the anchor in the first place.


  def extract_summary(opportunity_ref: str, project_root: Path) -> str:
      """The `why it matters` line from the opportunity a draft's
      `opportunity` field points at, e.g.
      `corpus/opportunities/2026-07-19-some-post.md#why-observability-changes-how-teams-ship-ai-features`.
      Returns "" if the file, the matching `## Opportunity:` heading, or the
      `why it matters` line under it can't be found — publish() still
      proceeds and simply leaves the index summary blank.
      """
      if "#" not in opportunity_ref:
          return ""
      rel_path, anchor = opportunity_ref.split("#", 1)
      opp_path = project_root / rel_path
      if not opp_path.exists():
          return ""
      in_section = False
      for line in opp_path.read_text(encoding="utf-8").splitlines():
          if line.startswith("## Opportunity:"):
              heading_text = line[len("## Opportunity:"):].strip()
              in_section = slugify_heading(heading_text) == anchor
              continue
          if in_section and line.strip().startswith("- why it matters:"):
              return line.split(":", 1)[1].strip()
          if in_section and line.startswith("## "):
              break
      return ""


  def publish(scratch_dir: str | Path = "scratch", output_dir: str | Path = "approved") -> list[dict[str, str]]:
      """Scan every file under scratch_dir, move every draft whose front
      matter has approved: true into output_dir (same <format>/<filename>
      relative path), append a copy into corpus/published/, and append one
      line per published piece to corpus/index.md. Drafts with approved:
      false, or with no parseable front matter, are left untouched.

      corpus/published/ and corpus/index.md are located relative to
      scratch_dir's parent directory (the project root), so this works
      correctly whether scratch_dir is "scratch" (the default, run from
      the project root) or an absolute path to a test fixture.

      Returns one dict per published piece: {"title", "format", "date",
      "summary", "approved_path", "published_path"}.
      """
      scratch_dir = Path(scratch_dir)
      output_dir = Path(output_dir)
      project_root = scratch_dir.resolve().parent
      corpus_published_dir = project_root / "corpus" / "published"
      index_path = project_root / "corpus" / "index.md"

      published: list[dict[str, str]] = []

      if not scratch_dir.exists():
          return published

      for draft_path in sorted(scratch_dir.rglob("*.md")):
          try:
              fields, body = parse_draft(draft_path)
          except ValueError:
              continue
          if not is_approved(fields):
              continue

          fmt = fields.get("format", "unknown")
          rel = draft_path.relative_to(scratch_dir)
          slug_stem = draft_path.stem
          date_match = DATE_SLUG_RE.match(slug_stem)
          piece_date = date_match.group(1) if date_match else date.today().isoformat()

          title = extract_title(body, slug_stem)
          summary = extract_summary(fields.get("opportunity", ""), project_root)

          approved_path = output_dir / rel
          published_path = corpus_published_dir / rel
          approved_path.parent.mkdir(parents=True, exist_ok=True)
          published_path.parent.mkdir(parents=True, exist_ok=True)

          shutil.copy2(draft_path, published_path)
          shutil.move(str(draft_path), approved_path)

          if not index_path.exists():
              index_path.parent.mkdir(parents=True, exist_ok=True)
              index_path.write_text(INDEX_HEADER, encoding="utf-8")

          published_rel = published_path.relative_to(project_root)
          index_line = f"- **{title}** — {fmt} — {piece_date} — {summary} — `{published_rel}`\n"
          with index_path.open("a", encoding="utf-8") as f:
              f.write(index_line)

          published.append(
              {
                  "title": title,
                  "format": fmt,
                  "date": piece_date,
                  "summary": summary,
                  "approved_path": str(approved_path),
                  "published_path": str(published_path),
              }
          )

      return published
  ```

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python tests/scripts/test_publish.py -v
  ```
  Expected output:
  ```
  test_is_approved_true_only_for_exact_true (__main__.TestPublishHelpers) ... ok
  test_extract_title_uses_first_h1 (__main__.TestPublishHelpers) ... ok
  test_parse_draft_splits_frontmatter_and_body (__main__.TestPublishHelpers) ... ok
  test_slugify_heading_matches_github_style_anchors (__main__.TestPublishHelpers) ... ok
  test_publish_moves_only_approved_drafts_and_updates_index (__main__.TestPublish) ... ok

  ----------------------------------------------------------------------
  Ran 5 tests in 0.0Xs

  OK
  ```

- [ ] **Step 5: Commit**
  ```bash
  git add scripts/publish.py tests/scripts/test_publish.py
  git commit -m "Implement scripts/publish.py: scan scratch/ and publish approved drafts"
  ```

### Task 4: Wire scripts/publish.py into generate_content.py's publish subcommand

**Files:**
- Modify: `generate_content.py` (replace only the body of the existing `run_publish` function with a real call into `scripts.publish.publish()`)
- Test: `tests/test_generate_content_publish.py`

**Interfaces:**
- Consumes: `scripts.publish.publish(scratch_dir, output_dir) -> list[dict[str, str]]` (Task 3). Also consumes `generate_content.py`'s existing `publish` subcommand from Module 1 — a subparser named `publish` with a single `--output` argument defaulting to `"approved/"`, wired via `publish_parser.set_defaults(func=run_publish)` and dispatched through `args.func(args)` in `main()`. The pre-existing handler, `run_publish(args: argparse.Namespace) -> int`, currently does nothing but `print("not yet implemented (Module 4)")` and `return 1`.
- Produces: a working `python generate_content.py publish [--output approved/]` CLI command (exit code `0` on success), exercised for real by Task 5's exit criteria.

- [ ] **Step 1: Write the failing test**
  ```python
  # tests/test_generate_content_publish.py
  """CLI-level test that `python generate_content.py publish` really moves,
  copies, and indexes an approved draft, using the same Module-3 draft
  schema and Module-2 opportunity schema as tests/scripts/test_publish.py.
  """
  import subprocess
  import sys
  import tempfile
  import unittest
  from pathlib import Path

  REPO_ROOT = Path(__file__).resolve().parents[1]
  GENERATE_CONTENT = REPO_ROOT / "generate_content.py"


  class TestGenerateContentPublishCLI(unittest.TestCase):
      def test_publish_cli_moves_approved_draft_and_updates_index(self):
          with tempfile.TemporaryDirectory() as tmp:
              project_root = Path(tmp)
              scratch_dir = project_root / "scratch" / "technical_explainer"
              scratch_dir.mkdir(parents=True)
              opp_dir = project_root / "corpus" / "opportunities"
              opp_dir.mkdir(parents=True)

              (opp_dir / "2026-07-19-test-post.md").write_text(
                  "## Opportunity: Test Opportunity\n"
                  "- why it matters: this is why it matters for the test\n"
                  "- sources: ingest/sources/test-post.md\n"
                  "- suggested format: technical_explainer\n"
                  "- selected: true\n"
                  "- format (human-confirmed): \n"
                  "- generated: true\n",
                  encoding="utf-8",
              )

              draft_path = scratch_dir / "2026-07-19-test-slug.md"
              draft_path.write_text(
                  "---\n"
                  "source: ingest/sources/test-post.md\n"
                  "opportunity: corpus/opportunities/2026-07-19-test-post.md#test-opportunity\n"
                  "format: technical_explainer\n"
                  "approved: true        <!-- human sets this to true to publish it -->\n"
                  "---\n"
                  "# Test Opportunity Title\n\n"
                  "Body content here.\n",
                  encoding="utf-8",
              )

              output_dir = project_root / "approved"
              result = subprocess.run(
                  [sys.executable, str(GENERATE_CONTENT), "publish", "--output", str(output_dir)],
                  cwd=str(project_root),
                  capture_output=True,
                  text=True,
              )

              self.assertEqual(result.returncode, 0, msg=result.stderr)

              approved_file = output_dir / "technical_explainer" / "2026-07-19-test-slug.md"
              published_file = project_root / "corpus" / "published" / "technical_explainer" / "2026-07-19-test-slug.md"
              index_file = project_root / "corpus" / "index.md"

              self.assertTrue(approved_file.exists(), f"expected {approved_file} to exist after publish")
              self.assertFalse(draft_path.exists(), "original scratch draft should have been moved, not copied")
              self.assertTrue(published_file.exists(), f"expected {published_file} to exist after publish")
              self.assertIn(
                  "Test Opportunity Title",
                  index_file.read_text(encoding="utf-8"),
                  "corpus/index.md should list the published piece's title",
              )


  if __name__ == "__main__":
      unittest.main()
  ```

- [ ] **Step 2: Run test, confirm it fails**
  ```bash
  python tests/test_generate_content_publish.py -v
  ```
  Expected failure — the pre-existing `run_publish` stub prints
  `"not yet implemented (Module 4)"` and returns `1`, so `main()`'s
  `args.func(args)` propagates that `1` out through `sys.exit(main())`
  and the subprocess exits with code `1` instead of `0`. That fails the
  test's very first assertion, before the existence checks are ever
  reached:
  ```
  FAIL: test_publish_cli_moves_approved_draft_and_updates_index (__main__.TestGenerateContentPublishCLI)
  ...
  AssertionError: 1 != 0 : 
  ```
  (`msg=result.stderr` is the empty string here, since the stub's message
  goes to stdout via `print(...)`, not to stderr.)

- [ ] **Step 3: Minimal implementation**
  In `generate_content.py`, find the existing `run_publish` function — the
  Module 1 stub whose entire body is:
  ```python
  def run_publish(args: argparse.Namespace) -> int:
      print("not yet implemented (Module 4)")
      return 1
  ```
  Replace only that body, keeping the function name `run_publish` and its
  `-> int` signature:
  ```python
  def run_publish(args: argparse.Namespace) -> int:
      from scripts.publish import publish

      published = publish(scratch_dir="scratch", output_dir=args.output)
      if not published:
          print("publish: no drafts marked approved: true were found under scratch/")
          return 0
      for piece in published:
          print(f"published: {piece['approved_path']} -> {piece['published_path']}")
      plural = "y" if len(published) == 1 else "ies"
      print(f"corpus/index.md updated with {len(published)} new entr{plural}")
      return 0
  ```
  Leave everything else exactly as Module 1 wrote it: the `publish`
  subparser's name, its `--output` argument defaulting to `"approved/"`,
  the `publish_parser.set_defaults(func=run_publish)` registration, and
  `main()`'s `return args.func(args)` dispatch. `args.func(args)` is the
  one and only dispatch mechanism — there is no `elif` branch on
  `args.command`, and this task does not introduce one. Only
  `run_publish`'s body changes.

- [ ] **Step 4: Run test, confirm it passes**
  ```bash
  python tests/test_generate_content_publish.py -v
  ```
  Expected output:
  ```
  test_publish_cli_moves_approved_draft_and_updates_index (__main__.TestGenerateContentPublishCLI) ... ok

  ----------------------------------------------------------------------
  Ran 1 test in 0.0Xs

  OK
  ```

- [ ] **Step 5: Commit**
  ```bash
  git add generate_content.py tests/test_generate_content_publish.py
  git commit -m "Wire the publish subcommand to scripts.publish.publish()"
  ```

### Task 5: Exit criteria verification

**Files:** none created; this task runs the real pipeline and commits its real output.

**Interfaces:**
- Consumes: `python generate_content.py ingest` and `python generate_content.py generate` (Modules 1-3, already merged into `main`), and `python generate_content.py publish` (Task 4 of this module, calling `scripts.publish.publish` from Task 3).
- Produces: real entries under `approved/`, `corpus/published/`, and `corpus/index.md`, committed as evidence.

This task runs the full pipeline for real, end to end, then publishes:

- [ ] **Step 1 — ingest one real, locked-in demo source** (`docs/PLAN.md`'s demo source set):
  ```bash
  python generate_content.py ingest --source https://arize.com/blog/common-ai-agent-failures/ --num-opportunities 3
  ```
  Prints the path to a new file under `corpus/opportunities/` (e.g. `corpus/opportunities/2026-07-19-common-ai-agent-failures.md`) containing 3 proposed opportunities, each with `selected: false` and `generated: false`.

- [ ] **Step 2 — human step: hand-edit the opportunities file.** Open the file printed in Step 1. Set `selected: true` on exactly two of the three opportunities (leave the third `selected: false`, ignored). Leave `format (human-confirmed):` blank on both to accept each one's suggested format.

- [ ] **Step 3 — generate the two selected drafts for real** (Module 3's exit criterion, re-run):
  ```bash
  python generate_content.py generate
  ```
  Prints the paths of two new files under `scratch/<format>/2026-07-19-<slug>.md`, and flips both opportunities' `generated` field to `true` in the file from Step 1.

- [ ] **Step 4 — human step: approve exactly one draft.** Open one of the two new files under `scratch/` from Step 3 and change its header's `approved: false` to `approved: true`. Leave the second draft's `approved: false` untouched — this is the "second draft left at approved: false" PLAN.md's own Module 4 verification calls for.

- [ ] **Step 5 — publish for real:**
  ```bash
  python generate_content.py publish
  ```

- [ ] **Step 6 — show the real resulting file locations:**
  ```bash
  ls approved/*/
  ls corpus/published/*/
  tail -n 1 corpus/index.md
  ls scratch/*/
  ```
  Expected shape (the exact title/slug text is whatever the real LLM call in Step 3 produced, since that content isn't knowable ahead of a real run):
  - `ls approved/*/` lists exactly the one file whose header was set to `approved: true` in Step 4, e.g. `approved/technical_explainer/2026-07-19-<slug>.md`.
  - `ls corpus/published/*/` lists the identical filename under the matching format subdirectory.
  - `tail -n 1 corpus/index.md` prints one line matching the format `` - **<title>** — <format> — 2026-07-19 — <summary> — `corpus/published/<format>/2026-07-19-<slug>.md` `` (see Task 3's exact format).
  - `ls scratch/*/` still lists the second draft (the one left `approved: false` in Step 4) — confirming it was left in place, not moved.

- [ ] **Step 7 — Arize trace note.** No LLM call happens in Module 4's own code — `scripts/publish.py` and the `publish` CLI wiring added in Tasks 3-4 are pure file I/O (`re`, `shutil`, `pathlib`), so this exit criterion requires no new Arize trace check. The `generate` call in Step 3 above does call the OpenAI API and does produce its own Arize AX trace, but that call and its tracing already belong to, and were already verified under, Module 3's own exit criterion — re-running it here only exists to produce a real draft for this module's `publish` step to act on, not to re-verify Module 3's tracing. Stating this explicitly rather than silently omitting it, per this module's constraints: **no `ax` CLI check is required for Task 5.**

- [ ] **Step 8: Commit the real run's output as evidence**
  ```bash
  git add ingest/ corpus/opportunities/ scratch/ approved/ corpus/published/ corpus/index.md
  git commit -m "Module 4 exit criteria: real end-to-end ingest -> generate -> publish run"
  ```