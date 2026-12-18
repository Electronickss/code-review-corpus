---
name: corpus-validate
description: Use before committing corpus changes. Validates schema shape, key uniqueness, filename agreement, evidence URLs, and index freshness.
---

# Corpus validate

Run from the repo root:

```bash
python3 scripts/build_index.py
python3 scripts/validate_corpus.py
```

`validate_corpus.py` is dependency-free apart from PyYAML and checks:

- required fields present and non-empty
- `key` shape `<language>.<category>.<slug>` and globally unique
- filename equals `<key>.yaml`
- `language` matches its directory under `plugins/`
- `severity` in `critical|high|medium|low`
- list fields are lists
- every evidence item has `project`, `pr`, `url`, `path`, `reviewer_comment`, `outcome`
- evidence URL is `https://github.com/<owner>/<repo>/pull/<n>` and matches `project`
- `index.json` count and key set match the files

## Human checks the script cannot do

- Read a sample of 3 entries: does `what_to_look_for` describe something checkable in a diff?
- Confirm each `reviewer_comment` is a quote, not a paraphrase.
- Confirm `how_they_fixed_it` matches what the PR actually did.
- Confirm README stats match `index.json`.
- Confirm no raw dumps, secrets, or unrelated generated files are staged.

Only commit when the script prints `OK` and the human checks pass.
