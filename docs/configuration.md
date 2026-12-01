---
type: Configuration
title: cloudnative-pg configuration
description: The value surface of the cloudnative-pg blueprint: a closed root with global and the upstream passthrough key, and why helm forces that key open.
resource: cloudnative-pg
tags:
  - krateo
  - configuration
  - values
  - postgresql
timestamp: 2026-11-17T00:00:00+00:00
---
# Configuration

```
root additionalProperties: false
  global     type object, open    injected by the installer, propagated to the subchart
  cloudnative-pg  type object, open    passthrough to the upstream chart
```

## Why `cloudnative-pg` is open rather than typed

Because helm forces it, not as a preference.

helm validates a chart's `values.schema.json` against **coalesced** values, not against what a
caller supplied: `chartutil.ToRenderValues` runs `CoalesceValues` first and
`ValidateAgainstSchema` on the result, and `coalesceDeps` always creates a key named after each
dependency and merges that dependency's own defaults into it. So this chart's values **always**
carry the upstream chart's full default set under `cloudnative-pg`, whatever this repository's
`values.yaml` says. A closed or typed node there would refuse the chart's own defaults at every
install and upgrade.

The consequence, stated plainly: the generated CRD also accepts anything under
`spec.cloudnative-pg`. That is a cost of helm's coalescing rather than a choice. Typing upstream's
entire values surface is the only way to close it, and would mean maintaining a mirror that
drifts on every upstream release for keys nobody sets.

## Why the root is closed, and why `global` is declared

The root accepts nothing but the two keys above. `global` is declared because the installer
injects it, so a closed root must validate it; the installer's component contract requires this,
and a publish cannot catch its absence because `helm lint` validates `values.yaml`, which has
no `global`.

## What the installer can set today

Nothing. `componentValues.cloudnative-pg` is not declared in the installer's own
`values.schema.json`, and `componentValues` is `additionalProperties: false`, so no value can
reach this chart from an Installer CR. Changing that is a deliberate two-part change: declare the
key in the installer **first**, since the CRD must offer it before any CR can carry it.
