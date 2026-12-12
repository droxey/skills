# Agent text audit

No files were deleted in this repo.

The one ablation task ran in start-course. This repo's text was not in that test, so the prune rule was not applied here. Claim labels for these file bodies are UNKNOWN.

## Inventory

The count covers every tracked `AGENTS.md`, `CLAUDE.md`, and `SKILL.md` file at the audit head. That is 2 root instruction files and 41 `SKILL.md` files. Other markdown is not counted, including the design document `docs/superpowers/plans/2026-07-19-product-reverse-engineering-design.md`. Reproduce the count with `git ls-files | grep -E '(^|/)(AGENTS|CLAUDE|SKILL)\.md$'` at that commit.

| Item | Value |
| --- | ---: |
| Files | 43 |
| Bytes | 276284 |

## Runs

No replicate opened a file in this repo. VERIFIED from the six start-course transcripts: every `read_file` path was under `/tmp/ablation`. That directory held the run workspaces on the audit machine. The six transcripts were not committed, so no repo path points to them.

## Jev

No score. `jev` and `jev-evidence` are not on `PATH`. This session has no Jev tool. The score is pending.
