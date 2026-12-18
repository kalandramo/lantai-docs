---
title: 环境与构建
description: 使用 Go 1.27.1 模块构建源码并运行测试。
weight: 10
---

## 准备环境 {#prerequisites}

`go.mod` 声明 Go `1.27.1`。克隆仓库并进入根目录：

```bash
git clone https://github.com/kalandramo/lantai.git
cd lantai
```

## 构建和测试 {#build-test}

以下目标定义于仓库根目录的 `Makefile`：

```bash
make build
make test
```

`make build` 执行 `go build ./...`；`make test` 执行 `go test ./... -race -count=1`。依赖服务未启动时，涉及外部设施的测试可能无法通过。

## 运行结构检查 {#checks}

提交代码前，仓库 `AGENTS.md` 列出的自检目标为：

```bash
make structure-check
make dep-check
make tenant-isolation-check
make capability-lint
make lint
make test
```

这些命令检查目录结构、包依赖方向、SQL 租户隔离、能力清单、静态分析和 Go 测试。Buf 与 sqlc 相关目标见[运维检查](/zh-cn/docs/operations/checks/)。
