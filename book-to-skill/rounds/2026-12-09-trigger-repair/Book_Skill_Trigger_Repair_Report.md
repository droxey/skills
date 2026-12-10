# Book Skill trigger repair
**Status: proposed metadata changes; not installed. Live Jev rerun and ChatGPT runtime activation unverified.**
December 9, 2026 (America/New_York)
## 1. Observed historical baseline
Recovered the raw 117-answer Jev 1.14.0 response file. The expected labels are reconstructed from the original case order (one task, one substantive discussion and one incidental mention per skill). The direct cases all matched in the original run. The historical responses contain 39 distinct direct targets, 20 batches and 117 unique question IDs.
| Category | Correct | Incorrect | Accuracy | Proposed release gate |
|---|---:|---:|---:|---:|
| Direct requests | 39/39 | 0 | 100.0% | 100% |
| Subject discussion | 32/39 | 7 | 82.1% | 95% or higher |
| Incidental mention | 27/39 | 12 | 69.2% | 95% or higher |
| Overall | 98/117 | 19 | 83.8% | 95% or higher |
The original false-activation rate was 12/39 (30.8%). The gates are proposed thresholds, not measured results. With 39 cases per category, 95% means at least 38 correct responses. Confidence from Jev is confidence in the chosen classification, not an empirical probability of ChatGPT invoking a skill.
### Every historical routing error
| Case | Category | Intended skill or no skill | Jev selection | Confidence |
|---|---|---|---|---:|
| q4 | discussion | audit-agent-repository-charters (topic: audit-agent-repository-charters) | apply-developer-experience | 66% |
| q11 | passing_mention | none (topic: choose-web-rendering-patterns) | choose-web-rendering-patterns | 69% |
| q17 | passing_mention | none (topic: coach-everyday-prompt-repair) | coach-everyday-prompt-repair | 62% |
| q19 | discussion | coach-python-output-puzzles (topic: coach-python-output-puzzles) | trace-go-values | 45% |
| q29 | passing_mention | none (topic: design-go-generic-constraints) | design-go-generic-constraints | 51% |
| q32 | passing_mention | none (topic: design-node-archive-job) | design-node-archive-job | 77% |
| q35 | passing_mention | none (topic: design-professional-prompt-workflows) | design-professional-prompt-workflows | 73% |
| q44 | passing_mention | none (topic: diagnose-node-stream-flow) | diagnose-node-stream-flow | 52% |
| q61 | discussion | map-developer-friction (topic: map-developer-friction) | plan-an-effective-workweek | 75% |
| q65 | passing_mention | none (topic: model-haskell-workflows) | model-haskell-workflows | 66% |
| q71 | passing_mention | none (topic: plan-an-effective-workweek) | plan-an-effective-workweek | 65% |
| q79 | discussion | prepare-developer-fit-interview (topic: prepare-developer-fit-interview) | elicit-workflow-requirements | 50% |
| q83 | passing_mention | none (topic: reflect-on-code-review) | reflect-on-code-review | 87% |
| q89 | passing_mention | none (topic: review-http-action-methods) | review-http-action-methods | 61% |
| q98 | passing_mention | none (topic: scope-a-practical-nonfiction-book) | scope-a-practical-nonfiction-book | 86% |
| q100 | discussion | select-object-design-patterns (topic: select-object-design-patterns) | none | 41% |
| q103 | discussion | sketch-technical-changes (topic: sketch-technical-changes) | instrument-product-flows | 46% |
| q106 | discussion | teach-node-request-routing (topic: teach-node-request-routing) | diagnose-node-stream-flow | 88% |
| q107 | passing_mention | none (topic: teach-node-request-routing) | teach-node-request-routing | 55% |

## 2. Proposed description repairs
The 22 edits address all 18 affected targets and four additional competing skills. Keep the current skill names, instructional bodies, references and assets unchanged. The existing catalog snapshot is the comparison baseline for the next paired run; the exact historical metadata bytes were not recovered and some currently visible descriptions already contain refinements. Thus the next paired run must not substitute the historical 98/117 for the fresh before result.
All candidates have explicit intent-based exclusions for text-only copyediting, translation, sorting, quotation or formatting. Positive routing includes substantive conceptual questions as well as direct task requests. The remaining 20 candidates in the 42-choice historical catalog are unchanged.
### Exact before and proposed after descriptions

#### `apply-developer-experience`
**Reason:** competing selection on audit-agent-repository-charters.
**Current visible description:** Apply Nordic APIs' Developer Experience book to audit, design, and improve APIs and developer-facing tools. Use for API discovery, onboarding, quickstarts, documentation, sandboxes, SDKs, developer portals, support, developer marketing, DX ownership, adoption metrics, governance, and consistency reviews. Turn findings into practical changes, measurable checks, and clear STE80 prose. Adapt the methods to CLIs, libraries, repositories, and internal platforms when relevant.
**Proposed description:** Apply Nordic APIs' Developer Experience methods to improve APIs and developer-facing tools: discovery, onboarding, quickstarts, documentation, sandboxes, SDKs, portals, support, marketing, adoption, governance and consistency. Answer practical questions about a developer's first successful request, usability or integration friction. Adapt to CLIs, libraries, repositories and internal platforms. Propose measurable changes in STE80 prose. Prefer the repository-charter audit for why a coding agent ignores AGENTS.md or imitates legacy code, and developer-friction mapping for prioritizing an internal DX roadmap from observations. Do not activate for wording-only edits, translation, sorting or quoted mentions of developer experience.

#### `audit-agent-repository-charters`
**Reason:** discussion missed: apply-developer-experience.
**Current visible description:** Audit a repository where coding agents repeatedly produce overbroad diffs, imitate legacy conventions or ignore local rules. Diagnose charter, harness and orchestration failures, including ineffective checks, unbounded retries, duplicate work after resume, partial effects and unclear decision authority. Explain how local instructions, conflicting examples and repository conventions influence a coding agent’s choices.
**Proposed description:** Audit coding-agent instructions, repository examples, harness and orchestration when an agent ignores local rules, copies obsolete patterns, changes too much, retries without bounds, resumes duplicate work, leaves partial effects, or lacks decision authority. Also explain why a coding agent follows nearby examples rather than AGENTS.md, how conflicting local instructions influence it, or how to prove repository guardrails work. Diagnose the repository-level cause, not general API onboarding or human developer productivity. Do not activate for copying, editing, translating, sorting or merely discussing the title of a repository charter.

#### `choose-web-rendering-patterns`
**Reason:** passing_mention missed: choose-web-rendering-patterns.
**Current visible description:** Choose rendering, component and loading patterns for a JavaScript or React page given its data freshness, personalization and interaction needs. Apply when the user wants help with the subject itself. Skip mentions used only as text to copyedit, translate, organize or quote.
**Proposed description:** Choose or explain rendering, component and loading strategies for JavaScript or React pages: data freshness, caching, server versus client rendering, personalization, hydration, streaming, interaction readiness and access changes. Use for substantive questions such as why visible controls are not yet interactive or how to render private content. Do not activate when rendering terms occur only in text to copyedit, translate, summarize as meeting notes, organize, quote or reformat. This is a rendering architecture skill, not a visual redesign request.

#### `coach-everyday-prompt-repair`
**Reason:** passing_mention missed: coach-everyday-prompt-repair.
**Current visible description:** Teach a beginner to design, test and repair everyday AI prompts. Use for a one-prompt repair, open or sequential questioning, responsible domain-specific prompting, or a practice portfolio.
**Proposed description:** Teach a beginner to design, test or repair an everyday AI prompt. Use for a single request that yields invented details, unclear wording or incomplete answers; explain why a prompt failed, compare alternatives, practice open or sequential questions, responsible domain prompting or a practice portfolio. Prefer professional prompt workflows for reusable team handoffs and regression fixtures. Do not activate when the user merely wants a sentence about prompts copied, translated, corrected, sorted, labeled or quoted rather than help with the prompt itself.

#### `coach-python-output-puzzles`
**Reason:** discussion missed: trace-go-values.
**Current visible description:** Teach Python code reading through short original predict-the-output puzzles, immediate feedback and a targeted follow-up. Use for brief practice in slicing, loops, collections or function behavior. Use for teaching questions about how learners can predict or hand-trace Python expressions before running them.
**Proposed description:** Teach Python code reading with original predict-the-output puzzles, immediate feedback and a targeted follow-up. Use for substantive teaching questions about how learners hand-trace Python expressions, predict slices, loops, collections or functions before running code, or explain a learner's unexpected output. Keep the exercise in Python; do not confuse Python slicing with Go backing-array aliasing. Do not activate when Python puzzle vocabulary appears only in text to translate, copyedit, sort, quote or format.

#### `design-go-generic-constraints`
**Reason:** passing_mention missed: design-go-generic-constraints.
**Current visible description:** Design or debug a Go generic API by deriving its constraint from its operations and verifying intended type arguments.
**Proposed description:** Design, debug or explain Go generic API constraints by deriving permitted operations and verifying intended type arguments. Use for type sets, underlying types, tilde constraints, comparable, named types, inference and compile-time rejection of a generic function. Distinguish generic type constraints from runtime Go comparisons or ordinary slice aliasing. Do not activate for copyediting, translating, sorting, tagging or quoting text that merely mentions Go generics or type constraints.

#### `design-node-archive-job`
**Reason:** passing_mention missed: design-node-archive-job.
**Current visible description:** Plan a repeatable Node.js CLI job for archives, template builds or other file automation. Verify success and retries against local fixtures.
**Proposed description:** Plan, debug or explain a repeatable Node.js CLI job for ZIP or other archives, template builds and file automation. Use for file traversal, completion, safe outputs, retries, missing input, validation and local fixtures; answer questions about when an archive job can safely be marked successful. Prefer stream diagnostics for an underlying backpressure bug without a file automation goal. Do not activate for text-only edits, translation, sorting, quoting or organizing filenames or archive-job labels.

#### `design-professional-prompt-workflows`
**Reason:** passing_mention missed: design-professional-prompt-workflows.
**Current visible description:** Design reusable prompt templates or a staged prompt workflow for repeatable professional deliverables. Use when a team needs a handoff, validation rule, or regression fixture.
**Proposed description:** Design or evaluate reusable prompt templates and staged professional AI workflows for repeated deliverables. Use for team handoffs, validation rules, evidence contracts, regression fixtures and discussion of how to make a recurring prompt reliable. Prefer everyday prompt repair for a single beginner's prompt. Do not activate for copyediting, translating, sorting, quoting or reformatting material that mentions prompt workflows without asking for help with their design.

#### `diagnose-node-stream-flow`
**Reason:** passing_mention missed: diagnose-node-stream-flow; competing selection on teach-node-request-routing.
**Current visible description:** Diagnose Node.js stream and asynchronous I/O behavior, including backpressure, buffer ownership, completion, callbacks and errors.
**Proposed description:** Diagnose or explain Node.js readable/writable streams and asynchronous I/O when backpressure, drain, buffer ownership, memory growth, pipeline completion, callbacks, aborts or errors are the issue. Use for a slow sink, a write returning false, premature completion or unsafe chunk handling. For beginner HTTP server routing and why one awaited request can finish after another, prefer teach-node-request-routing unless stream behavior is the actual issue. Do not activate for text-only editing, translation, sorting, labeling or quotation of stream terms.

#### `elicit-workflow-requirements`
**Reason:** competing selection on prepare-developer-fit-interview.
**Current visible description:** Plan a requirements interview, observation or modeling workshop and turn discovery notes into traceable, reviewable requirements candidates.
**Proposed description:** Plan or explain requirements discovery: interview stakeholders about a business process, observe work, model a workflow, resolve conflicting needs and turn evidence into traceable reviewable requirements. Use when a requested feature may not reflect an actual need. Prefer the developer-fit interview for questions a job candidate asks an engineering manager about hiring, culture or build-versus-buy. Do not activate for copyediting, translating, sorting or quoting interview or requirements terminology.

#### `instrument-product-flows`
**Reason:** competing selection on sketch-technical-changes.
**Current visible description:** Design instrumentation for a user journey when conversion changes, a release regresses, or a queue appears idle. Connect product events to service measurements and a decision.
**Proposed description:** Design or explain product instrumentation for a user journey, conversion change, release regression, retry or apparently idle queue. Connect product events and service measurements to a decision; distinguish idle from stalled and missing events from failed outcomes. Prefer technical sketching when the requested outcome is a diagram, staged migration view or whiteboard explanation rather than a measurement plan. Do not activate for text-only editing, translation, sorting or quoting instrumentation terms.

#### `map-developer-friction`
**Reason:** discussion missed: plan-an-effective-workweek.
**Current visible description:** Turn observed developer friction into a measurable developer-experience roadmap.
**Proposed description:** Turn observed friction in developers' work into a measurable DX roadmap. Use for onboarding observations, internal tools and processes, blocked or repeated tasks, prioritizing rare but critical developer journeys, deciding which friction to remove first and measuring improvement. Distinguish team/system-level developer experience from scheduling an individual's week. For a specific API quickstart or portal audit, prefer apply-developer-experience. Do not activate when developer friction appears only in material to edit, translate, sort or quote.

#### `model-haskell-workflows`
**Reason:** passing_mention missed: model-haskell-workflows.
**Current visible description:** Model a multi-step Haskell job runner and isolate its IO for testing.
**Proposed description:** Model or explain a multi-step Haskell job runner: represent valid states and transitions, separate pure decisions from the IO interpreter and design tests without network or filesystem effects. Use for substantive Haskell workflow questions, including where purity ends and IO begins. Do not activate for grammar, possessive punctuation, translation, sorting, formatting or quoting sentences that happen to mention a Haskell workflow, presentation or job runner.

#### `plan-an-effective-workweek`
**Reason:** passing_mention missed: plan-an-effective-workweek; competing selection on map-developer-friction.
**Current visible description:** Turn competing workplace commitments into a feasible schedule, a short project brief, and a plan for interruptions, repeatable routines, workplace feedback, and development toward a target role.
**Proposed description:** Turn an individual's competing workplace commitments into a feasible schedule, brief, routines, interruption plan, feedback and development toward a target role. Use for personal weekly planning, workload triage and questions about protecting focus or fitting review work around meetings. Prefer map-developer-friction for prioritizing systemic developer pain across a team or roadmap, and personal Kanban for an experiment limiting work in progress. Do not activate for editing, translating, sorting, quoting or formatting an existing calendar label or agenda without a planning request.

#### `prepare-developer-fit-interview`
**Reason:** discussion missed: elicit-workflow-requirements.
**Current visible description:** Prepare a programmer for a two-way interview or career decision, including portfolio evidence, build-or-adopt tradeoffs, recruiter submissions and comparing offers.
**Proposed description:** Prepare or discuss a programmer's two-way job interview and career fit: portfolio evidence, recruiter submissions, comparing offers and questions for an engineering manager about culture, technical decision-making, build versus buy and how the team works. Use for evaluating whether an employer or role fits the candidate, even when the question is phrased conversationally. Not a business-process requirements interview. Do not activate for wording-only edits, translation, sorting, labeling or quoted interview terms.

#### `reflect-on-code-review`
**Reason:** passing_mention missed: reflect-on-code-review.
**Current visible description:** Help a programmer respond to difficult feedback, mentor a colleague or reflect on work pressure using practices adapted from The Zen Programmer.
**Proposed description:** Help a programmer respond to difficult code-review feedback, mentor a colleague or reflect on work pressure using The Zen Programmer's practices. Use for substantive questions about reviewer tone, defensiveness, separating a code issue from personal judgment, giving actionable feedback or mentoring. Do not activate to copyedit, translate, sort, quote or reformat a comment or agenda item merely about code review, unless the user asks for help with the interpersonal review itself.

#### `review-http-action-methods`
**Reason:** passing_mention missed: review-http-action-methods.
**Current visible description:** Review existing verb-ending API paths against the RESTful Dictionary and HTTP method semantics. Use when an API designer asks which method fits a named action on a resource.
**Proposed description:** Review or explain which HTTP method fits a named resource action or verb-ending API path using RESTful Dictionary and HTTP semantics: safety, idempotence, state changes, retries and effects. Use for questions about whether an action verb in a URL implies GET, POST, PUT, PATCH or DELETE. Do not activate for spelling, capitalization, grammar, translation, sorting, quoting or formatting text that merely includes HTTP verbs, endpoint names or REST terminology.

#### `scope-a-practical-nonfiction-book`
**Reason:** passing_mention missed: scope-a-practical-nonfiction-book.
**Current visible description:** Assess a short practical nonfiction idea, test its economics, and turn a viable reader promise into a chapter and evidence plan for a solo publisher.
**Proposed description:** Assess a short practical nonfiction idea for a solo publisher. Discuss whether evidence supports a reader promise, test economics and viability, and turn a viable promise into a chapter and evidence plan. Use for questions about what belongs in the book, whether it should be written, what readers will learn and what proof is needed. Do not activate to copyedit, translate, sort, quote or format a book title, existing bibliography or agenda that merely mentions nonfiction publishing.

#### `select-object-design-patterns`
**Reason:** discussion missed: none.
**Current visible description:** Select and apply an object design pattern from a concrete change pressure or coupling problem.
**Proposed description:** Select, explain or compare an object design pattern in response to concrete change pressure or coupling. Use when discussing whether Strategy fits interchangeable algorithms, a factory fits variable creation, an observer fits notification, or another pattern isolates a changing responsibility. Explain tradeoffs and application even for a conversational question, not just an implementation request. Do not activate for text-only edits, translation, sorting, quoting or formatting pattern names.

#### `sketch-technical-changes`
**Reason:** discussion missed: instrument-product-flows.
**Current visible description:** Plan or revise a technical whiteboard diagram for a specific audience, including staged system changes and monochrome readability.
**Proposed description:** Plan or revise a technical whiteboard sketch for a particular audience. Use for questions about diagram views, what should appear in before, interim or after states, migration cutover, concurrency, component boundaries, and what remains legible in a monochrome photo. Prefer this skill when the deliverable or decision is the representation of a technical change rather than measurement instrumentation. Do not activate for editing, translating, sorting or quoting a diagram title, agenda item or unrelated technical text.

#### `teach-node-request-routing`
**Reason:** discussion missed: diagnose-node-stream-flow; passing_mention missed: teach-node-request-routing.
**Current visible description:** Teach a beginner how to connect a Node.js HTTP server, router and asynchronous request handler through a small local example, including the progression from a text form to a multipart upload.
**Proposed description:** Teach or explain beginner Node.js HTTP servers, routers and asynchronous request handlers: method/path matching, callbacks, response ownership, asynchronous database or file waits, overlapping requests, why a later request can complete first, and progression from text forms to multipart upload. Use for teaching questions and conceptual discussion of request lifecycles, not only requests to build lessons. Prefer stream diagnostics for actual backpressure, drain or buffer bugs. Do not activate for text-only copyediting, translation, sorting, labeling or quotation of Node routing terms.

#### `trace-go-values`
**Reason:** competing selection on coach-python-output-puzzles.
**Current visible description:** Diagnose unexpected slice mutations and concurrent channel shutdown in Go code.
**Proposed description:** Diagnose or explain unexpected slice mutations, backing-array aliasing, append capacity and concurrent channel shutdown in Go code. Use for reasoning about Go slice storage, sends, closes and ownership. Do not use for Python slice expressions or beginner Python predict-the-output puzzles; prefer coach-python-output-puzzles for those. Do not activate for wording-only edits, translation, sorting, quoting or formatting Go terminology.

## 3. Fresh paired evaluation
`fresh-cases.json` contains 117 unique new prompts, three for each of the 39 book-derived skills and conversion workflow. The negative cases vary their requested transformations rather than repeating the same agenda-sorting template. Use the same prompts, same candidate order, same pinned Jev version and same rubric in both runs. Expected labels are withheld from the request payload; they are used after scoring. `prepared/` contains the 40 unsubmitted request bodies (20 per variant).
For each case record model ID, selected skill, confidence, expected-label probability and correctness. Compare task recall, discussion recall, incidental false positives and overall accuracy on the paired corpus. Inspect both the actual errors and the confidence of competing choices. A correct top choice with weak confidence remains a review candidate.
The official TypeSafe API endpoint and choice-question schema are documented at https://docs.typesafe.ai/models and https://api.typesafe.ai/openapi.json. Run `python run_jev.py --live --output live-run` only with the existing securely configured `TYPESAFE_API_KEY`. No new request was sent here: the live run stopped at missing credentials. No new Jev charges were incurred.
## 4. Actual ChatGPT activation test
This is independent of Jev. Use a clean chat with the same model/effort and available skills for each case. Before installing changes, capture observed skill activation from the current version. After installing the approved complete revised skills, repeat the same prompts in new clean chats. Record which skill actually opened, not merely whether the answer looked as though it used one. `runtime-observations.json` is the empty, unmeasured result template.
Test at minimum all 117 prompts before and after. Record the product, model, effort, date, skill revision/digest, actual skill reads or observable activation indicators, and result. For no-skill cases, do not infer a pass from a well-written answer: evidence must establish the absence of an unrelated domain-skill invocation. Mark unknown when runtime visibility is unavailable. A single run per prompt is a regression sample, not calibrated activation probability. Repeat varied cases in fresh chats to estimate real-world rates.
This session cannot create fresh ChatGPT conversations or observe their runtime traces; the connected browser returned an originating-context error. The installed skill catalog can be read, but no write or install action is exposed here. No live skill has been changed.
## 5. Validation performed here
- Reconciled all 117 raw historical answers and all 19 errors.
- Validated 42 unique candidates, 22 proposed metadata changes and 117 unique fresh prompts. Every changed description fits the skill validator length limit.
- Ran the official skill packager against 22 **synthetic** complete skill-folder fixtures. Verified unchanged instructional bodies and resources, ZIP contents and stale-metadata rejection. This did not package or install the original book skills.
- Exercised Jev request generation and response parsing using synthetic results, including rejection of missing responses and wrong model versions. These fixture outputs are not evaluator results.
- Attempted live execution; stopped without contacting Jev because the API credential is unavailable.
## 6. Before/after status
| Metric | Historical measured | Fresh before | Fresh after | Actual activation after |
|---|---:|---|---|---|
| Direct | 39/39 | Not run | Not run | Not tested |
| Discussion | 32/39 | Not run | Not run | Not tested |
| Ignore passing mention | 27/39 | Not run | Not run | Not tested |
| Overall | 98/117 | Not run | Not run | Not tested |
No improvements are claimed until measured. The user authorized Jev spending for the on-demand audit, not recurring evaluations.
