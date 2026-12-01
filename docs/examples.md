---
type: ExampleIndex
title: cloudnative-pg examples
description: Index of runnable examples for the cloudnative-pg blueprint, starting with the composition as the installer emits it.
resource: cloudnative-pg
tags:
  - krateo
  - examples
  - postgresql
timestamp: 2026-11-17T00:00:00+00:00
---
# Examples

## basic

[examples/basic/composition.yaml](../examples/basic/composition.yaml) is the composition as the
installer emits it: no values, so the upstream chart runs on its own defaults.

It is the realistic case rather than a demonstration of the values surface, because
`componentValues.cloudnative-pg` is not declared in the installer today, so an empty `spec` is
the only shape an installer-managed instance can have.
