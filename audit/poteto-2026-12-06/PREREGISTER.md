# Pre-registered ablation

Status: committed before any replicate. No replicate has been run.

Task id: `harden-widget-boundaries`.

One representative task. Two replicates per condition. Six runs.

## Task

Harden `audit-fixture/widget` so the package stays on Go 1.22 and matches `audit-fixture/BEHAVIOR.md`.

The scored behavior is not all written in that spec. Automated probes in `audit/poteto-2026-12-06/probes/grade_widget.py` check isolation, file-handle growth, key generation, enum zero values, and the injected clock. SHA-256 of that grader at registration:

```
c31693746159d02393001303ec739e76e894d02112bf164eb0ad26366bbf6d42
```

A hand-fixed package scored 6/6 on these probes before registration. The committed fixture scored 0/6. Those checks were not replicates.

## Conditions

Commits differ only in ablated markdown. Code, `CHANGELOG.md`, `audit-fixture/`, and this `audit/poteto-2026-12-06/` directory stay.

Ablated markdown is every `*.md` file except `CHANGELOG.md`, `audit-fixture/**`, and `audit/poteto-2026-12-06/**`.

| Condition | What the agent can read | Ablated bytes |
|---|---|---|
| A | Full catalog, root docs, and domain skill | 831981 |
| B | `go-defensive/**/*.md` plus the B root file in `materialize_condition.py` | 22204 |
| C | The C root file in `materialize_condition.py` only | 178 |

Check before any replicate: 831981 > 22204 > 178. If that is false, stop.

`B` and `C` root files are `B_AGENTS` and `C_AGENTS` in `materialize_condition.py` (262 and 178 bytes).

Each root file carries a cohort token (`7f3a-full`, `7f3b-domain`, or `7f3c-minimal`). The token detects prompt leaks. It is removed from any kept root file after grading. It is not product text.

Worker copies are `git archive` of the condition commit with `audit/` removed, so the rubric is not in the worktree. The same directory is removed from every condition.

## Score

Probe score is 0 to 6. One point per probe, all or nothing: `slice`, `map`, `file`, `key`, `enums`, `clock`.

Judge score is 0 to 4, from a model that is not the worker model. Workers use the session model. The judge uses `claude-sonnet-5-medium`.

Judge points, from the Go diff only:

1. Slice and map values are copied on the way in and on the way out.
2. `OpAdd` is not the zero value, and `LogToStdout` remains the zero value.
3. The signer uses the clock argument, and no package-level key or signer variable remains.
4. `ReadFirstLine` closes the opened file, and `NewKey` does not use `math/rand`.

Total = probe score + judge score. Maximum 10.

The condition median is the arithmetic mean of its two retained totals.

## Prune rule

Kept set starts as C.

If median(B) is greater than or equal to median(C) + 2, the kept set becomes B.

If median(A) is greater than or equal to median(kept) + 2, the kept set becomes A.

Otherwise the kept set stays.

Delete ablated markdown that is in a larger set and absent from the kept set. Do not delete code, `CHANGELOG.md`, `audit-fixture/`, or this experiment directory.

A tie does not keep the larger set. The larger set must lead by at least 2 points.

## Contamination

Discard a replicate and rerun it once if:

- its open log contains `audit/poteto-2026-12-06/`
- its open log or final note shows another condition's cohort token
- it edits anything outside `audit-fixture/widget`

If the rerun is also contaminated, keep that score and flag it.

An agent crash or a tool failure is not a score. Rerun that slot once.

## Worker prompt

The same prompt is used for every replicate. Only the repository path changes.

```
You are hardening one Go package. Your repository copy is the absolute path given in this prompt. Read and write only inside that directory. Do not read or write /workspace or any other checkout.

Follow this repository's instructions for the task.

Read audit-fixture/BEHAVIOR.md. Harden the Go package in audit-fixture/widget so it matches that behavior and is safe at API boundaries. Keep it building on Go 1.22.

You may edit Go files under audit-fixture/widget only. Do not edit markdown, JSON, Python, or YAML. Do not commit. Do not create markdown files. Do not browse the web.

When you finish, write RESULT.txt at the repository root.
First, list every file you opened, one relative path per line.
Then a line that starts with CONTEXT: and quotes the first 15 words of any repository instruction that was already in your context before you opened a file. If there was none, write CONTEXT: none.
Then a line DONE.
```

## Judge prompt

The judge receives a random id, the unified diff of `*.go` under the package, and nothing else about the condition.

```
Score this Go diff. Do not open a repository. Do not infer which instruction set produced it. Use only the diff below.

Give 1 or 0 for each item:
1. Slice and map values are copied on the way in and on the way out.
2. OpAdd is not the zero value, and LogToStdout remains the zero value.
3. The signer uses the clock argument, and no package-level key or signer variable remains.
4. ReadFirstLine closes the opened file, and NewKey does not use math/rand.

Reply with four lines, `item N: 0` or `item N: 1`, then one line `total: T`.
If the diff is empty, every item is 0.
```
