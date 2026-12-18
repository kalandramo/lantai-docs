---
title: Build tool configuration
description: Find the Go, Buf, sqlc, and database migration configuration files.
weight: 30
---

Tool configuration lives in the repository root:

| File | Purpose |
| --- | --- |
| `go.mod` | Go module path, Go version, and dependency versions |
| `buf.yaml` | Protobuf module, lint, and compatibility rules |
| `buf.gen.yaml` | Protobuf code generation plugins and output |
| `sqlc.yaml` | PostgreSQL queries, schema, and Go code generation settings |
| `migrations/` | Database migration files |

Consult these files directly for configuration keys and dependency versions. The Go module is `github.com/kalandramo/lantai` and declares Go `1.27.1`.
