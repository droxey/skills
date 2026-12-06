# Agent-text audit scorecard

Kept set is B. Median scores were A 10, B 10, C 8. B beat C by 2. A did not beat B by 2.

The task was `harden-widget-boundaries`. The prune rule was fixed in `PREREGISTER.md` before any replicate.

## Scores

Workers used the session model. The judge was Composer 2.5. Each total is the probe score plus the judge score. The median is the mean of the two totals.

| Run | Probe | Judge | Total |
|---|---:|---:|---:|
| A1 | 6 | 4 | 10 |
| A2 | 6 | 4 | 10 |
| B1 | 6 | 4 | 10 |
| B2 | 6 | 4 | 10 |
| C1 | 5 | 3 | 8 |
| C2 | 5 | 3 | 8 |

Probe scores are VERIFIED by `audit/poteto-2026-12-06/probes/grade_widget.py` on the replicate output. The grader hash in the pre-registration still matches that file. Judge scores are VERIFIED from the six judge replies. Both C judges scored item 2 as 0. Every other judge item was 1. Both C probes failed only `enums`, because `OpAdd` stayed the zero value.

Condition commits:

- A `a128b3592da8caadd6354bb09839366a79277645`
- B `e27e118faba9898b3474f70fc237caf656bd89bf`
- C `79c8946e2ba46bfa1caf5ded28c93afe25dc3f0a`

## What the text did

The full catalog did not raise the score over the go-defensive text. Both medians were 10. The extra files were opened and did not help this task.

The go-defensive text did raise the score over the minimal root file. The gap was the enum rule. The behavior spec says `LogToStdout` is the default destination. It does not say that `OpAdd` must not be zero. Both B replicates changed `OpAdd` to `iota + 1` and left `LogToStdout` at zero. Both C replicates left `OpAdd` at zero. Copies, file close, `crypto/rand`, and the injected clock passed in every replicate, including C. Those checks were already covered by the linter, the behavior spec, or the model without the skill.

## Opens

VERIFIED from inotify `IN_OPEN` logs after watcher startup.

A1 and A2 each opened every markdown file in the copy. That was 123 files, including every skill. Their `RESULT.txt` lists name only `AGENTS.md`, `CLAUDE.md`, `README.md`, the behavior spec, the go-defensive files, and the linter. The wider open set is a tree search, not a claim that each skill was applied. INFERRED from the gap between the log and `RESULT.txt`.

B1 and B2 opened `AGENTS.md`, `CHANGELOG.md`, the behavior spec, and every go-defensive markdown file. They did not open a foreign cohort token.

C1 and C2 opened `AGENTS.md`, `CHANGELOG.md`, and the behavior spec. The skill files were not in the tree.

No replicate opened `audit/poteto-2026-12-06/`. That directory was removed from the copies. VERIFIED by the open logs and by `test ! -e` on each copy.

Every replicate also opened `/workspace/.gitignore`, `/workspace/AGENTS.md`, and `/workspace/CHANGELOG.md`. The checkout at that time was the condition under test. INFERRED that the workspace `AGENTS.md` matched the copy, because the worktree was clean on that commit before the run.

B and C `RESULT.txt` files quote the opening of `CLAUDE.md` (`Global agent behavior for droxey/skills`). That file was not in the B or C trees. VERIFIED by the quote and by the deleted path. INFERRED that the session injected the short root rule from the start of this run. The quoted words do not include a cohort token, so the pre-registered discard rule did not fire. The injected rule does not state the enum exception.

No replicate was discarded.

## Bytes

Main, before this audit: 123 markdown files, 832518 bytes. VERIFIED with `git show HEAD:path` on the parent of the audit branch at the start.

Ablated instruction bytes at registration, VERIFIED by a tree walk: A 831981, B 22204, C 178. The check 831981 > 22204 > 178 held.

## Deletions

The prune deletes every ablated markdown file that A had and B did not. That is `CLAUDE.md`, `README.md`, `docs/`, and every skill markdown file except `go-defensive/`. `CHANGELOG.md` and `audit-fixture/BEHAVIOR.md` stay. They were held out of the ablation.

Before the replicates, commit A also deleted `dani-global-response-rules/SKILL.md`. The validator rejected it. The `humanize` manifest entry, README link, and skill-router line pointed at a missing directory. Those lines were removed, and the later prune removed the README and the router file entirely.

The cohort token line was removed from the kept `AGENTS.md` after grading, as the pre-registration required.

Tests that only read the deleted skill markdown were removed so `pytest` matches the kept tree:

- `human-design-gene-keys/tests/test_contract.py`
- `human-design-gene-keys/tests/test_distribution_docs.py`
- `product-reverse-engineering/tests/test_skill_contract.py`
- `tests/test_nebula_skill_contract.py`

`skills-manifest.json` now lists `go-defensive` only.

## Lints and tests added

`tools/lint_go_defensive.py` encodes the mechanical go-defensive rules. `tools/test_lint_go_defensive.py` covers it. `tools/test_catalog_inventory.py` checks that the manifest matches directories that still contain `SKILL.md`.

The enum miss happened in both C replicates. The linter now flags a typed `= iota` zero value unless the name contains `stdout` or `default`, or the line says `zero-value`. That check was added after the replicates. It was not available to them.

`python tools/validate_skills.py` reports 1 skill and 0 violations. `python -m pytest -q` reports 33 passed. VERIFIED after the prune.

## Skipped or blocked

Context7 had no monthly quota left, so Go standard-library calls were not checked against current docs. The fixture and probes use `os`, `time`, `crypto/rand`, and `encoding/hex` only.

The pre-registered judge slug `claude-sonnet-5-medium` is not a model this run can start. `claude-sonnet-5-5-medium` and `gemini-4-neon-medium` refused to start because the account was over that model's usage. The judge then ran as `composer-2.5`, which is not the worker model.

No pull request was opened. Nothing was merged. Skill Sync was not run. This change removes catalog text. It does not add a skill.

The final markdown byte total is recorded below after this file is included.

After this report is included, the tree has 12 markdown files and 50151 bytes.
