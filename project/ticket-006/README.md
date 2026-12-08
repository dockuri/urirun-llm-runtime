# Ticket 006: Expose --version flag in urirun-llm CLI (#11)

- **ID**: ticket-006
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-08

## Goal and scope

Expose `-V` / `--version` CLI version introspection on `urirun-llm` (`urirun_llm_runtime/cli.py`) using package metadata / `VERSION` and cover it with unit tests (`tests/test_cli_version.py`) to resolve `PYTHON-DIST-002` (closes #11).

## Acceptance criteria

- [x] AC-01: `urirun-llm --version` and `-V` print `urirun-llm <version>` and exit `0`.
- [x] AC-02: `tests/test_cli_version.py` and the full repository test suite pass; `ruff` and `./project/governance-check.sh` pass; `PYTHON-DIST-002` is cleared.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
