---
title: Workflow schema
description: Review Flow fields and node constraints in schemas/flow.schema.json.
weight: 10
---

Workflow definitions follow `schemas/flow.schema.json` in the repository. `apiVersion` is fixed to `flow/v1` and `kind` to `Flow`. The schema requires `metadata`, `triggers`, and `nodes`. Consult the file for accepted trigger types, node types, fields, and combinations.

Defined node types include `capability`, `agent`, `switch`, `human_task`, `wait`, `loop`, `map`, `parallel`, `subflow`, `code`, `transform`, `channel.send`, `channel.reply`, `end`, and `fail`. The contract defining a type does not by itself mean its runtime implementation is complete.

For example, `loop.max_iterations` is capped at 100; `map.max_items` is capped at 1000 and `map.max_concurrency` at 50; `human_task.on_timeout.action` accepts only `escalate`, `reject`, or `manual`. Check the schema for all other fields and combinations.

## Branching and execution boundaries {#execution}

The repository guardrails require branching to come from DSL `switch`, `when`, or `on_result` expressions. An Agent output field must not directly choose a jump target. See [C15 repository guardrails](/en/docs/reference/guardrails/). This page does not provide a complete workflow example that has not been verified against the repository.
