# Tests: CI and dependencies

| Test | Date | Result | Status |
|---|---|---|---|
| Windows jobs | 2026-12-05 | Fail on every pull request since ZeroDB; removed | Merged, [#11](https://github.com/qdequele/LIRA/pull/11) |
| Pull requests test only the affected crates | 2026-12-06 | 1 to 12 crates tested out of 27, by changed crate; CI time not measured | Merged, [#15](https://github.com/qdequele/LIRA/pull/15) |
| Update of the dependencies and the toolchain | 2026-12-06 | 1,782 tests pass with the enterprise feature; no snapshot changed | Open, [#17](https://github.com/qdequele/LIRA/pull/17) |

## 1. Windows

"Tests on windows-2022" failed on every pull request after the move to ZeroDB: `zerodb-core` stops a Windows build with a `compile_error`. [#11](https://github.com/qdequele/LIRA/pull/11) removed the Windows test job and the Windows release binary. LIRA has no Windows build.

## 2. Pull requests test only the crates they affect

Merged on 2026-12-06 in [#15](https://github.com/qdequele/LIRA/pull/15) (`CHANGES.md` still says "not merged yet"). The entry of `CHANGES.md`:

> **Pull requests test only the crates they affect** (`CHANGES.md`, section 6)

**What**

- A first job of the test suite, `changes`, lists the files a pull request changes and maps each one to its crate. It then adds every crate that depends on a changed one, through normal, build or dev dependencies, read from `cargo metadata` (`.github/scripts/affected-crates.py`).
- The test jobs run `cargo build` and `cargo test` with `-p` for these crates in place of `--all`. The enterprise run is dropped when no affected crate has the `enterprise` feature.
- The Ollama and legacy indexer jobs run only when the `meilisearch` crate is affected. The declarative tests run when `meilisearch`, `xtask` or `workloads/tests/` is. Clippy, rustfmt and the release build run when any crate is.
- A pull request that changes no crate (documentation, benchmark workloads, other workflows) runs no test job.
- A change to `Cargo.toml`, `Cargo.lock`, the toolchain, `clippy.toml`, the workflow or the script selects every crate. So does a path the script cannot place.
- The whole suite runs on every pushed tag, in addition to the nightly and manual runs. That run includes the macOS, all-features and disabled-tokenization jobs, which pull requests never run. A merge to `main` starts no run.
- The three workflows that publish a release (binaries and OpenAPI files, Docker images, APT and Homebrew) start with a job that waits for the test suite run of the tag's commit (`wait-for-test-suite.yml`). They publish nothing when it fails. Their nightly and manual runs do not wait.
- A new push to a pull request cancels the run of the previous one.
- `routes-macros` asks for syn's `extra-traits` feature, which it uses. It compiled only because another crate of the workspace enabled it.

**Why**

- Each pull request ran `cargo test --all` five times (two runners, two editions, and the legacy indexer), whatever it changed.
- Most crates sit above milli, so a change in the HTTP server, the scheduler or a tool does not need milli's and the vendored stores' tests.

**Result**

Selection only, computed locally on 2026-12-06 by giving the script one changed file, out of 27 crates:

| Changed crate | Crates tested |
|---|---|
| `meilitool`, `xtask`, `fuzzers`, `openapi-generator` | 1 |
| `meilisearch` | 2 |
| `index-scheduler` | 3 |
| `milli` | 9 |
| `hannoy`, `cellulite` | 10 |
| `arroy` | 11 |
| `http-client` | 12 |
| `Cargo.lock` | 27 |

Each of the 27 crates compiles when selected alone, with `cargo check --tests -p` and `cargo check --no-default-features -p` (2026-12-06, macOS, `RUSTFLAGS="-D warnings"`). The tests themselves were not run this way.

**CI time is not measured yet.**

**Limits**

- A change in milli or below still tests the crates that hold most of the test time (`milli`, `index-scheduler`, `meilisearch`), so it saves little.
- With `-p`, cargo enables only the features the selected crates ask for; with `--all` it enables those of the whole workspace. A crate can then build differently on a pull request and in the whole suite.
- A regression in a crate that is not selected is found after the merge, by the nightly run at the latest, not before.
- A release is published only after the whole suite ends, so it takes the duration of the suite longer. A flaky test blocks it until the failed jobs and the waiting jobs are run again.
- The `latest` git tag workflow does not wait for the suite.
- The lists of top-level paths in the script are kept by hand.
- The benchmark, fuzzer, OpenAPI and SDK workflows are not changed.

## 3. Update of the Rust dependencies, the toolchain and the GitHub Actions

**Not merged**: proposed in [#17](https://github.com/qdequele/LIRA/pull/17). 213 packages updated, Rust 1.100.0 → 1.100.1. charabia and lindera are held back, so tokenization does not change.

Checks run locally on macOS aarch64 with Rust 1.100.1.

On the branch with `main` merged in:

- `cargo fmt --all -- --check`: pass.
- `cargo clippy --locked --all-targets -- --deny warnings -D clippy::todo`: pass, with and without `--features enterprise`.
- `cargo test --locked -p hannoy -p milli -p index-scheduler`: pass.

Before `main` was merged in:

- `cargo build --locked --no-default-features --all`: pass.
- `cargo test --locked --all --features enterprise` with `ulimit -Sn 65536`: 1,782 passed, 0 failed, 24 ignored.
- `cargo test --locked --all` with `ulimit -Sn 3000`: 26 failures, all "Too many open files" in the `vector::` integration tests. The base commit has 61 failures with the same limit.
- `cargo test -p meilisearch --test integration vector::` with `ulimit -Sn 65536`: 65 passed, 0 failed.
- No snapshot changed.

Not run: the Docker image build, the full suites after `main` was merged in, and the SDK and publish workflows.
