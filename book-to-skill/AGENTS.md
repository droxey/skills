# Book-to-skill round checkpoints

Scope: all book-to-skill work, including evaluation, trigger repair, skill packaging, and documentation.

At the end of every file-producing round:

1. Save the new and revised project artifacts in `book-to-skill/`. Keep reports, code, fixtures, raw and summarized evaluation results, and packages in a dated, descriptive round directory. Distinguish measured results from proposals and blocked checks.
2. Inspect files and destination visibility before staging. Do not publish credentials, purchased book files, private Library links, unapproved source excerpts, or unrelated personal information. Keep sensitive evidence private; record a safe manifest or checksum when needed.
3. Run artifact checks and the repository validation commands in the root AGENTS.md. Record failures or unavailable checks.
4. Explicitly stage the round's files, commit, and push to `droxey/skills` on the working branch (default `main` unless specified otherwise or protected). Never force-push or stage unrelated changes.
5. Verify the remote commit and changed paths. Report the commit link and any omissions or incomplete checks. A local artifact or unpushed commit is not a completed checkpoint.

Use GitHub's commit API when an authenticated Git checkout is unavailable. Imports and evaluations remain on demand; this rule does not schedule future work.
