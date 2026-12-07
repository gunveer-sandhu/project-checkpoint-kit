# Design notes

## The problem

A conversation is a poor sole record for a project that continues across sessions. Decisions, evidence, work status, and instructions become mixed together. A new agent needs a compact entry point and a way to distinguish what is current, what is historical, and what remains uncertain.

This draft externalizes those responsibilities into durable artifacts. It uses progressive retrieval: start with a small map, then read only the records and procedures needed for the next task. The same workflow applies across software, research, operations, and other domains.

## Core decisions

| Decision | Reason | Tradeoff |
| --- | --- | --- |
| Four initial artifacts | Separate policy, current state, task records, and continuation | More structure than a single note |
| Plain Markdown and CSV | Human review and broad tool access without a service | No database constraints or transactions |
| Stable work IDs | Preserve task identity across renames and row movement | Someone must reconcile duplicates |
| Evidence tied to scope | Make completion claims inspectable | The evidence still needs substantive review |
| Exact continuation cursor | Resume without reconstructing the old chat | Handoffs can become stale and must be reconciled |
| One writer for canonical state | Avoid casual overlapping writes | Shared-state updates can become a coordination bottleneck |
| Optional history and guides | Keep startup reading small | Large projects need explicit maintenance |
| Small local initializer/checker | Handle repetitive structure deterministically | It cannot judge project truth or agent compliance |

## Information ownership

Start Here defines the objective, standing constraints, and location of canonical records. State summarizes the current situation and links work IDs. Work owns task status, scope, evidence, and next action. Handoff points to the latest actionable cursor; it cannot override policy or replace the work ledger.

History records dated decisions and observations when useful. An edit timestamp indicates when a record changed, not when its facts were observed. New evidence can supersede an old conclusion while the old observation remains historically accurate.

## Partial progress and uncertain effects

Progress is useful even when an entire task is unfinished. The record must say which scope was completed and which remains. Completing a partition does not complete its parent.

An attempted external action can have an unknown result. A timeout is not a failure receipt. Save the operation identifier and inspect the destination before a retry. Continue independent authorized work while the affected action is unresolved.

## Context and authority

Project documents inherit the authority explicitly given to them. They do not outrank the host or current user instructions. External sources can support factual claims; they do not authorize new actions. An existing user authorization should not be repeatedly requested merely because an agent changed.

## Why the helper is small

The helper creates a new .context directory and checks record structure. It uses only Python's standard library. It intentionally does not install connectors, operate a database, inject context into hosts, infer missing project facts, or mutate existing state during checks.

Markdown content is checked for presence and nonempty text. CSV checks cover the exact header, field counts, unique IDs, statuses, timezone-aware update timestamps, and required fields for each status. This is a useful floor, not a semantic validator.

## What would justify more engineering

Add a feature when observed use reveals a specific problem. Possible future work includes host-specific bootstrap hooks, a schema migration tool, evidence-link checking, or a backend with real revision-aware writes. Measure the problem first. Avoid turning a portable workflow into a hosted platform before users need one.
