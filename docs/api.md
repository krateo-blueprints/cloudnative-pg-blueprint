---
type: API
title: cloudnative-pg API
description: The CloudnativePg CRD generated from this chart's values.schema.json, and why the served apiVersion forces the chart to mirror upstream's version.
resource: cloudnative-pg
tags:
  - krateo
  - api
  - crd
  - schema
  - postgresql
timestamp: 2026-11-17T00:00:00+00:00
---
# API

core-provider generates a CRD from this chart's `values.schema.json`:

| | |
|---|---|
| kind | `CloudnativePg` |
| group | `composition.krateo.io` |
| served version | `composition.krateo.io/v0-30-1` |
| scope | namespaced |

## The served version is derived from the chart version

`composition.krateo.io/v0-30-1` comes from chart version `0.30.1`. **That is why this chart follows upstream's
version instead of carrying its own line,** and only a repair of our own raises the patch version: changing the chart version moves the served
apiVersion, and moving the served apiVersion on a component with live composition instances is a
GVK migration, not a version bump.

## spec

`spec.global` and `spec.cloudnative-pg` are objects, and nothing inside them is validated by
admission — see [configuration.md](configuration.md) for why. A bad value is therefore caught at
helm render time, surfacing as `ChartRenderable=False` on the composition rather than as a
rejected write.
