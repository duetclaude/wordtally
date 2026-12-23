---
generated_at: 2026-12-23T03:32:35.174074+00:00
commit_sha: 9e4783d1f52fce7622b812b0b32c3c87ed563d9c
crew: discoverer/v2
sections_present: [purpose, functional, non_functional, build, infra, branching, architecture, data, security, hot_spots, tech_debt, incidents, questions]
---

# Purpose

wordtally is a tiny command-line tool that counts words in text files (`README.md`). It is aimed at developers who want a quick word count from the terminal (`owner:onboarding`).

# Functional requirements

- **Word counting**: The tool accepts one or more text files as arguments and reports the total word count (`README.md`).
- **Top-N words**: A `--top N` flag to display the N most common words is planned but not yet implemented (`README.md`).
- **CLI entry point**: The package exposes a `wordtally` command installed via `pip install -e .` (`README.md`).
- **CLI module**: A dedicated CLI module exists at `src/tally/cli.py` to handle command-line argument parsing and dispatch (inferred).
- **Counter module**: Word-counting logic is separated into `src/tally/counter.py`, with correctness verified by `tests/test_counter.py` (inferred).

# Non-functional requirements

- **Minimal dependencies**: The project is intentionally kept dependency-light; `pyproject.toml` governs all declared dependencies, and no new external dependencies are planned (`README.md`).
- **Testability**: The project uses `pytest` as its test runner, invocable with a single `pytest` command (`README.md`).
- **Continuous integration**: A GitHub Actions workflow runs tests automatically on each push, as defined in `.github/workflows/ci.yml`.
- **Installability**: The package is distributed as an editable install via `pip install -e .`, configured through `pyproject.toml` (`README.md`).
- **No web UI**: The tool is strictly a command-line utility with no server or browser-based interface (inferred).

# Build & run

The project is a pure-Python CLI package managed through a single `pyproject.toml` file (`pyproject.toml`).

**Install (editable/development mode)**

```bash
pip install -e .
```

This registers the `wordtally` console-script entry point so the command is available on `PATH` after installation (`README.md`).

**Running the tool**

```bash
wordtally notes.txt          # count all words in a file
wordtally notes.txt --top 5  # top-N words (planned, not yet implemented)
```

(`README.md`)

**Running the test suite**

```bash
pytest
```

Tests live in `tests/test_counter.py` and exercise the counter logic directly (`README.md`).

**Continuous integration**

A GitHub Actions workflow is defined at `.github/workflows/ci.yml` (added in commit `9e4783d`). It runs the `pytest` suite automatically on each push (inferred from the CI file's presence and the commit message "Add CI workflow for testing with GitHub Actions").

---

# Infra & deploy topology

wordtally has **no cloud infrastructure, no server, and no deployment pipeline** beyond CI.

- **Runtime target**: The tool runs entirely on the end-user's local machine as a command-line process. There is no web server, container image, database, or network service (inferred from the absence of any infra/deploy files in the repository and the CLI-only design described in `README.md`).
- **CI only**: The sole automated environment is the GitHub Actions runner defined in `.github/workflows/ci.yml`. This runner installs the package and executes the test suite; it does not publish artifacts or deploy anywhere (inferred).
- **No container or orchestration config**: The directory tree contains no `Dockerfile`, `docker-compose.yml`, Kubernetes manifests, Terraform files, or similar artefacts (inferred from the depth-2 tree showing only `.github/`, `src/`, `tests/`, and top-level config files).
- **Distribution**: The intended distribution mechanism is `pip install -e .` from a local checkout (`README.md`). No PyPI publish step or release workflow has been configured yet (inferred from the absence of a publish workflow in `.github/workflows/`).

# Branching & working agreements

- Pull requests target `main` (`github:default-branch`)

# Architecture

wordtally is a minimal pure-Python CLI package with a two-module structure under `src/tally/` (`src/tally/__init__.py`, `src/tally/cli.py`, `src/tally/counter.py`).

**Package layout**

The source tree follows the `src`-layout convention, isolating importable code under `src/tally/` and tests under `tests/` (`pyproject.toml`). The single commit history shows all source files were created together (`README.md`).

**Module responsibilities**

- `src/tally/cli.py` — Command-line argument parsing and dispatch (inferred from the module name and the CLI design described in `README.md`).
- `src/tally/counter.py` — Core word-counting logic, kept separate from CLI concerns so it can be tested in isolation (inferred).
- `src/tally/__init__.py` — Package initialisation; likely re-exports public symbols from the two sibling modules (inferred).

**Entry point**

The `wordtally` console-script entry point is declared in `pyproject.toml` and wired to the CLI module; `pip install -e .` registers it on `PATH` (`README.md`).

**CI layer**

A GitHub Actions workflow at `.github/workflows/ci.yml` installs the package and runs `pytest` on each push (inferred from the commit message "Add CI workflow for testing with GitHub Actions" recorded for `.github/workflows/ci.yml`). No build artefacts are produced and no deployment step exists (inferred from the absence of any publish workflow in `.github/workflows/`).

**Dependency surface**

All declared dependencies are managed through `pyproject.toml`. The project is intentionally dependency-light; `pytest` is the only tool referenced in `README.md`. No third-party runtime libraries are evident (inferred from the minimal directory tree and the README's description of the tool as "tiny").

---

# Data model & flows

wordtally operates on plain text; it has no database, no persistent state, and no network I/O.

**Input**

One or more file paths are accepted as positional CLI arguments (`README.md`). Each file is read as a stream of text on the user's local filesystem (inferred from the CLI usage `wordtally notes.txt` shown in `README.md`).

**Processing pipeline**

```
CLI args (file paths)
      │
      ▼
src/tally/cli.py        — parse argv, open file(s), call counter
      │
      ▼
src/tally/counter.py    — tokenise text into words, accumulate counts
      │
      ▼
stdout                  — print total word count (or top-N, planned)
```

(inferred from the two-module layout and the README description)

**Word count output**

The default mode prints a total word count for the supplied file(s) (`README.md`). A `--top N` mode that surfaces the N most-common words is planned but not yet implemented (`README.md`); the counter module likely already accumulates per-word frequencies to support this future flag (inferred).

**Test data flow**

`tests/test_counter.py` exercises `src/tally/counter.py` directly, bypassing the CLI layer, confirming that the counter is a pure function or class with no side-effects beyond returning count data (inferred from the separate test file and the standard pytest invocation described in `README.md`).

**No persistent state**

There is no database schema, no file-based cache, and no network call in the data flow. Every run is stateless: input files are read, counts are computed in memory, results are written to stdout, and the process exits (inferred from the absence of any infra, storage, or network configuration in the repository tree).

# Security posture

## Overview

wordtally is a local-only, stateless CLI tool that reads text files from the filesystem and writes results to stdout. Its attack surface is narrow by design: no network exposure, no authentication, no persistent state, and no server component (inferred from the absence of any infra/deploy files in the directory tree and the CLI-only design described in `README.md`).

---

## Positive security properties

- **No network exposure**: The tool operates entirely offline, reading local files and writing to stdout. There is no HTTP server, socket listener, or outbound network call (inferred from the directory tree containing no server, framework, or networking configuration files).
- **No secrets or credentials**: The repository contains no secret handling, no API keys, no authentication tokens, and no `.env` files are referenced in any source or config path visible in the tree (inferred from the full directory listing showing only `.gitignore`, `README.md`, `pyproject.toml`, `src/tally/`, and `tests/`).
- **No database or persistent state**: Every invocation is stateless; data is read from user-supplied files, processed in memory, and discarded on exit (inferred from the absence of any database, cache, or storage configuration in the repository).
- **Minimal dependency surface**: All declared dependencies are governed by `pyproject.toml`. The README describes the tool as "tiny" and dependency-light (`README.md`), reducing supply-chain exposure.
- **Continuous integration**: A GitHub Actions workflow automatically runs the `pytest` suite on each push (``.github/workflows/ci.yml``), providing a baseline regression check that includes any security-relevant logic in the counter.
- **`src`-layout isolation**: Source code is isolated under `src/tally/` and tests under `tests/`, which prevents accidental import of test code in production installs (inferred from the directory tree).
- **`.gitignore` present**: A `.gitignore` file exists (`.gitignore`), reducing the risk of accidentally committing build artifacts, virtual environments, or sensitive local files.

---

## Risks and gaps

### 1. No dependency pinning or lock file (Medium risk)
`pyproject.toml` governs declared dependencies but no lock file (e.g., `requirements.txt`, `pip-tools`-generated `requirements.lock`, or `poetry.lock`) is present in the directory tree. Unpinned dependencies allow silent supply-chain drift on each fresh install (inferred from the absence of any lock file in the depth-2 tree).

**Recommendation**: Add a pinned lock file or use `pip-compile` / `uv lock` and commit the result. Regenerate it on a schedule and in CI.

---

### 2. No dependency vulnerability scanning in CI (Medium risk)
The CI workflow (`.github/workflows/ci.yml`) runs `pytest` but there is no evidence of a security scanner such as `pip-audit`, `safety`, or Dependabot configured in `.github/workflows/` or at the repository root (inferred from the directory tree showing only one workflow file added in commit `9e4783d`).

**Recommendation**: Add `pip-audit` or enable GitHub's Dependabot alerts and security updates for the repository. A one-line CI step (`pip-audit`) is sufficient for a project of this size.

---

### 3. No secret-scanning configuration (Low risk)
No `gitleaks`, `trufflehog`, or GitHub secret-scanning configuration file is present in the repository (inferred from the directory tree). While no secrets are currently present, the absence of a pre-commit or CI secret-scan hook means a future accidental commit of a credential would not be caught automatically.

**Recommendation**: Enable GitHub's native secret scanning (free for public repositories) and consider a `gitleaks` pre-commit hook.

---

### 4. File-path handling not independently verifiable (Low risk)
`src/tally/cli.py` accepts user-supplied file paths as CLI arguments (`README.md`). Whether the implementation validates or sanitises these paths (e.g., guards against path traversal or symlink attacks) cannot be confirmed without reading the source directly; the repo readings do not include file contents (inferred). For a local CLI tool operated by the same user who runs it, the practical risk is low, but it is worth verifying.

**Recommendation**: Review `src/tally/cli.py` and `src/tally/counter.py` to confirm that file opens are restricted to regular files and that error messages do not leak sensitive system information.

---

### 5. No SECURITY.md or responsible disclosure policy (Low risk)
No `SECURITY.md` file appears in the directory tree (inferred from the depth-2 listing). Without one, there is no documented channel for external reporters to disclose vulnerabilities privately.

**Recommendation**: Add a `SECURITY.md` at the repository root describing how to report security issues privately (GitHub has a built-in private vulnerability reporting feature that can be enabled at no cost).

---

## Summary table

| Area | Status | Risk |
|---|---|---|
| Network exposure | None | ✅ None |
| Secret / credential handling | None present | ✅ None |
| Dependency pinning | Missing lock file | ⚠️ Medium |
| Vulnerability scanning in CI | Not configured | ⚠️ Medium |
| Secret scanning | Not configured | 🔵 Low |
| File-path input validation | Unverified | 🔵 Low |
| Responsible disclosure policy | Missing `SECURITY.md` | 🔵 Low |

# Hot spots

- **`--top N` flag not implemented**: The README documents `wordtally notes.txt --top 5` as a planned feature but explicitly marks it as not yet implemented (`README.md`). This means `src/tally/cli.py` and `src/tally/counter.py` are likely stubs or incomplete with respect to frequency ranking (inferred).
- **Single-commit codebase**: Every source file — `src/tally/__init__.py`, `src/tally/cli.py`, `src/tally/counter.py`, `tests/test_counter.py`, `pyproject.toml`, `.github/workflows/ci.yml` — was introduced in a single commit (`9e4783d`). There is no revision history to indicate which files attract repeated edits or bug fixes (inferred from the high-churn list showing 1 touch each for all files).
- **CI workflow is brand-new**: `.github/workflows/ci.yml` was added only in `9e4783d` ("Add CI workflow for testing with GitHub Actions"). Its configuration has never been iterated on and may contain gaps (e.g., no matrix of Python versions, no linting step) (inferred).
- **Test coverage limited to counter**: Only `tests/test_counter.py` exists, targeting `src/tally/counter.py`. There is no corresponding test file for `src/tally/cli.py`, leaving CLI argument parsing and end-to-end behaviour unverified by automated tests (inferred from the directory tree showing a single test file).

---

# Tech-debt register

| ID | Description | Location | Severity |
|----|-------------|----------|----------|
| TD-01 | `--top N` feature is planned in the README but not implemented; placeholder or missing code may exist in the CLI/counter modules | `README.md`, `src/tally/cli.py`, `src/tally/counter.py` | Medium |
| TD-02 | No lock file (`requirements.txt`, `pip-compile` output, or `uv.lock`) committed alongside `pyproject.toml`; dependency versions can drift silently on each fresh install | `pyproject.toml` | Medium |
| TD-03 | No CLI integration tests; `tests/test_counter.py` exercises only the counter module in isolation, leaving CLI argument parsing untested | `tests/test_counter.py` | Medium |
| TD-04 | No dependency vulnerability scanning in CI; the sole workflow runs `pytest` with no `pip-audit` or Dependabot step | `.github/workflows/ci.yml` | Medium |
| TD-05 | No `SECURITY.md` or responsible-disclosure policy in the repository root | (inferred from directory tree showing no such file) | Low |
| TD-06 | No linting or code-style enforcement (e.g., `ruff`, `flake8`, `black`) configured in `pyproject.toml` or in the CI workflow | `pyproject.toml`, `.github/workflows/ci.yml` | Low |

All severity ratings are (inferred) from the absence of corresponding configuration or test files in the depth-2 directory tree.

---

# Recent incidents (last 90d)

No incidents are recorded. The repository contains a single commit (`9e4783d` — "Add CI workflow for testing with GitHub Actions"), which is an additive scaffolding change rather than a bug fix or rollback (`README.md`, `.github/workflows/ci.yml`). No TODO/FIXME markers appear in any file, and no high-churn files indicative of repeated incident-driven patches are present (inferred from the high-churn list showing exactly 1 touch per file).

---

# Open questions for operator

1. **`--top N` priority**: The README describes `--top N` as "planned" (`README.md`). Should this feature be included in the first sprint, or is total-word-count the only required deliverable for now?

2. **Target Python versions**: The CI workflow was just added (`.github/workflows/ci.yml`) but the repo readings do not reveal which Python version(s) it tests against. Should CI run a matrix (e.g., 3.9, 3.11, 3.12) or is a single version sufficient?

3. **Distribution channel**: The README documents `pip install -e .` from a local checkout (`README.md`), but no PyPI publish workflow exists. Is PyPI publication (or another distribution channel) a goal for this project?

4. **Dependency pinning policy**: There is no lock file alongside `pyproject.toml` (`pyproject.toml`). Should a pinned lock file be introduced now, and if so, which toolchain (`pip-compile`, `uv`, `poetry`)?

5. **Scope of testing**: Only `tests/test_counter.py` exists. Should CLI-level integration tests (invoking the `wordtally` entry point end-to-end) be added, and is there a minimum coverage threshold the operator wants enforced?

6. **Security scanning**: No vulnerability scanner (`pip-audit`, Dependabot) is configured (`.github/workflows/ci.yml`). Should one be added before the first public release?
