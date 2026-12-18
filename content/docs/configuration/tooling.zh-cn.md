---
title: 构建工具配置
description: 查阅 Go、Buf、sqlc 和数据库迁移配置文件。
weight: 30
---

仓库根目录中的工具配置如下：

| 文件 | 用途 |
| --- | --- |
| `go.mod` | Go 模块路径、Go 版本和依赖版本 |
| `buf.yaml` | Protobuf 模块、Lint 与兼容性检查规则 |
| `buf.gen.yaml` | Protobuf 代码生成插件与输出 |
| `sqlc.yaml` | PostgreSQL 查询、Schema 与 Go 代码生成设置 |
| `migrations/` | 数据库迁移文件 |

配置键和依赖版本应直接查阅这些文件。仓库 Go 模块声明为 `github.com/kalandramo/lantai`，Go 版本为 `1.27.1`。
