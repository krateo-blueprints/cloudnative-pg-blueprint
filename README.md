# cloudnative-pg-blueprint

## What is this

Krateo blueprint wrapping the upstream [`cloudnative-pg`](https://github.com/cloudnative-pg/charts) Helm chart, pinned as an installer
component and published to `oci://ghcr.io/krateo-blueprints/charts/cloudnative-pg` on the **operators**
channel.

To publish this component from a registry Krateo controls. The upstream chart already ships a
root `values.schema.json`, so unlike the `kyverno` blueprint this fixes no defect: it moves the
source of truth and nothing else.

## Install

Not installed directly. It is pinned as a component of the Krateo installer and rendered as a
composition by core-provider, which generates a `CloudnativePg` CRD from this chart's
`values.schema.json` and serves it at `composition.krateo.io/v0-30-0`.

```yaml
# the installer's component pin
- name: cloudnative-pg
  version: "0.30.0"
  repo: oci://ghcr.io/krateo-blueprints/charts
```

## Configure

Two keys, and both are open objects:

| key | what it is |
|---|---|
| `global` | injected by the installer at install time, and propagated by helm to the upstream subchart |
| `cloudnative-pg` | passthrough to the upstream chart |

The root is **closed** — no other key is accepted. See [docs/configuration.md](docs/configuration.md)
for why `cloudnative-pg` must be open rather than typed.

## What this chart changes about upstream

Nothing. `values.yaml` sets no value deliberately, because the installer declares no
`componentValues.cloudnative-pg` and inventing defaults would silently change a component that is live.

## Examples

[examples/basic](examples/basic) — the composition as the installer emits it. See
[docs/examples.md](docs/examples.md).

## Docs

- [docs/configuration.md](docs/configuration.md) — the values surface and why it is shaped this way
- [docs/api.md](docs/api.md) — the generated kind, group and served version
- [docs/examples.md](docs/examples.md) — the examples and what they demonstrate
- [docs/release.md](docs/release.md) — how to release, and the tag rule
- [docs/log.md](docs/log.md) — what changed and why, with measurements

## Develop & release

`lint.yaml` must pass on a commit before `release-oci.yaml` will publish it — the release
refuses a commit no lint run ever succeeded on. Then tag **`0.30.1`**: the tag is the published chart version, stamped into
`Chart.yaml`'s `CHART_VERSION` placeholder, and it has the major and minor version
of the wrapped upstream chart, with the same or a higher patch version (the release refuses any other tag). See [docs/release.md](docs/release.md).
