---
title: Database and migrations
description: Use LANTAI_DB_DSN and the migrate-up target from the Makefile.
weight: 20
---

The repository Makefile provides this migration target:

```bash
make migrate-up
```

It runs migrate -path migrations -database "$(LANTAI_DB_DSN)" up. If LANTAI_DB_DSN is unset, the Makefile defaults to postgres://postgres:lantai@localhost:5434/lantai?sslmode=disable, documented as the local development default.

Override the connection using the LANTAI_DB_DSN environment variable. Migration files are under migrations/. Maintainers still need to document backups, rollback, upgrade order, and production database requirements; the current repository does not contain a complete operations runbook for them.
