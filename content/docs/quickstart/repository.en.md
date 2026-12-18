---
title: Repository layout
description: Find Lantai service entry points, internal domains, and protocol directories.
weight: 20
---

Lantai is the Go module `github.com/kalandramo/lantai`. Service entry points are under `cmd/`, domain implementations under `internal/`, and public packages under `pkg/`. The `proto/`, `schemas/`, `capabilities/`, and `migrations/` directories contain protocol definitions, JSON Schemas, capability manifests, and database migrations.

The repository `AGENTS.md` requires new Go files to follow the directory skeleton in `docs/c15-repo-guardrails.md`. Read that file and the target domain's existing `doc.go` before making changes.

## Current code and design documents {#scope}

The repository contains service entry points, some domain code, and detailed design contracts. Goals described for sandboxing, plugin scanning, production deployment, and high availability should not be treated as shipped features without checking the code, tests, and release records.
