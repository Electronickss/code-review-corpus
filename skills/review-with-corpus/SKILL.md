---
name: review-with-corpus
description: Use when reviewing a diff, PR, or code changes and you want evidence-backed findings grounded in the code-review-corpus. Selects relevant corpus entries, checks the change against them, and reports findings keyed by corpus plugin key.
---

# Review with corpus

Use the code-review-corpus as the rule source. Do not invent corpus keys or evidence.

## Inputs

- A diff, PR number/URL, file list, or code snippet to review
- Optional: language (`rust` today), category/severity filters, focus areas

Repo root: `/Users/nick/git/code-review-corpus`

## Workflow

1. **Identify scope**
   - If given a PR: `gh pr view <n> --json number,title,body,files` and `gh pr diff <n>`.
   - If given local changes: `git diff --name-only` / `git diff`.
   - Note languages and touched subsystems (async, unsafe, io, traits, tests, etc.).

2. **Select relevant entries**
   - Load `index.json` for the candidate set; filter by language, then by category/signals that match the diff.
   - Read only the selected YAML files from `plugins/<language>/` (do not bulk-load everything unless the diff is broad).
   - Prefer high/critical entries when time is limited; do not skip a relevant critical check.

3. **Evaluate**
   - For each selected entry, apply `what_to_look_for` and `signals` to the actual diff/code.
   - Record one of: `hit` (likely issue), `needs-context` (plausible but cannot confirm), `pass` (checked, no issue), or `not-applicable`.
   - A `hit` must cite the concrete code location and explain the failure mode using `why_it_matters`.

4. **Report**
   - Keep output compact and actionable.
   - For each hit/needs-context:
     - `key` (corpus key)
     - location (`file:line`)
     - finding (what the code does)
     - risk (from why_it_matters, specific)
     - suggested fix (aligned with `how_they_fixed_it` / `fix_pattern` when present)
     - evidence ref: include the corpus PR URL(s) only when useful; do not dump full YAML.
   - End with a short "checked, no issue" list of keys (or counts) so coverage is visible.

## Guardrails

- Never claim a corpus key matched if you did not read that entry.
- Never invent a fix pattern; if no `fix_pattern` exists, derive a minimal fix from `how_they_fixed_it`.
- Do not report style nits unless a corpus entry covers them.
- If the language has no corpus entries, say so and fall back to normal review.
- Distinguish confirmed defects from "needs context"; missing context is not a hit.
