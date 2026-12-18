---
title: Environment and build
description: Build from source and run tests with the Go 1.27.1 module declaration.
weight: 10
---

## Prerequisites {#prerequisites}

`go.mod` declares Go `1.27.1`. Clone the repository and enter its root:

```bash
git clone https://github.com/kalandramo/lantai.git
cd lantai
```

## Build and test {#build-test}

These targets are defined in the repository root `Makefile`:

```bash
make build
make test
```

`make build` runs `go build ./...`; `make test` runs `go test ./... -race -count=1`. Tests that use external services may need those services to be available.

## Run repository checks {#checks}

The repository `AGENTS.md` lists these checks before submitting code:

```bash
make structure-check
make dep-check
make tenant-isolation-check
make capability-lint
make lint
make test
```

They check directory structure, package dependency direction, SQL tenant isolation, capability manifests, static analysis, and Go tests. See [operations checks](/en/docs/operations/checks/) for Buf and sqlc targets.
