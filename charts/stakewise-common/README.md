# stakewise-common

![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-informational?style=flat-square) ![Type: library](https://img.shields.io/badge/Type-library-informational?style=flat-square) ![AppVersion: 1.0.0](https://img.shields.io/badge/AppVersion-1.0.0-informational?style=flat-square)

A Library Helm Chart for grouping common logic between stakewise charts. This chart is not deployable by itself.

## Origin

Imported from [StakeWise common 1.0.0](https://github.com/stakewise/helm-charts/tree/887077d2c760e7469e1f9088d77c3a6eb5a6992c/charts/common).
Copyright (C) 2021 StakeWise Labs. Licensed under [AGPL-3.0](LICENSE).

Modified by cLabs on 2026-12-21: renamed the chart to avoid colliding with cLabs' existing `common` chart and added cLabs maintainer metadata and upstream provenance. Helper templates and default values are preserved.

The lighthouse, reth and geth charts bundle this library through a local `file://../stakewise-common` dependency, aliased as `common`. The upstream `common.*` helper names are preserved for compatibility. No request to `charts.stakewise.io` is needed to build or install these charts.

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| cLabs | <devops@clabs.co> | <https://clabs.co> |
## Source Code

* <https://github.com/stakewise/helm-charts/tree/887077d2c760e7469e1f9088d77c3a6eb5a6992c/charts/common>
## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| exampleValue | string | `"common-chart"` |  |
