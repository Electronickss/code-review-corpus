# Contributing

## Repository contributors

- **Nick (Electronickss)** — repo owner; corpus schema, source selection, curation of Rust and Python entries, tooling and documentation.

## Source projects

The review practices in this corpus come from public pull-request discussions in these projects. Credit for the original critiques and fixes belongs to their maintainers and reviewers. Each entry links to the exact PR.

| project | reviews mined |
| --- | --- |
| [tokio-rs/tokio](https://github.com/tokio-rs/tokio) | runtime, sync, fs/io_uring, naming, safety comments |
| [serde-rs/serde](https://github.com/serde-rs/serde) | crate splits, private APIs, version coupling, iterators |
| [rust-lang/rust](https://github.com/rust-lang/rust) | std/libcore API, panic paths, unsafe boundaries |
| [rust-lang/rust-analyzer](https://github.com/rust-lang/rust-analyzer) | diagnostics tests, lowering, dyn vs generic |
| [clap-rs/clap](https://github.com/clap-rs/clap) | derive codegen, allocations, non-exhaustive enums |
| [hyperium/hyper](https://github.com/hyperium/hyper) | header parsing, FFI soundness, poll semantics |
| [actix/actix-web](https://github.com/actix/actix-web) | extractors, multipart buffering, deprecations |
| [diesel-rs/diesel](https://github.com/diesel-rs/diesel) | trait compatibility, unsafe review, compile tests |
| [rayon-rs/rayon](https://github.com/rayon-rs/rayon) | iterator allocation, panic handling, public bounds |
| [tokio-rs/tracing](https://github.com/tokio-rs/tracing) | subscriber internals, feature flags, worker guards |
| [zed-industries/zed](https://github.com/zed-industries/zed) | UI-thread blocking, async context, test hermeticity |
| [rust-lang/cargo](https://github.com/rust-lang/cargo) | feature tracking, diagnostics, env vars |
| [python/cpython](https://github.com/python/cpython) | typing compatibility, bytecode naming, docs for translators |
| [pydantic/pydantic](https://github.com/pydantic/pydantic) | public/internal namespace boundaries, model docs |
| [fastapi/fastapi](https://github.com/fastapi/fastapi) | async docs, response models, optional imports |
| [django/django](https://github.com/django/django) | actionable errors, app registry security, namespace isolation |
| [pandas-dev/pandas](https://github.com/pandas-dev/pandas) | timezone regressions, test intent |
| [numpy/numpy](https://github.com/numpy/numpy) | validation messages, numeric edge cases |
| [pytorch/pytorch](https://github.com/pytorch/pytorch) | pickle compatibility, resource cleanup, signal safety |
| [pytest-dev/pytest](https://github.com/pytest-dev/pytest) | fixtures, stubs, standard-library caching |
| [pypa/pip](https://github.com/pypa/pip) | CLI errors, credential checks, skip reasons |
| [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | typing aliases, schema defaults |
| [pallets/flask](https://github.com/pallets/flask) | optional dependencies, async executors, private helpers |
| [psf/requests](https://github.com/psf/requests) | mapping semantics, monotone clocks, test-server waits |
| [scipy/scipy](https://github.com/scipy/scipy) | statistical test thresholds, stubs, validation docs |
| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | runtime configuration, event naming, backend contracts |

## Tooling

- [GitHub CLI](https://cli.github.com/) — review comment ingestion via `gh api`.
- [PyYAML](https://pyyaml.org/) — plugin serialization and validation.

## Add yourself

If you contribute entries, tooling, or a new language: add a line above with what you did, and keep the source-project table updated with the projects you mined. Attribute review comments to their original authors via the PR links in each entry rather than claiming them as your own.
