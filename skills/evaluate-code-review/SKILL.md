---
name: evaluate-code-review
description: Use when evaluating an existing code review (human or agent) against the code-review-corpus. Checks which relevant corpus patterns were caught, missed, or misapplied, and produces a coverage/gap report keyed by corpus plugin key.
---

# Evaluate code review

Judge a review against corpus evidence, not personal preference.

## Inputs

- The review to evaluate: PR review comments, review text, or agent findings
- The reviewed target: PR/diff/code the review was about
- Optional: language/category filters

Repo root: `/Users/nick/git/code-review-corpus`

## Workflow

1. **Understand the target**
   - Read the diff/code under review (same as review-with-corpus scope step).
   - Identify language and risk areas touched.

2. **Build the relevant corpus set**
   - Use `index.json` to select relevant entries by language/category/signals.
   - Read selected YAML entries.

3. **Map review findings to corpus keys**
   - For each review finding, map to a corpus key when it clearly matches.
   - Mark unmapped findings as `non-corpus` (may still be valid).

4. **Score coverage**
   - For each relevant corpus entry, mark: `caught`, `missed`, `partial`, `needs-context`, or `not-applicable`.
   - `missed` only when the diff actually exhibits the pattern/risk.
   - `partial` when mentioned but missing key failure mode or concrete fix.

5. **Report**
   - Summary: reviewed target, entries considered, caught/missed/partial counts.
   - Misses first (highest severity first): key, location, what was missed, why it matters, suggested reviewer note.
   - Partial/caught: brief.
   - Non-corpus findings: note if valid/uncertain; do not penalize for being outside corpus.
   - End with confidence limits (what couldn't be verified).

## Guardrails

- Do not invent misses. A miss requires evidence in the code/diff.
- Do not treat corpus coverage as total review quality; corpus is a floor, not the ceiling.
- Keep quotes/evidence references grounded in corpus YAML.
- If no corpus exists for the language, report that evaluation is not corpus-grounded.
