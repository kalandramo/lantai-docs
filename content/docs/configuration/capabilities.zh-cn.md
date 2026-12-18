---
title: 能力清单
description: 使用 schemas/capability.schema.json 核对能力清单字段。
weight: 20
---

能力清单由 `schemas/capability.schema.json` 约束。必要字段包括 `name`、`version`、`kind`、`summary`、`risk`、`data_class_out`、`timeout_max` 和 `provider`。`kind` 当前允许 `invoke` 或 `event`；`risk` 允许 `low`、`medium` 或 `high`。

当 `side_effect` 为 `command` 时，Schema 要求 `idempotency`。仓库护栏还规定有副作用的调用需要幂等处理和补偿；不可补偿的操作必须满足相应的风险与人工审批约束。逐项以 Schema 和 `AGENTS.md` 为准。

当前仓库包含 `capabilities/contract.update_status.v2.yaml` 和 `capabilities/contract.revert_status.v2.yaml` 两份合同状态示例清单。运行 `make capability-lint` 可执行仓库定义的能力清单检查。
