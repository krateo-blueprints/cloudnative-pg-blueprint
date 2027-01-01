---
type: Log
title: cloudnative-pg changelog
description: Notable changes to the cloudnative-pg blueprint, with the measurements that settled each decision.
resource: cloudnative-pg
tags:
  - krateo
  - changelog
  - log
  - postgresql
timestamp: 2026-11-17T00:00:00+00:00
---
# Log

## 0.30.1

- Still upstream 0.30.0. Text fields are checked before anything is installed: a text that the vendor's chart can't take is refused, and the order's
  status names the check.
- The release accepts a higher patch version than upstream's, for a repair of our own like this one.

## 0.30.0

Wraps upstream 0.30.0 (operator 1.31.0), the first published chart with the fix for GHSA-725c-v6f3-3fwv. The operator restarts
every existing database once when it is upgraded. New databases that name no image get PostgreSQL 19.
The package has a README of its own that says what stays after deleting it.

## 0.29.1 — initial

Created 2026-11-17.

To publish this component from a registry Krateo controls. The upstream chart already ships a
root `values.schema.json`, so unlike the `kyverno` blueprint this fixes no defect: it moves the
source of truth and nothing else.

### Decisions, and what settled them

**The chart mirrors upstream's version.** A composition's served apiVersion derives from the
chart version, so a krateo-specific version line would have moved `CloudnativePg` from
upstream's number to `0.1.0` and made every installer pin change a GVK migration. Mirroring
keeps the pin change `repo:`-only. Measured on demo on 2026-11-17: `cloudnative-pg` served
`composition.krateo.io/v0-29-1` with one live instance, and `external-secrets` served
`v2-14-0` with one, so the migration would have been real rather than theoretical.

**The root is closed; the subchart key is open.** The first draft declared only `global` and
closed the root around it. That would have failed **every** install: `coalesceDeps` always
creates a key per dependency and merges its defaults in, and helm validates this schema against
the coalesced result. Corrected before publishing, from helm v3.21.3's source
(`chartutil.ToRenderValues` -> `CoalesceValues` -> `ValidateAgainstSchema`).

**Workflows are byte-identical copies** from `krateo-blueprints/ingress-blueprint`, the existing
repository for upstream wrapper charts on this channel, so they stay diffable against their
source rather than drifting independently.
