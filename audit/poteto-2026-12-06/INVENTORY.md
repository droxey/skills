# Inventory

Markdown byte totals exclude `.git`, `.pytest_cache`, and `__pycache__`.

Main, before this audit: 123 files, 832518 bytes. VERIFIED with `git show HEAD:path` for every tracked `*.md`.

Condition A worktree, excluding this experiment directory: see the table. `audit-fixture/BEHAVIOR.md` is new task text, not a skill.

No `.cursor/rules` and no `.mdc` files. VERIFIED by a workspace glob that returned no matches.

## Claim classes

Class is the primary kind of claim in the file. `mixed` means the file has more than one kind. Evidence is VERIFIED when this run read the whole file, PARTIAL when it read part of it, and INFERRED when the class comes from the path and from the validator's frontmatter parse rather than a full read.

## Root and standard claims

### AGENTS.md

VERIFIED, full read.

| Claim | Class |
|---|---|
| The repo is a reusable skills catalog. | irreducible |
| Keep root docs concise. Prefer additive docs. Merge README changes instead of replacing sections. | irreducible |
| Add new skills in dedicated folders. | restates code. `discover_skills` only keeps a top-level directory that contains `SKILL.md`. |
| Load only the relevant `SKILL.md`. | irreducible |
| Install and preview a private Skill Sync upload when adding a skill. `skl sync` is conversation history, not this workflow. Skillshare is a different product. | irreducible. No local check can see the remote product. |
| Before finishing, run `python tools/validate_skills.py` and `python -m pytest -q`. | mechanically enforceable in CI. `.github/workflows/skills-validation.yml` runs both. The local reminder is still a judgment call for an agent that has not pushed. |
| Hardening scripts modify files and are not validation. | restates the workflow. The workflow does not call `harden_skills.py` or `finalize_skills.py`. |

The cohort token line is an experiment marker.

### CLAUDE.md

VERIFIED, full read.

| Claim | Class |
|---|---|
| Treat the repo as a skills distribution surface. Load `SKILL.md` on demand. Keep always-loaded docs small. | irreducible. Repeats AGENTS.md. |
| Execute safe next steps in planning docs automatically. | irreducible. It makes `docs/superpowers/plans/` and `docs/agent-runs/` into instructions. Those files were not fully read. Their class below is historical. |

### README.md

VERIFIED, full read.

| Claim | Class |
|---|---|
| Sample prompts and the kickoff prompt. | irreducible usage text |
| Maturity paragraph and the validation commands. | restates `docs/skill-maturity-standard.md` and the CI workflow |
| The sentence that names which tests exist. | restates the test files this run executed. 64 tests passed. |
| Skill Sync section. | repeats AGENTS.md |
| Skill link list and the skills badge. | mechanically enforceable. `tools/test_catalog_inventory.py` checks both. |

At main, the list linked `humanize/SKILL.md` and the manifest named `humanize`, and neither path existed. VERIFIED. The badge said 41. `dani-global-response-rules/SKILL.md` existed, failed the validator, and was not in the manifest. VERIFIED. This branch deletes that stub, removes the `humanize` manifest entry, the README link, and the `humanize` route in `skill-router-v2/SKILL.md`, and sets the badge to 40. `tools/harden_skills.py` still has a curated `humanize` record. That is code, and its unit test builds a temp skill. It was not deleted.

### docs/skill-maturity-standard.md

VERIFIED, full read. It restates `tools/validate_skills.py`: frontmatter keys, heading aliases, and level 1-3 directory checks.

Two gaps, VERIFIED by comparing the doc to the validator:

- The doc tells you to run `python3 -m unittest tools.test_validate_skills`. CI and AGENTS.md run pytest.
- Level 1 "log tool input and output" and level 3 "human approval before a consequential action" are not checks. The validator accepts any script or structured file for level 1, and an `agents/` directory or a safety heading for level 3.

The doc stays in condition A so the ablation can measure it. It is a deletion candidate when the prune rule drops A.

### go-defensive

`SKILL.md` was read in full. VERIFIED. These rules are now in `tools/lint_go_defensive.py`, with unit tests:

- `math/rand` beside a key, token, secret, nonce, or password
- `panic` outside `init`, a `Must*` function, or a function that also calls `recover`
- `os.Open`, `os.OpenFile`, or `os.Create` without `defer` and `Close` in that function
- storing or returning a slice or map parameter or field by alias
- instant fields (`When`, `At`, `Start`, `Stop`, `Deadline`, `Timestamp`) typed as a raw number
- package-level `var` names that look like a key, secret, token, or signer

The linter does not encode the zero-value enum exception, which globals are acceptable, struct-tag advice, or embedding. Those remain judgment. `references/GLOBAL-STATE.md`, `references/TIME-ENUMS-TAGS.md`, and `references/BOUNDARY-COPYING.md` were read in part. PARTIAL. `references/MUST-FUNCTIONS.md` and `references/PANIC-RECOVER.md` were not read. Their class is INFERRED domain text.

The prose stays in conditions A and B. The linter is in every condition, including C.

### Other files read in full

`fleet-audit-patterns/SKILL.md` and `model-cost-estimator/SKILL.md` are domain procedures plus the maturity contract the validator already checks. They do not restate this repo's Python. VERIFIED.

`skill-router-v2/SKILL.md` was read only around the removed `humanize` route. PARTIAL.

## Other markdown

Primary class `domain` means a skill procedure or reference. The required `SKILL.md` headings are already enforced by `tools/validate_skills.py` for every file that parser accepts. That part is VERIFIED for the catalog, because the validator passed on 40 skills after the stub was removed. The body of an unread skill is INFERRED domain text, not a restatement of this repo's code.

`historical` means a plan, an agent-run note, a changelog, or an eval writeup. Coupling to CLAUDE.md is noted above. The bodies were not read.

## File table

| File | Bytes now | Bytes at main | Class | Evidence |
|---|---:|---:|---|---|
| `AGENTS.md` | 986 | 960 | mixed | VERIFIED |
| `CHANGELOG.md` | 236 | 236 | historical | VERIFIED |
| `CLAUDE.md` | 334 | 308 | mixed | VERIFIED |
| `README.md` | 5896 | 5928 | mixed | VERIFIED |
| `ah-devops-engineer/SKILL.md` | 2689 | 2689 | domain | INFERRED |
| `ai-writing-detection/SKILL.md` | 10171 | 10171 | domain | INFERRED |
| `ai-writing-detection/reference/citation-patterns.md` | 8249 | 8249 | domain | INFERRED |
| `ai-writing-detection/reference/content-patterns.md` | 8271 | 8271 | domain | INFERRED |
| `ai-writing-detection/reference/false-positive-prevention.md` | 13397 | 13397 | domain | INFERRED |
| `ai-writing-detection/reference/formatting-patterns.md` | 7377 | 7377 | domain | INFERRED |
| `ai-writing-detection/reference/markup-artifacts.md` | 8776 | 8776 | domain | INFERRED |
| `ai-writing-detection/reference/model-fingerprints.md` | 8478 | 8478 | domain | INFERRED |
| `ai-writing-detection/reference/structural-patterns.md` | 14109 | 14109 | domain | INFERRED |
| `ai-writing-detection/reference/vocabulary-patterns.md` | 7696 | 7696 | domain | INFERRED |
| `audit-fixture/BEHAVIOR.md` | 467 | new | domain | VERIFIED |
| `chrome-mcp-web-fallback/SKILL.md` | 2305 | 2305 | domain | INFERRED |
| `code-review/SKILL.md` | 12794 | 12794 | domain | INFERRED |
| `code/SKILL.md` | 4388 | 4388 | domain | INFERRED |
| `code/evals/README.md` | 1071 | 1071 | historical | INFERRED |
| `code/evals/results/README.md` | 309 | 309 | historical | INFERRED |
| `code/evals/scorecard-template.md` | 1276 | 1276 | historical | INFERRED |
| `codespace-operator-v2/SKILL.md` | 4317 | 4317 | domain | INFERRED |
| `dani-roxberrys-teaching-voice/README.md` | 4059 | 4059 | domain | INFERRED |
| `dani-roxberrys-teaching-voice/SKILL.md` | 8263 | 8263 | domain | INFERRED |
| `dani-roxberrys-teaching-voice/prompts.md` | 3132 | 3132 | domain | INFERRED |
| `docs/agent-runs/2026-07-26-1112-product-reverse-engineering-pr34.md` | 1766 | 1766 | historical | INFERRED |
| `docs/agent-runs/2026-08-03-1657-cross-platform-subagent-plan.md` | 4143 | 4143 | historical | INFERRED |
| `docs/agent-runs/2026-08-03-2200-nebula-subagent-compatibility.md` | 4159 | 4159 | historical | INFERRED |
| `docs/skill-maturity-standard.md` | 4239 | 4239 | mixed | VERIFIED |
| `docs/superpowers/plans/2026-07-19-product-reverse-engineering-design.md` | 5518 | 5518 | historical | INFERRED |
| `docs/superpowers/plans/2026-07-19-product-reverse-engineering.md` | 21512 | 21512 | historical | INFERRED |
| `docs/superpowers/plans/2026-08-03-cross-platform-subagent-optimization.md` | 10860 | 10860 | historical | INFERRED |
| `drive-motivation/SKILL.md` | 13505 | 13505 | domain | INFERRED |
| `drive-motivation/references/applications.md` | 17021 | 17021 | domain | INFERRED |
| `drive-motivation/references/autonomy.md` | 12915 | 12915 | domain | INFERRED |
| `drive-motivation/references/case-studies.md` | 14314 | 14314 | domain | INFERRED |
| `drive-motivation/references/extrinsic-rewards.md` | 14983 | 14983 | domain | INFERRED |
| `drive-motivation/references/mastery.md` | 14755 | 14755 | domain | INFERRED |
| `drive-motivation/references/purpose.md` | 14774 | 14774 | domain | INFERRED |
| `drive-motivation/references/type-i.md` | 15984 | 15984 | domain | INFERRED |
| `essence-commit/SKILL.md` | 2354 | 2354 | domain | INFERRED |
| `essence-doc/SKILL.md` | 2337 | 2337 | domain | INFERRED |
| `essence-pr/SKILL.md` | 1912 | 1912 | domain | INFERRED |
| `essence/SKILL.md` | 5071 | 5071 | domain | INFERRED |
| `essence/commands/essence-commit.md` | 287 | 287 | domain | INFERRED |
| `essence/commands/essence-doc.md` | 361 | 361 | domain | INFERRED |
| `essence/commands/essence-pr.md` | 308 | 308 | domain | INFERRED |
| `essence/commands/essence.md` | 418 | 418 | domain | INFERRED |
| `fleet-audit-patterns/SKILL.md` | 2523 | 2523 | domain | VERIFIED |
| `gamification-loops/SKILL.md` | 2744 | 2744 | domain | INFERRED |
| `gamification-loops/references/patterns.md` | 8112 | 8112 | domain | INFERRED |
| `gamification-loops/references/sharp_edges.md` | 6907 | 6907 | domain | INFERRED |
| `gamification-loops/references/validations.md` | 2340 | 2340 | domain | INFERRED |
| `gamification/SKILL.md` | 8223 | 8223 | domain | INFERRED |
| `gamification/frameworks.md` | 2951 | 2951 | domain | INFERRED |
| `gamification/mechanics.md` | 4426 | 4426 | domain | INFERRED |
| `go-defensive/SKILL.md` | 6409 | 6409 | domain | VERIFIED |
| `go-defensive/references/BOUNDARY-COPYING.md` | 2198 | 2198 | domain | PARTIAL |
| `go-defensive/references/GLOBAL-STATE.md` | 4314 | 4314 | domain | PARTIAL |
| `go-defensive/references/MUST-FUNCTIONS.md` | 2754 | 2754 | domain | INFERRED |
| `go-defensive/references/PANIC-RECOVER.md` | 4444 | 4444 | domain | INFERRED |
| `go-defensive/references/TIME-ENUMS-TAGS.md` | 1823 | 1823 | domain | PARTIAL |
| `hooked-ux/SKILL.md` | 14834 | 14834 | domain | INFERRED |
| `hooked-ux/references/case-studies.md` | 11013 | 11013 | domain | INFERRED |
| `hooked-ux/references/ethical-boundaries.md` | 9663 | 9663 | domain | INFERRED |
| `hooked-ux/references/habit-testing.md` | 6917 | 6917 | domain | INFERRED |
| `hooked-ux/references/neuroscience-foundations.md` | 7893 | 7893 | domain | INFERRED |
| `hooked-ux/references/product-applications.md` | 10166 | 10166 | domain | INFERRED |
| `hooked-ux/references/rewards.md` | 7746 | 7746 | domain | INFERRED |
| `hooked-ux/references/triggers.md` | 5992 | 5992 | domain | INFERRED |
| `human-design-gene-keys/README.md` | 5097 | 5097 | domain | INFERRED |
| `human-design-gene-keys/SKILL.md` | 7040 | 7040 | domain | INFERRED |
| `human-design-gene-keys/references/research-workflow.md` | 13756 | 13756 | domain | INFERRED |
| `human-design-gene-keys/references/tensions.md` | 3792 | 3792 | domain | INFERRED |
| `human-design-gene-keys/templates/chart-input.md` | 4844 | 4844 | domain | INFERRED |
| `improve/SKILL.md` | 3594 | 3594 | domain | INFERRED |
| `improve/examples/001-extract-shadow-config-resolution.md` | 8734 | 8734 | domain | INFERRED |
| `improve/references/audit-playbook.md` | 13343 | 13343 | domain | INFERRED |
| `improve/references/closing-the-loop.md` | 7317 | 7317 | domain | INFERRED |
| `improve/references/plan-template.md` | 8493 | 8493 | domain | INFERRED |
| `intake-implementation-workflow/SKILL.md` | 1487 | 1487 | domain | INFERRED |
| `ios-rendering-protocol/SKILL.md` | 4355 | 4355 | domain | INFERRED |
| `linkedin-lead-gen-outreach/SKILL.md` | 5337 | 5337 | domain | INFERRED |
| `markdown-mode-router/SKILL.md` | 2156 | 2156 | domain | INFERRED |
| `meeting-to-action/SKILL.md` | 2394 | 2394 | domain | INFERRED |
| `microinteractions/SKILL.md` | 15984 | 15984 | domain | INFERRED |
| `microinteractions/references/case-studies.md` | 19262 | 19262 | domain | INFERRED |
| `microinteractions/references/feedback-patterns.md` | 16598 | 16598 | domain | INFERRED |
| `microinteractions/references/loops-modes.md` | 14213 | 14213 | domain | INFERRED |
| `microinteractions/references/rules-and-state.md` | 15071 | 15071 | domain | INFERRED |
| `microinteractions/references/signature-moments.md` | 14333 | 14333 | domain | INFERRED |
| `microinteractions/references/trigger-design.md` | 12529 | 12529 | domain | INFERRED |
| `mobile-forensics/SKILL.md` | 5577 | 5577 | domain | INFERRED |
| `model-cost-estimator/SKILL.md` | 736 | 736 | domain | VERIFIED |
| `nextjs-nebula-miniapp/SKILL.md` | 15528 | 15528 | domain | INFERRED |
| `owasp-top-10/SKILL.md` | 5544 | 5544 | domain | INFERRED |
| `owasp-top-10/references/assessment-workflow.md` | 10917 | 10917 | domain | INFERRED |
| `owasp-top-10/references/authentication-failures.md` | 1396 | 1396 | domain | INFERRED |
| `owasp-top-10/references/broken-access-control.md` | 2000 | 2000 | domain | INFERRED |
| `owasp-top-10/references/cryptographic-failures.md` | 1977 | 1977 | domain | INFERRED |
| `owasp-top-10/references/injection.md` | 1974 | 1974 | domain | INFERRED |
| `owasp-top-10/references/insecure-design.md` | 1968 | 1968 | domain | INFERRED |
| `owasp-top-10/references/integrity-failures.md` | 1275 | 1275 | domain | INFERRED |
| `owasp-top-10/references/logging-monitoring.md` | 1560 | 1560 | domain | INFERRED |
| `owasp-top-10/references/prevention-strategies.md` | 2896 | 2896 | domain | INFERRED |
| `owasp-top-10/references/security-misconfiguration.md` | 1710 | 1710 | domain | INFERRED |
| `owasp-top-10/references/ssrf.md` | 1755 | 1755 | domain | INFERRED |
| `owasp-top-10/references/vulnerable-components.md` | 805 | 805 | domain | INFERRED |
| `product-clone-research/SKILL.md` | 5393 | 5393 | domain | INFERRED |
| `product-reverse-engineering/SKILL.md` | 9685 | 9685 | domain | INFERRED |
| `product-reverse-engineering/references/routing-contract.md` | 7165 | 7165 | domain | INFERRED |
| `product-reverse-engineering/tests/routing-cases.md` | 4586 | 4586 | domain | INFERRED |
| `prompt-technique-router/SKILL.md` | 2350 | 2350 | domain | INFERRED |
| `qmd/SKILL.md` | 1273 | 1273 | domain | INFERRED |
| `qmd/references/mcp-setup.md` | 1994 | 1994 | domain | INFERRED |
| `repo-settings-bootstrap/SKILL.md` | 12061 | 12061 | domain | INFERRED |
| `resume-ats-pdf-optimizer/SKILL.md` | 4934 | 4934 | domain | INFERRED |
| `resume-ats-pdf-optimizer/test-runs/2026-04-18-dani-roxberry-pathstream-image-test.md` | 4534 | 4534 | historical | INFERRED |
| `senior-devops/SKILL.md` | 7129 | 7129 | domain | INFERRED |
| `skill-router-v2/SKILL.md` | 11687 | 11760 | domain | PARTIAL |
| `tdd-workflows-tdd-cycle/SKILL.md` | 8955 | 8955 | domain | INFERRED |
| `teaching-lesson-plan/SKILL.md` | 5229 | 5229 | domain | INFERRED |
| `web-scraper/SKILL.md` | 31428 | 31428 | domain | INFERRED |

Table files: 123. Bytes now: 832684. Bytes at main for tracked paths in this table: 832270.
All tracked markdown at main: 123 files, 832518 bytes.
