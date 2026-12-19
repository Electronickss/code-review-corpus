---
name: corpus-build
description: Use when adding a new language or expanding the code-review corpus in bulk. Runs the six-phase runbook from PROCESS.md: sources, fetch, cluster, author, validate, ship.
---

# Corpus build

One goal: produce unique-keyed review-practice entries grounded in real PR review comments. Read `PROCESS.md` in the repo root once; this skill is the execution order.

## Order

1. **Sources** — write `repos/<language>.txt`. High review volume, widely-read code, real maintainer critique. No repo without visible review discussions.
2. **Fetch** — `gh auth status`, then
   `python3 scripts/fetch_reviews.py --repos-file repos/<language>.txt --out data/raw/<language>.json --per-repo 10 --min-comments 2`
   Checkpointed per repo; re-running skips completed repos. Never hand-edit raw output.
3. **Cluster** — group comments by failure mode, not by project. A pattern seen in 2-3 different projects is stronger than one maintainer's preference. Reuse existing category names; add a new category only when none fits.
4. **Author** — one YAML file per pattern at `plugins/<language>/<key>.yaml`. Key = `<language>.<category>.<slug>`, filename = key + `.yaml`. Follow the field order and quote rules in PROCESS.md. Prefer 2-3 evidence items per entry.
5. **Validate** — `python3 scripts/build_index.py && python3 scripts/validate_corpus.py`. Fix every error; do not weaken the validator.
6. **Ship** — update README stats and CONTRIBUTING, commit plugin YAML + indexes + docs only, push.

## Hard rules

- No entry without a real PR URL and a quoted reviewer comment.
- `reviewer_comment` is verbatim (trimmed for length), never invented.
- `how_they_fixed_it` must describe a resolution that actually happened in the cited PR.
- Keys are permanent; add a new key instead of renaming an old one.
- Raw comment dumps stay out of commits unless explicitly requested.
- Do not add third-party Python dependencies to the scripts.

## Done when

`validate_corpus.py` prints `OK`, the README stats match `index.json`, and the diff contains no raw dumps, secrets, or generated files outside `index.*`.
