---
title: 仓库结构
description: 认识兰台的服务入口、内部领域与协议目录。
weight: 20
---

兰台是一个 Go 模块：`github.com/kalandramo/lantai`。服务入口位于 `cmd/`，领域实现位于 `internal/`，公开包位于 `pkg/`。`proto/`、`schemas/`、`capabilities/` 与 `migrations/` 分别存放协议定义、JSON Schema、能力清单和数据库迁移。

仓库 `AGENTS.md` 规定新增 Go 文件必须遵循 `docs/c15-repo-guardrails.md` 的目录骨架。开始改动前，请先阅读该文件和目标领域已有的 `doc.go`。

## 当前代码与设计文档 {#scope}

仓库目前同时包含服务入口、部分领域代码和详细设计契约。设计文档描述的沙箱、插件扫描、生产部署、高可用等目标，不应据此视为已经交付。判断实现状态时请直接查看代码、测试和仓库发布记录。
