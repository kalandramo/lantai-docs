---
title: Checks and code generation
description: Run structure, dependency, protocol, and code generation checks from the Makefile.
weight: 10
---

The repository root Makefile defines these targets:

```bash
make structure-check
make dep-check
make tenant-isolation-check
make capability-lint
make vet
make lint
make test
make proto-lint
make proto-breaking
make sqlc-generate
make gen
make build
```

make gen runs make proto-lint, make sqlc-generate, and buf generate in order. make proto-breaking runs buf breaking --against '.git#branch=main'.

The complete pre-submit checklist is in the repository root AGENTS.md. Targets require their respective tools; use the repository CI configuration and tool documentation for installation and version requirements.
