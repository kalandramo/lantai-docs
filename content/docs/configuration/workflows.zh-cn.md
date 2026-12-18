---
title: 工作流 Schema
description: 查阅 schemas/flow.schema.json 中定义的 Flow 字段和节点约束。
weight: 10
---

工作流定义遵循仓库中的 `schemas/flow.schema.json`，其 `apiVersion` 固定为 `flow/v1`，`kind` 固定为 `Flow`。Schema 要求 `metadata`、`triggers` 和 `nodes`；可用触发类型、节点类型和每个节点的字段均以该文件为准。

已定义的节点类型包括 `capability`、`agent`、`switch`、`human_task`、`wait`、`loop`、`map`、`parallel`、`subflow`、`code`、`transform`、`channel.send`、`channel.reply`、`end` 与 `fail`。这表示契约支持这些类型，不代表每个类型都已有完整运行时实现。

约束示例：`loop.max_iterations` 最大为 100；`map.max_items` 最大为 1000，`map.max_concurrency` 最大为 50；`human_task.on_timeout.action` 只能是 `escalate`、`reject`、`manual`。请在 Schema 中核对其余字段与组合规则。

## 分支与执行边界 {#execution}

仓库护栏规定分支走向来自 DSL 的 `switch`、`when` 或 `on_result`，不能直接把 Agent 输出字段当作跳转目标。详细设计见 [C15 仓库护栏](/zh-cn/docs/reference/guardrails/)；这里不提供尚未由仓库文档验证的完整工作流样例。
