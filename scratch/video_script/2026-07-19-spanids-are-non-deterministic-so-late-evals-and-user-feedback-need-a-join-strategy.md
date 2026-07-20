---
source: ingest/sources/the-role-of-opentelemetry-in-llm-observability-4.md, ingest/sources/spec-2.md
opportunity: corpus/opportunities/2026-07-20-multi-agent-research-system-4.md#spanids-are-non-deterministic-so-late-evals-and-user-feedback-need-a-join-strategy
format: video_script
approved: false
---

**Estimated runtime:** ~75 seconds

## Scene 1
**Voiceover:** Late evals and user feedback are hard to attach after the fact. In OTel, the spanID you want is non-deterministic and only available at instantiation.
**On-screen:** SpanID, late evals, thumbs up/down

## Scene 2
**Voiceover:** That means your judge run might happen in batch later, or a user might give feedback minutes after the trace was created. If you did not keep the spanID, you need a join strategy.
**On-screen:** Batch evals · delayed feedback · join problem

## Scene 3
**Voiceover:** Arize’s pattern is straightforward: either run evals where the trace lives, keep spanIDs in memory on the application side, or join on a deterministic ID. That lets you attach feedback to the right trace without waiting for the user or rewriting your instrumentation. It is a small design choice with a real payoff.
**On-screen:** Run evals in trace · store spanIDs · deterministic ID

## Scene 4
**Voiceover:** The OTel piece calls out a concrete approach too: use in-memory span storage, like OTel’s `in_memory_span_exporter`, when the feedback window stays open.
**On-screen:** `in_memory_span_exporter`

## Scene 5
**Voiceover:** If your evals or feedback arrive late, design for the join now.
**On-screen:** Design for the join
