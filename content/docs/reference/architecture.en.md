---
title: Architecture overview
description: Explore the domain boundaries for workflows, capabilities, channels, sandboxing, and platform assembly.
weight: 10
---

The Lantai repository places service entry points under cmd/, domain implementations under internal/, and cross-domain assembly at internal/platform. Main domains include workflows, Agent Runtime, capability catalog and Broker, plugin protocol, channel gateway, sandbox, control plane, and audit.

## Core boundaries {#boundaries}

- internal/workflow/interpreter is designed as a pure computation layer with no database or network IO; the engine interprets its commands and handles persistence and scheduling.
- Agent and workflow Capability calls go through the internal/capability/broker.Broker interface; agent/runtime does not depend on concrete connectors.
- internal/channel/gateway remains channel-agnostic, with concrete channel adapters in separate subdirectories.
- Calls requiring tenant and budget data read ExecContext from context; database queries must be constrained by tenant.
- The plugin process protocol is defined in proto/plugin/v1; Protobuf files live under proto/.

These are constraints in the repository architecture and implementation guardrails. They describe design intent and code boundaries, not production readiness or deployment status. See docs/a1-architecture.md and docs/c15-repo-guardrails.md in the source repository.
