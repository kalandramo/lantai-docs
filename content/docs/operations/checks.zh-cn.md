---
title: 检查与代码生成
description: 运行 Makefile 中定义的结构、依赖、协议和代码生成检查。
weight: 10
---

仓库根目录 Makefile 定义了下列目标：

```bash
make structure-check
make dep-check
make tenant-isolation-check
make capability-lint
make vet
make lint
make test
make proto-lint
make proto-breaking
make sqlc-generate
make gen
make build
```

make gen 依次执行 make proto-lint、make sqlc-generate 和 buf generate。make proto-breaking 使用 buf breaking --against '.git#branch=main'。

完整提交前检查清单见仓库根目录 AGENTS.md。检查目标依赖相应工具；安装方式和版本要求应以仓库 CI 配置及工具文档为准。
