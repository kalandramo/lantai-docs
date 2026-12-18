---
title: Capability manifests
description: Check capability manifest fields against schemas/capability.schema.json.
weight: 20
---

Capability manifests are constrained by `schemas/capability.schema.json`. Required fields include `name`, `version`, `kind`, `summary`, `risk`, `data_class_out`, `timeout_max`, and `provider`. `kind` accepts `invoke` or `event`; `risk` accepts `low`, `medium`, or `high`.

When `side_effect` is `command`, the schema requires `idempotency`. Repository guardrails also require idempotency handling and compensation for side effects; an operation without compensation must meet the documented risk and human approval constraints. Check the schema and `AGENTS.md` for exact rules.

The repository currently contains `capabilities/contract.update_status.v2.yaml` and `capabilities/contract.revert_status.v2.yaml` as example contract status manifests. Run `make capability-lint` for the repository's capability manifest check.
