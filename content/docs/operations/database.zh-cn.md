---
title: 数据库与迁移
description: 使用 Makefile 中的 LANTAI_DB_DSN 和 migrate-up 目标。
weight: 20
---

仓库 Makefile 的数据库迁移目标为：

```bash
make migrate-up
```

目标使用 migrate -path migrations -database "$(LANTAI_DB_DSN)" up。配置键 LANTAI_DB_DSN 未设置时，Makefile 默认连接 postgres://postgres:lantai@localhost:5434/lantai?sslmode=disable。这是仓库注明的本地开发默认值。

自定义数据库连接时通过环境变量 LANTAI_DB_DSN 覆盖。迁移文件位于 migrations/。部署前请由维护者补充备份、回滚、升级顺序和生产数据库要求；这些流程尚未在当前仓库中形成完整运维手册。
