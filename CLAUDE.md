# CLAUDE.md — Guidelines

Behavioral guidelines for any agent (Claude Code, Cursor, etc.) working in this
repo. This file governs *how* work gets done. For *what* is being built and *why*,
see `docs/PLAN.md`.

## Governing philosophy

Two mental models shape every architectural choice in this project.

### Thin harness, fat skills
(https://github.com/garrytan/gbrain/blob/master/docs/ethos/THIN_HARNESS_FAT_SKILLS.md)

- The bottleneck is never model intelligence — it's whether the model understands
  the schema (this file, the corpus, the skills).
- **Skills are fat**: markdown playbooks encoding judgment — voice, formatting
  rules, evaluation rubrics, multi-step workflows. This is where most of the value
  lives. A skill takes parameters and behaves like a reusable procedure.
- **Harness is thin**: the runtime loop, file conventions, scheduling, guardrails.
  No sprawling tool definitions or business logic — just enough to route work to
  skills and enforce structure.
- **Latent work goes in skills, deterministic work goes in code.** If it is a
  lookup table or a guaranteed transformation, write code. If the agent needs to
  read, interpret, or use judgment, write a skill. Never encode judgment as an
  `if/else` tree, and never let a skill do a job a plain script would do more
  reliably.

### Karpathy's "AI brain" / persistent-wiki model
(https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

- Do not re-derive synthesis on every run. Compile once, then keep it current.
  Content opportunities and voice/style notes should accumulate in durable,
  human-readable files, not be recomputed from raw sources on every run.
- Keep raw sources, the synthesized corpus, and the schema (this file plus the
  skills) as three separate layers. Raw sources are immutable once ingested. The
  corpus is agent-maintained and grows richer with each pass. The schema evolves
  as patterns emerge.
- Prefer a simple `index.md` (one line per item) plus grep over a vector
  database at this scale. That is a deliberate simplicity choice, not an
  oversight, and should be explained as such if asked.
- Drift — a page or piece of guidance silently going stale — is the most likely
  failure mode. Trace every generated or synthesized file back to the source(s)
  it depends on.
- Maintenance is the agent's job. Curation is the human's. The human decides
  which sources matter and what "on-brand" means; the agent keeps summaries and
  cross-references current.

## Working conventions

- Do not build ahead of what has been decided. Check `docs/PLAN.md` for the
  current module before scaffolding new structure.
- Ingestion code stays deterministic. Resist adding LLM calls to ingestion
  scripts — normalization only, no judgment.
- A new content format or voice rule should be a new or edited skill file, not a
  new code path.
- Agents never write to the human-owned corpus directly. Generated output goes
  to a scratch/draft location and is promoted only after human approval.
- Keep `.env` out of git. Never print or embed literal secret values in code,
  logs, or commit messages.

## Tracing

`configure_tracing()` in `src/content_automation/tracing.py` must run before any
OpenAI client or Agents SDK call is made anywhere in this codebase.
`configure_mcp_tracing(verbose=False)` is required in any MCP server process, to
avoid corrupting the MCP stdio protocol with stray output. Never hardcode Arize
credentials — always read `ARIZE_SPACE_ID` / `ARIZE_API_KEY` / `ARIZE_PROJECT_NAME`
from the environment.
