---
title: 安全与实现护栏
description: 了解租户隔离、能力审批、工作流边界和代码依赖规则。
weight: 20
---

仓库 AGENTS.md 明确列出 15 条实现护栏。关键规则包括：

- 数据库查询必须带 tenant_id 条件；特定跨租户任务领取例外必须有指定 SQL 注释。
- Agent 的能力调用必须经过 Broker；有副作用的 Capability 需要幂等和补偿或相应审批约束。
- 新建沙箱的网络策略默认是 DenyAll；未经扫描通过的插件包不能进入 active 状态。
- 工作流 loop 和 map 必须声明上限；人工任务超时不能自动批准。
- workflow/interpreter 不执行 IO；业务规则不能写入 cmd/ 或 pkg/。

完整规则、依赖方向和逐条门禁见仓库 AGENTS.md 与 docs/c15-repo-guardrails.md。本文只摘录摘要，字段和例外以源文件为准。
