# Corpus index

131 plugins across 2 language(s) and 26 categories.

## python (55)

- `api` — 8
- `async` — 1
- `compat` — 4
- `deps` — 1
- `docs` — 3
- `errors` — 6
- `imports` — 1
- `naming` — 2
- `perf` — 4
- `platform` — 1
- `resources` — 3
- `security` — 3
- `signal` — 1
- `testing` — 10
- `typing` — 7

## rust (76)

- `allocation` — 6
- `api_design` — 11
- `async` — 5
- `compatibility` — 2
- `concurrency` — 6
- `dependencies` — 4
- `documentation` — 5
- `error_handling` — 6
- `io` — 4
- `naming` — 5
- `performance` — 4
- `platform` — 2
- `testing` — 7
- `traits` — 4
- `unsafe` — 5

## All plugins

| key | severity | title |
| --- | --- | --- |
| `python.api.consistent_credential_checks` | high | [Use the same truthiness rule when storing and reading credentials](plugins/python/python.api.consistent_credential_checks.yaml) |
| `python.api.copy_when_aliasing_would_surprise` | medium | [Return a copy when callers must not see aliased internal state](plugins/python/python.api.copy_when_aliasing_would_surprise.yaml) |
| `python.api.default_new_internal_fields` | medium | [Give new internal dataclass fields safe defaults](plugins/python/python.api.default_new_internal_fields.yaml) |
| `python.api.dict_semantics_for_get` | medium | [Implement `get` through `__getitem__` to preserve `KeyError` semantics](plugins/python/python.api.dict_semantics_for_get.yaml) |
| `python.api.no_global_namespace_mutation` | high | [Avoid mutating `globals()` to inject a command namespace](plugins/python/python.api.no_global_namespace_mutation.yaml) |
| `python.api.raise_for_required_hooks` | medium | [Raise `NotImplementedError` for hooks that subclasses must implement](plugins/python/python.api.raise_for_required_hooks.yaml) |
| `python.api.reject_callable_db_default` | high | [Reject callable defaults when adding a DB-wide NOT NULL column](plugins/python/python.api.reject_callable_db_default.yaml) |
| `python.api.underscore_internal_helper` | low | [Prefix newly internal helpers with an underscore](plugins/python/python.api.underscore_internal_helper.yaml) |
| `python.async.reuse_executor_and_loop` | high | [Do not create a new async executor and loop per request](plugins/python/python.async.reuse_executor_and_loop.yaml) |
| `python.compat.no_intenum_for_new_values` | medium | [Use `Enum`, not `IntEnum`, for new non-compatibility APIs](plugins/python/python.compat.no_intenum_for_new_values.yaml) |
| `python.compat.note_api_break_in_release_notes` | medium | [Call out intentional API breaks in release notes](plugins/python/python.compat.note_api_break_in_release_notes.yaml) |
| `python.compat.preserve_old_pickle` | high | [Keep old pickles loadable when adding module state](plugins/python/python.compat.preserve_old_pickle.yaml) |
| `python.compat.typing_union_restriction` | medium | [Comment typing restrictions that can break existing annotations](plugins/python/python.compat.typing_union_restriction.yaml) |
| `python.deps.defer_optional_import` | medium | [Import optional dependencies at the point of use](plugins/python/python.deps.defer_optional_import.yaml) |
| `python.docs.autouse_fixture_nuances` | medium | [Document non-obvious implications of autouse fixtures](plugins/python/python.docs.autouse_fixture_nuances.yaml) |
| `python.docs.no_examples_for_deprecated_api` | low | [Do not add promotional examples for APIs you are deprecating](plugins/python/python.docs.no_examples_for_deprecated_api.yaml) |
| `python.docs.simple_language_for_translators` | low | [Avoid idioms that are hard to translate in contributor docs](plugins/python/python.docs.simple_language_for_translators.yaml) |
| `python.errors.actionable_error_message` | medium | [Make validation errors tell callers what input is accepted](plugins/python/python.errors.actionable_error_message.yaml) |
| `python.errors.example_in_usage_error` | low | [Put a concrete invocation in argument-count errors](plugins/python/python.errors.example_in_usage_error.yaml) |
| `python.errors.no_bare_except_reraise` | high | [Catch `Exception`, not bare `except`, when reraising](plugins/python/python.errors.no_bare_except_reraise.yaml) |
| `python.errors.no_swallow_user_exceptions` | high | [Do not swallow exceptions that user code may intentionally raise](plugins/python/python.errors.no_swallow_user_exceptions.yaml) |
| `python.errors.preserve_original_exception` | medium | [Preserve and expose the original wrapped exception](plugins/python/python.errors.preserve_original_exception.yaml) |
| `python.errors.validate_finite_probability_values` | medium | [Name the invalid value class in distribution validation errors](plugins/python/python.errors.validate_finite_probability_values.yaml) |
| `python.imports.runtime_config_not_import_time` | medium | [Keep configurable keymaps mutable after import](plugins/python/python.imports.runtime_config_not_import_time.yaml) |
| `python.naming.event_name_matches_scope` | low | [Give events names that match the scope they describe](plugins/python/python.naming.event_name_matches_scope.yaml) |
| `python.naming.record_dynamic_jump_name` | medium | [Name instrumentation after the event it actually records](plugins/python/python.naming.record_dynamic_jump_name.yaml) |
| `python.perf.generator_over_map_lambda` | low | [Prefer a generator expression over `map()` with `lambda`](plugins/python/python.perf.generator_over_map_lambda.yaml) |
| `python.perf.inherit_mapping_mixin` | medium | [Inherit `MutableMapping` instead of reimplementing mapping methods](plugins/python/python.perf.inherit_mapping_mixin.yaml) |
| `python.perf.keep_fast_path_for_common_backend` | medium | [Keep the cheap fast path for the common backend](plugins/python/python.perf.keep_fast_path_for_common_backend.yaml) |
| `python.perf.monotonic_clock_for_timeouts` | medium | [Prefer `time.monotonic` for cache and timeout logic](plugins/python/python.perf.monotonic_clock_for_timeouts.yaml) |
| `python.platform.guard_platform_specific_extension` | high | [Do not build platform-specific extension modules on unsupported platforms](plugins/python/python.platform.guard_platform_specific_extension.yaml) |
| `python.resources.auto_cleanup_wrappers` | high | [Wrap raw handles so cleanup is automatic](plugins/python/python.resources.auto_cleanup_wrappers.yaml) |
| `python.resources.finally_for_scope_stack` | medium | [Unwind tracing scope in `finally`](plugins/python/python.resources.finally_for_scope_stack.yaml) |
| `python.resources.timeout_all_waits` | high | [Give every test-server wait a finite timeout](plugins/python/python.resources.timeout_all_waits.yaml) |
| `python.security.no_deserialize_untrusted_exceptions` | critical | [Do not deserialize exception objects from task/result storage](plugins/python/python.security.no_deserialize_untrusted_exceptions.yaml) |
| `python.security.pick_explicit_encoding` | medium | [Never leave a decode or encode without an explicit encoding](plugins/python/python.security.pick_explicit_encoding.yaml) |
| `python.security.reject_cross_app_name_collision` | critical | [Reject names that can resolve to an unregistered object in another app](plugins/python/python.security.reject_cross_app_name_collision.yaml) |
| `python.signal.async_signal_safe_calls` | critical | [Only call async-signal-safe functions from signal handlers](plugins/python/python.signal.async_signal_safe_calls.yaml) |
| `python.testing.centralize_invalid_domain_tests` | medium | [Centralize validation tests shared by an API family](plugins/python/python.testing.centralize_invalid_domain_tests.yaml) |
| `python.testing.comment_unexpected_warning` | medium | [Explain why a test expects a warning](plugins/python/python.testing.comment_unexpected_warning.yaml) |
| `python.testing.docstrings_in_low_level_tests` | low | [Document what each low-level test covers](plugins/python/python.testing.docstrings_in_low_level_tests.yaml) |
| `python.testing.explain_skip_reason` | medium | [Explain why a test is skipped and how to unskip it](plugins/python/python.testing.explain_skip_reason.yaml) |
| `python.testing.parametrize_over_loop` | medium | [Prefer parametrize over loops in tests](plugins/python/python.testing.parametrize_over_loop.yaml) |
| `python.testing.parametrize_related_edge_cases` | medium | [Parametrize related edge-case inputs instead of one-off cases](plugins/python/python.testing.parametrize_related_edge_cases.yaml) |
| `python.testing.split_long_backend_test` | low | [Split long multi-backend tests into focused cases](plugins/python/python.testing.split_long_backend_test.yaml) |
| `python.testing.statistical_threshold_realistic` | medium | [Choose statistical thresholds that are not flaky by construction](plugins/python/python.testing.statistical_threshold_realistic.yaml) |
| `python.testing.test_correct_behavior_not_bug` | high | [Do not encode a known bug as expected behavior](plugins/python/python.testing.test_correct_behavior_not_bug.yaml) |
| `python.testing.use_spawn_python_helper` | medium | [Use the stdlib test spawn helper instead of reinventing subprocess flags](plugins/python/python.testing.use_spawn_python_helper.yaml) |
| `python.typing.abc_over_mixin` | medium | [Use an ABC instead of a mixin for a base interface](plugins/python/python.typing.abc_over_mixin.yaml) |
| `python.typing.avoid_overload_explosion_in_plugins` | medium | [Avoid type-checker overloads that explode combinatorially](plugins/python/python.typing.avoid_overload_explosion_in_plugins.yaml) |
| `python.typing.dataclass_over_namedtuple` | medium | [Prefer a dataclass when tuple unpacking could become a compatibility trap](plugins/python/python.typing.dataclass_over_namedtuple.yaml) |
| `python.typing.overload_for_shape_dependent_returns` | medium | [Use overloads when return type depends on input shape](plugins/python/python.typing.overload_for_shape_dependent_returns.yaml) |
| `python.typing.parametrize_protocol_callables` | medium | [Parametrize callable types instead of leaving them bare](plugins/python/python.typing.parametrize_protocol_callables.yaml) |
| `python.typing.redundant_typechecking_in_stub` | medium | [Do not guard `.pyi` content with `TYPE_CHECKING`](plugins/python/python.typing.redundant_typechecking_in_stub.yaml) |
| `python.typing.use_stdlib_cache` | medium | [Use `functools.cache` instead of hand-rolled instance caching](plugins/python/python.typing.use_stdlib_cache.yaml) |
| `rust.allocation.borrow_instead_of_clone` | low | [Question clones that are only passed by reference](plugins/rust/rust.allocation.borrow_instead_of_clone.yaml) |
| `rust.allocation.extend_iterator_directly` | low | [Do not collect an iterator just to feed `extend`](plugins/rust/rust.allocation.extend_iterator_directly.yaml) |
| `rust.allocation.justify_capacity_hint_with_bench` | medium | [Do not trade allocations for thread pools without numbers](plugins/rust/rust.allocation.justify_capacity_hint_with_bench.yaml) |
| `rust.allocation.no_alloc_in_panic_path` | medium | [Keep panic/abort paths allocation-free](plugins/rust/rust.allocation.no_alloc_in_panic_path.yaml) |
| `rust.allocation.return_borrowed_cow` | low | [If every branch returns `Cow::Borrowed`, return the borrow](plugins/rust/rust.allocation.return_borrowed_cow.yaml) |
| `rust.allocation.reuse_existing_buffer` | medium | [Reuse the buffer you already own instead of collecting a new one](plugins/rust/rust.allocation.reuse_existing_buffer.yaml) |
| `rust.api.borrowed_return_hides_internal_type` | medium | [Return `&str` instead of exposing an internal string-like type](plugins/rust/rust.api.borrowed_return_hides_internal_type.yaml) |
| `rust.api.default_new_builder_field_for_churn` | medium | [Default new builder/config fields to reduce churn](plugins/rust/rust.api.default_new_builder_field_for_churn.yaml) |
| `rust.api.deprecate_with_reexport` | medium | [Deprecate with a re-export instead of deleting a public path](plugins/rust/rust.api.deprecate_with_reexport.yaml) |
| `rust.api.do_not_couple_error_types` | high | [Do not reuse another crate's error type for a new public API](plugins/rust/rust.api.do_not_couple_error_types.yaml) |
| `rust.api.keep_deprecated_newtype_for_safety` | medium | [Keep a deprecated newtype when removing it risks real breakage](plugins/rust/rust.api.keep_deprecated_newtype_for_safety.yaml) |
| `rust.api.non_exhaustive_for_public_enum` | medium | [Add `#[non_exhaustive]` when a public enum will grow](plugins/rust/rust.api.non_exhaustive_for_public_enum.yaml) |
| `rust.api.remove_unnecessary_public_generic` | medium | [Remove a public type parameter that can be expressed as a bound](plugins/rust/rust.api.remove_unnecessary_public_generic.yaml) |
| `rust.api.stabilize_related_knobs_together` | medium | [Stabilize related configuration knobs as one coherent surface](plugins/rust/rust.api.stabilize_related_knobs_together.yaml) |
| `rust.api.use_dedicated_type_for_restricted_input` | medium | [Use a dedicated type for inputs with restricted validity](plugins/rust/rust.api.use_dedicated_type_for_restricted_input.yaml) |
| `rust.api.wait_returns_value_directly` | medium | [An await-then-get API should return the value from the await](plugins/rust/rust.api.wait_returns_value_directly.yaml) |
| `rust.api.wrap_dependency_error_types` | medium | [Wrap dependency error types to keep the dependency private](plugins/rust/rust.api.wrap_dependency_error_types.yaml) |
| `rust.async.ensure_tokio_context` | high | [An async call chain must be awaited inside a runtime context](plugins/rust/rust.async.ensure_tokio_context.yaml) |
| `rust.async.no_executor_leak_in_api` | medium | [Do not leak executor/thread management into the public API](plugins/rust/rust.async.no_executor_leak_in_api.yaml) |
| `rust.async.no_sync_fs_on_ui_thread` | critical | [Never do synchronous filesystem work on the UI/render thread](plugins/rust/rust.async.no_sync_fs_on_ui_thread.yaml) |
| `rust.async.poll_before_returning_ready` | high | [Poll again before returning `Ready` with an empty buffer](plugins/rust/rust.async.poll_before_returning_ready.yaml) |
| `rust.async.spawn_blocking_for_blocking_io` | medium | [Move blocking work off the async executor explicitly](plugins/rust/rust.async.spawn_blocking_for_blocking_io.yaml) |
| `rust.compat.no_new_cargo_key_without_transition` | high | [Do not add new `cargo:` build-script keys without a compatibility transition](plugins/rust/rust.compat.no_new_cargo_key_without_transition.yaml) |
| `rust.compat.restrict_trait_bound_for_backend` | high | [Restrict new impl bounds so backend-specific support is not broken](plugins/rust/rust.compat.restrict_trait_bound_for_backend.yaml) |
| `rust.concurrency.loom_model_for_shared_state` | high | [Model concurrent state with loom, not ordinary unit tests](plugins/rust/rust.concurrency.loom_model_for_shared_state.yaml) |
| `rust.concurrency.mutex_over_atomic_spinloop` | high | [Prefer a mutex to a hand-rolled atomic spin loop](plugins/rust/rust.concurrency.mutex_over_atomic_spinloop.yaml) |
| `rust.concurrency.publish_state_after_value` | critical | [Write the payload before publishing the state flag](plugins/rust/rust.concurrency.publish_state_after_value.yaml) |
| `rust.concurrency.recheck_flag_under_lock` | critical | [Check the shutdown/closed flag after acquiring the lock, not before](plugins/rust/rust.concurrency.recheck_flag_under_lock.yaml) |
| `rust.concurrency.release_lock_before_callback` | high | [Do not hold a mutex while running user code or callbacks](plugins/rust/rust.concurrency.release_lock_before_callback.yaml) |
| `rust.concurrency.wait_needs_close_semantics` | high | [A wait primitive must be able to observe 'closed', not only 'permit acquired'](plugins/rust/rust.concurrency.wait_needs_close_semantics.yaml) |
| `rust.deps.deprecate_feature_not_method` | low | [When dropping deprecated APIs, disable the feature that enables them](plugins/rust/rust.deps.deprecate_feature_not_method.yaml) |
| `rust.deps.exact_version_for_coupled_crates` | high | [Pin exact versions for crates that must share helper types](plugins/rust/rust.deps.exact_version_for_coupled_crates.yaml) |
| `rust.deps.generic_crate_stays_generic` | medium | [Do not add a provider-specific dependency to a generic crate](plugins/rust/rust.deps.generic_crate_stays_generic.yaml) |
| `rust.deps.implicit_optional_feature` | low | [Use `dep:` to avoid an implicit same-name feature](plugins/rust/rust.deps.implicit_optional_feature.yaml) |
| `rust.docs.document_panic_contract` | medium | [Document panics, cancellation, and leak behavior in public API docs](plugins/rust/rust.docs.document_panic_contract.yaml) |
| `rust.docs.explain_new_crate_purpose` | medium | [A new crate's docs must explain why it exists next to the similar crate](plugins/rust/rust.docs.explain_new_crate_purpose.yaml) |
| `rust.docs.high_level_comment_for_critical_block` | medium | [Add a high-level comment before critical, hard-to-follow logic](plugins/rust/rust.docs.high_level_comment_for_critical_block.yaml) |
| `rust.docs.safety_comment_only_about_safety` | high | [A SAFETY comment must justify the invariant, not discuss design choices](plugins/rust/rust.docs.safety_comment_only_about_safety.yaml) |
| `rust.docs.user_facing_error_message` | medium | [Error messages seen by users must explain the cause and next step](plugins/rust/rust.docs.user_facing_error_message.yaml) |
| `rust.errors.match_over_is_none_unwrap` | low | [Replace `is_none()` + `unwrap()` with a match](plugins/rust/rust.errors.match_over_is_none_unwrap.yaml) |
| `rust.errors.must_use_on_fallible_result` | low | [Mark error-signalling return values `#[must_use]`](plugins/rust/rust.errors.must_use_on_fallible_result.yaml) |
| `rust.errors.no_panicking_conversion_on_valid_data` | high | [Do not use a panicking accessor when the bytes are known valid](plugins/rust/rust.errors.no_panicking_conversion_on_valid_data.yaml) |
| `rust.errors.return_error_for_unexpected_input` | high | [Unexpected external input should be an error, not a panic](plugins/rust/rust.errors.return_error_for_unexpected_input.yaml) |
| `rust.errors.return_result_not_panic_for_build` | high | [Return `Err` when a builder already reports failure via `Result`](plugins/rust/rust.errors.return_result_not_panic_for_build.yaml) |
| `rust.errors.unreachable_for_impossible_state` | medium | [Use an impossible-state enum plus `unreachable!`, not a generic `panic!`](plugins/rust/rust.errors.unreachable_for_impossible_state.yaml) |
| `rust.io.deduplicate_retry_logic` | low | [Extract duplicated interrupted-error retry loops into one helper](plugins/rust/rust.io.deduplicate_retry_logic.yaml) |
| `rust.io.read_until_eof_in_loop` | critical | [Reads must loop until EOF; one call is not guaranteed to fill the buffer](plugins/rust/rust.io.read_until_eof_in_loop.yaml) |
| `rust.io.splitn_for_delimited_values` | medium | [Parsing delimited headers should use `splitn(2)`](plugins/rust/rust.io.splitn_for_delimited_values.yaml) |
| `rust.io.transfer_buffer_ownership_to_op` | high | [io_uring-style reads need owned buffers, not `&mut Vec`](plugins/rust/rust.io.transfer_buffer_ownership_to_op.yaml) |
| `rust.naming.internal_env_prefix` | low | [Private test env vars should be visibly internal](plugins/rust/rust.naming.internal_env_prefix.yaml) |
| `rust.naming.leading_underscore_means_unused` | low | [Do not use leading underscores for variables that are used](plugins/rust/rust.naming.leading_underscore_means_unused.yaml) |
| `rust.naming.name_indicates_ownership` | medium | [Names of handle-like types should say who owns the value](plugins/rust/rust.naming.name_indicates_ownership.yaml) |
| `rust.naming.rename_opaque_domain_term` | low | [Rename identifiers whose domain term is unexplained](plugins/rust/rust.naming.rename_opaque_domain_term.yaml) |
| `rust.naming.specific_symbol_name` | medium | [Internal symbols need specific names to avoid collisions](plugins/rust/rust.naming.specific_symbol_name.yaml) |
| `rust.perf.avoid_lookup_when_not_needed` | medium | [Skip span lookup and lock acquisition when formatting is disabled](plugins/rust/rust.perf.avoid_lookup_when_not_needed.yaml) |
| `rust.perf.benchmark_before_claiming_speedup` | medium | [Require benchmarks for performance-motivated changes](plugins/rust/rust.perf.benchmark_before_claiming_speedup.yaml) |
| `rust.perf.bound_memory_by_backpressure` | high | [Bound in-memory buffering when producers can outpace consumers](plugins/rust/rust.perf.bound_memory_by_backpressure.yaml) |
| `rust.perf.no_hardcoded_cpu_count` | medium | [Derive concurrency defaults from `num_cpus`, not the benchmark machine](plugins/rust/rust.perf.no_hardcoded_cpu_count.yaml) |
| `rust.platform.cfg_target_not_runtime` | medium | [Gate on `cfg(target_*)` for platform behavior, not runtime checks](plugins/rust/rust.platform.cfg_target_not_runtime.yaml) |
| `rust.platform.test_on_actual_target` | medium | [Do not ignore a test on WASM/WASI without investigating](plugins/rust/rust.platform.test_on_actual_target.yaml) |
| `rust.process.run_semver_checks_for_public_crates` | medium | [Run semver checks before merging public API changes](plugins/rust/rust.process.run_semver_checks_for_public_crates.yaml) |
| `rust.testing.do_not_assert_fix_order` | low | [Helper should check fix presence, not fix ordering](plugins/rust/rust.testing.do_not_assert_fix_order.yaml) |
| `rust.testing.isolate_host_git_config` | high | [Tests must not read the developer's global/system config](plugins/rust/rust.testing.isolate_host_git_config.yaml) |
| `rust.testing.loom_model_for_races` | high | [Use loom `model` tests for new concurrent data structures](plugins/rust/rust.testing.loom_model_for_races.yaml) |
| `rust.testing.pin_compiletest_toolchain` | medium | [Pin the toolchain for UI/compile-fail tests](plugins/rust/rust.testing.pin_compiletest_toolchain.yaml) |
| `rust.testing.regression_test_from_issue` | medium | [Add a test case copied from the bug report, not a synthetic one](plugins/rust/rust.testing.regression_test_from_issue.yaml) |
| `rust.testing.test_panic_handler_path` | medium | [Test the panic-handler path, not just the happy path](plugins/rust/rust.testing.test_panic_handler_path.yaml) |
| `rust.traits.constrain_iterator_not_expose_param` | medium | [Express iterator requirements as `IntoIter` bounds](plugins/rust/rust.traits.constrain_iterator_not_expose_param.yaml) |
| `rust.traits.dont_restate_derived_bounds` | low | [Do not add trait bounds that `derive` already supplies](plugins/rust/rust.traits.dont_restate_derived_bounds.yaml) |
| `rust.traits.move_bound_to_usage_site` | high | [Move a bound to the operation that needs it instead of the whole trait](plugins/rust/rust.traits.move_bound_to_usage_site.yaml) |
| `rust.traits.prefer_dyn_trait_to_generic` | medium | [Replace a pervasive generic parameter with `&dyn Trait` when it adds no value](plugins/rust/rust.traits.prefer_dyn_trait_to_generic.yaml) |
| `rust.unsafe.minimize_unsafe_boundary` | high | [Mark only the functions whose callers must uphold an invariant as `unsafe`](plugins/rust/rust.unsafe.minimize_unsafe_boundary.yaml) |
| `rust.unsafe.no_unsafe_for_microoptimization` | high | [Reject unsafe micro-optimizations when the bottleneck is elsewhere](plugins/rust/rust.unsafe.no_unsafe_for_microoptimization.yaml) |
| `rust.unsafe.repr_c_is_not_a_safety_proof` | critical | [`#[repr(C)]` does not make an FFI type conversion sound](plugins/rust/rust.unsafe.repr_c_is_not_a_safety_proof.yaml) |
| `rust.unsafe.safe_default_unsafe_opt_in` | medium | [Ship a safe implementation by default; gate the unsafe fast path](plugins/rust/rust.unsafe.safe_default_unsafe_opt_in.yaml) |
| `rust.unsafe.second_reviewer_for_unsafe` | high | [Unsafe code gets a second reviewer or a sanitizer run](plugins/rust/rust.unsafe.second_reviewer_for_unsafe.yaml) |
