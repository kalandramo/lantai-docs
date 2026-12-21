---
title: "Capability Limiter 验收"
description: "源文件：spec/acceptance/capability-rate-limiter.md"
type: docs
aliases: ["/zh-cn/spec/source/acceptance/capability-rate-limiter/"]
---

源文件：[spec/acceptance/capability-rate-limiter.md](https://github.com/kalandramo/lantai/blob/1d3c2517679e340a574b1b8a4271a07093869578/spec/acceptance/capability-rate-limiter.md) · 提交：`1d3c2517679e340a574b1b8a4271a07093869578`。

状态：Limiter adapter 已实现并通过 PG16 集成验收；本文件不代表 production Broker 已装配。

| 场景 | 验收方式 | 状态 |
|---|---|---|
| 默认零限制 | PG16 集成测试确认允许调用且不创建状态 | 已实现并验证 |
| 租户 RPS | PG16 集成测试覆盖容量与拒绝；回填通过数据库时钟验证 | 已实现并验证 |
| Run 调用上限 | PG16 集成测试覆盖累计上限和 20 路并发边界 | 已实现并验证 |
| 原子回滚 | Run 上限拒绝后确认租户令牌回滚 | 已实现并验证 |
| 租户隔离 | NOBYPASSRLS 角色无法读取或更新另一租户的桶与 Run 计数 | 已实现并验证 |
| 多副本共享和重启 | 两个 adapter 共用数据库验证并发上限；独立进程重启仍未验证 | 部分验证 |
| Broker 生产装配 | 由后续独立切片验收 | 未完成 |
