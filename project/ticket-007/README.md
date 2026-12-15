# Ticket 007: Align required-checks repository with if-uri/urirun-llm-runtime (PLF-35599 prereq)

- **ID**: ticket-007
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

Align `.governance/required-checks.json` `"repository"` field from
`"dockuri/urirun-llm-runtime"` to `"if-uri/urirun-llm-runtime"` so
`GOV-SYNC-001` passes on this repository (prerequisite for `PLF-35599`).

## Acceptance criteria

- [x] AC-01: `./project/governance-check.sh --base origin/main` passes (`GOV-PASS`, 0 errors).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
