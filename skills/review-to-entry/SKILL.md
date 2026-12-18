---
name: review-to-entry
description: Use when you have one PR review thread and want to turn it into one or more corpus entries. Enforces evidence quotes and a stable plugin key.
---

# Review to entry

Turn a PR discussion into a reusable review check, not a PR summary.

## Steps

1. Fetch the thread: `gh api repos/<owner>/<repo>/pulls/<n>/comments?per_page=100`. Also read `gh api repos/<owner>/<repo>/pulls/<n>` for title and merged state.
2. Identify the distinct checks in the thread. One PR often yields several entries; split when the failure modes differ (e.g. a race and a naming issue are two entries).
3. For each check, pick the comment that states the rule most clearly. Quote it verbatim into `evidence[].reviewer_comment`; add the follow-up where the author confirms the fix as a second evidence item or as `outcome`.
4. Choose `<language>.<category>.<slug>`; `slug` is an imperative rule (`recheck_flag_under_lock`). Check `index.json` for collisions.
5. Write the YAML with all fields from `schema/plugin.schema.json`:
   - `what_to_look_for` — 1-3 concrete conditions, checkable in a diff
   - `signals` — grep-able shapes / API names
   - `why_it_matters` — the actual failure mode
   - `how_they_fixed_it` — what landed, including rejected alternatives if instructive
   - `fix_pattern` — minimal before/after if the diff is short
   - `evidence` — `project`, `pr`, `url`, `path`, `line` if known, `reviewer_comment`, `outcome`
6. Run `python3 scripts/validate_corpus.py` and `python3 scripts/build_index.py`.

## Guardrails

- If you cannot find a real quote, stop — do not write an entry from memory.
- Do not paraphrase a quote into `reviewer_comment`; trim only.
- Do not claim a fix landed if the PR thread only discussed it. Say so in `outcome`.
- Do not create a new category without checking the existing `index.json` categories first.
