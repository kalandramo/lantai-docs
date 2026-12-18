---
title: 架构概览
description: 了解工作流、能力、渠道、沙箱和平台装配的领域边界。
weight: 10
---

兰台仓库把服务入口放在 cmd/，领域实现放在 internal/，并以 internal/platform 作为跨领域装配边界。主要领域包括工作流、Agent Runtime、能力目录与 Broker、插件协议、渠道网关、沙箱、控制面和审计。

## 核心边界 {#boundaries}

- internal/workflow/interpreter 被设计为纯计算层，不执行数据库或网络 IO；由 engine 解释其命令并负责持久化和调度。
- Agent 与工作流调用 Capability 时经 internal/capability/broker.Broker 接口；agent/runtime 不直接依赖具体连接器。
- internal/channel/gateway 保持渠道无关，具体渠道适配器放在独立子目录。
- 需要租户和预算信息的调用从 context 读取 ExecContext；数据查询必须受租户条件约束。
- 插件进程间协议由 proto/plugin/v1 定义；Protobuf 文件位于 proto/。

这些是仓库架构与实现护栏中的约束。它们描述目标和代码边界，不构成生产可用性或部署状态声明。深入说明见仓库 docs/a1-architecture.md 和 docs/c15-repo-guardrails.md。
