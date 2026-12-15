# Ticket 008: Adopt wellmanifest/registry Policy DSL v1.1 compilation for route_catalog.yaml (PLF-35599)

- **ID**: ticket-008
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

Adopt `wellmanifest/registry` Policy DSL v1.1 compilation for
`docs/llm/route_catalog.yaml` (`PLF-35599`):

- Add `src/registry/route-catalog.registry.policy` (`SOURCE ROUTE_CATALOG`,
  `COLLECTION_KEY = "routes.*"`, `PROJECTION ROUTE_CATALOG_V1`, `RULE REG-SEC-001`, `RULE REG-ROUTE-001`).
- Compile `src/registry/generated/route-catalog.projection.json`, `.meta.json`, and `.toon` (14 routes).
- Verify without external runtime dependencies in `tests/test_route_catalog_registry_dsl.py`.

## Acceptance criteria

- [x] AC-01: `wellmanifest_registry.cli validate`, `build`, `check`, and `verify` pass cleanly (14 routes).
- [x] AC-02: `tests/test_route_catalog_registry_dsl.py`, `./project/governance-check.sh --base origin/main` (`GOV-PASS`), and `wellman check` pass with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
