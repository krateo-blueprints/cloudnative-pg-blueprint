---
type: Runbook
title: Releasing the cloudnative-pg blueprint
description: The tag rule for a chart that mirrors upstream's version instead of being stamped from the tag, and what release-tag.yaml refuses.
resource: cloudnative-pg
tags:
  - krateo
  - release
  - runbook
  - oci
  - postgresql
timestamp: 2026-11-17T00:00:00+00:00
---
# Release

## The tag rule

**Tag exactly `0.29.1`.**

`Chart.yaml` carries a **literal** version, not the `CHART_VERSION` placeholder that
`release-tag.yaml` substitutes from the git tag. `release-tag.yaml` treats the placeholder as
opt-in, so a literal version is preserved — but the tag still has to match it, or the archive
published under tag `X` would carry version `0.29.1` and the two would disagree.

The publishing standard provides for this under *charts that version independently*: a chart
whose version is a served API version other charts depend on commits a literal version rather
than being stamped.

## What a release does

1. `lint.yaml` must already have **succeeded** on the commit. `release-tag.yaml` refuses a
   commit no lint run ever passed on, so a quiet check list cannot read as success.
2. `CHARTS_PUBLISH_TOKEN` must be present, and is checked **before** anything is pushed, so a
   missing token fails the release rather than leaving GHCR holding a version the Marketplace
   index never receives.
3. The chart is packaged once and published twice with the same bytes: to
   `oci://ghcr.io/krateo-blueprints/charts/cloudnative-pg:0.29.1`, then to the index by the
   organisation's publisher, on the **operators** channel.

## Bumping the upstream version

Change `version`, `appVersion` and the dependency version **together** — they must stay equal
to upstream's — then tag the new number. Changing the version moves the served apiVersion
(`composition.krateo.io/v0-29-1`), so on any cluster with live instances of `CloudnativePg` that is a migration and
needs planning, not just a tag.
