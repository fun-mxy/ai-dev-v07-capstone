# ai-dev-v07-capstone

Throwaway target repository for the **ai-dev v0.7 capstone** (ticket 07:
two-lane worktree + PR projection). Auto-generated; safe to delete after the
capstone closes.

This repo is the **target** the `ai-dev` orchestrator drives: a 2-lane feature
is run end-to-end (`create-feature-run --lanes 2` -> per-lane
implement/review/spec-gap/verify/triage/lane-gate -> `project-lane-pr` per
lane -> `coherence-gate` -> `final-report`). Each lane runs in its own git
worktree on branch `ai-dev/<feature>/<lane>`; after its lane gate passes, the
lane branch is pushed and projected to a GitHub PR.

The orchestrator's runtime state (`.ai-dev/features/`, `.ai-dev/worktrees/`)
is gitignored here - it is throwaway demo output. Only the profile registry
(`.ai-dev/agent-profiles.yml`) is committed, so the orchestrator can resolve
the cc-glm52/Ark profile via `--repo-root`.
