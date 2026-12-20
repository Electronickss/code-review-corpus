# Process: building a corpus for another language

This is the runbook. It is written so a fresh session (human or agent) can add a language without guessing. The same six phases produced the Rust corpus.

## Principles

1. **Evidence first.** Every entry must cite a real PR review comment and its URL. No entry from memory alone.
2. **One pattern, one key.** Each file is one reusable review check, not a PR summary.
3. **Keys are permanent.** `key` is the plugin's identity: `<language>.<category>.<slug>`. Never rename a key in place; add a new key and deprecate the old one.
4. **Preserve the original critique.** `reviewer_comment` is a quote (trimmed for length, not paraphrased). The fix description may be summarized.
5. **Language-agnostic schema, language-specific content.** `what_to_look_for`, `signals`, and `fix_pattern` use the target language's idioms; the field set never changes.

## Phase 1 — Pick sources

Create `repos/<language>.txt`: one `owner/repo` per line, comments allowed. Choose projects where:

- review discussions are visible and substantive (high comment counts, not just CI bots),
- the code is widely read (reference implementations teach better patterns),
- the project has a real maintainer review culture.

For Rust the list is in `repos/rust.txt` (Tokio, serde, rustc, rust-analyzer, clap, hyper, actix-web, diesel, rayon, tracing, Zed, Cargo). For Python it is in `repos/python.txt` (CPython, Pydantic, FastAPI, Django, pandas, NumPy, PyTorch, pytest, pip, SQLAlchemy, Flask, Requests, SciPy, Matplotlib).

## Phase 2 — Fetch raw review comments

```bash
python3 scripts/fetch_reviews.py \
  --repos-file repos/<language>.txt \
  --out data/raw/<language>.json \
  --per-repo 10 --min-comments 2
```

Requires `gh auth status` to be clean. The script searches merged PRs sorted by comment volume, fetches `/pulls/{n}/comments`, and checkpoints after each repo. Re-running skips repos already present.

Output shape per PR: `repo`, `pr`, `title`, `html_url`, `pr_body`, `review_comments[]` with `path`, `line`, `diff_hunk`, `body`, `user`.

## Phase 3 — Cluster into review practices

Read the raw comments and group them by recurring failure mode, not by project. Start with a category list and refine it from the data:

| category | typical signal |
| --- | --- |
| allocation / resource use | clone, collect, buffer reuse, capacity |
| concurrency / ordering | lock scope, publish order, race, atomics |
| error handling | unwrap, panic vs Err, unreachable |
| api design / semver | public signature, error coupling, deprecation |
| naming / clarity | jargon, ownership implied by name |
| documentation | rustdoc, safety comments, panic contracts |
| async / cancellation | blocking work, poll semantics, runtime context |
| unsafe / soundness | unsafe fn boundary, FFI, second reviewer |
| testing | loom, regression tests, hermeticity |
| performance | benchmarks, spin loops, backpressure |
| io correctness | short reads, EOF, buffer ownership |
| traits / generics | bounds, dyn vs generic, supertraits |
| dependencies / features | exact versions, `dep:` syntax |
| platform / portability | cfg targets, target-specific tests |

Group comments that make the **same check** even if they came from different projects. Prefer entries with 2-3 independent sources: that is evidence the practice is general rather than one maintainer's preference.

## Phase 4 — Write entries

For each cluster, create `plugins/<language>/<key>.yaml`. Use the schema in `schema/plugin.schema.json` and copy the field order from an existing Rust or Python entry.

Key rules:

- `<language>.<category>.<slug>` — lowercase, underscores inside segments, dots between segments.
- `slug` is a short imperative rule (`recheck_flag_under_lock`), not a noun (`flag_bug`).
- Filename must equal `<key>.yaml`.

Field rules:

| field | requirement |
| --- | --- |
| `what_to_look_for` | 1-3 concrete conditions an agent can check; no "consider best practices" |
| `signals` | grep-able code shapes, API names, or test smells |
| `why_it_matters` | the concrete failure mode (crash, leak, race, breaking change) |
| `how_they_fixed_it` | what the PR actually did, including rejected alternatives if instructive |
| `fix_pattern` | optional `before`/`after` snippets; keep them minimal |
| `evidence` | each item has `project`, `pr`, `url`, `path`, `line` (optional), `reviewer_comment`, `outcome` |
| `tags`, `applies_to` | lowercase tags; `applies_to` includes the language and any sub-domain |

Use the `ev()`/`add()` helpers in `/tmp/gen_corpus.py`-style generators only for bulk authoring; the committed artifact is the YAML, not the generator. (If you want a committed generator for the new language, put it in `scripts/` and have it write YAML, never hand-maintain both.)

## Phase 5 — Validate and index

```bash
python3 scripts/build_index.py
python3 scripts/validate_corpus.py
```

`validate_corpus.py` checks required fields, key shape/uniqueness, filename agreement, language/directory agreement, severity enum, evidence shape and URL shape, and index freshness. It has no third-party dependencies beyond PyYAML.

Quality gate before committing:

- [ ] every `key` is unique and matches its filename
- [ ] every entry has at least one real PR URL with a quoted reviewer comment
- [ ] no entry paraphrases a quote as if it were verbatim
- [ ] `how_they_fixed_it` describes a resolution that actually happened in the cited PR
- [ ] categories are reused where possible; new categories are justified in the PR/commit description
- [ ] index and schema still validate

## Phase 6 — Document and ship

1. Update `README.md` stats table with the new language's counts.
2. Add contributors to `CONTRIBUTING.md` if new people/projects were involved.
3. Commit only: plugin YAML, index files, `repos/<language>.txt`, docs, and any scripts. Raw dumps stay out unless explicitly wanted.
4. Push; the corpus is public.

## Using the skills

The three skills in `skills/` encode this runbook for an agent:

| skill | when to use it |
| --- | --- |
| `corpus-build` | starting a new language or a large expansion |
| `review-to-entry` | you have one PR thread and want one or more entries |
| `corpus-validate` | before committing anything |
| `review-with-corpus` | review a diff/PR against relevant corpus entries |
| `evaluate-code-review` | score an existing review for corpus coverage/misses |

Install a skill by copying its folder into `.claude/skills/` or `~/.config/opencode/skills/`. They are plain SKILL.md files with no runtime dependencies.
