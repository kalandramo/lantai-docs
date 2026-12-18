---
title: Security and implementation guardrails
description: Review tenant isolation, capability approvals, workflow boundaries, and dependency rules.
weight: 20
---

The repository AGENTS.md lists 15 implementation guardrails. Key rules include:

- Database queries must include a tenant_id condition. The documented cross-tenant task claim exception requires a specific SQL comment.
- Agent capability calls must go through the Broker. Side-effecting Capabilities require idempotency and compensation or the documented approval constraints.
- New sandbox instances default to DenyAll network policy; plugin packages that have not passed scanning cannot become active.
- Workflow loop and map nodes must declare limits; human task timeouts cannot auto-approve.
- workflow/interpreter performs no IO; business rules do not belong in cmd/ or pkg/.

See the complete rules, dependency directions, and corresponding checks in the source repository AGENTS.md and docs/c15-repo-guardrails.md. This is a summary; consult the source files for exact fields and exceptions.
