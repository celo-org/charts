# geth

![Version: 2.5.8](https://img.shields.io/badge/Version-2.5.8-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v1.15.10](https://img.shields.io/badge/AppVersion-v1.15.10-informational?style=flat-square)
Official Golang implementation of the Ethereum v1 protocol.

## Preserved upstream release

Frozen [StakeWise geth 2.5.8](https://github.com/stakewise/helm-charts/tree/887077d2c760e7469e1f9088d77c3a6eb5a6992c/charts/geth), published as `oci://us-west1-docker.pkg.dev/devopsre/clabs-public-oci/geth` with version `2.5.8`.

The Helm chart name/version, application version, templates and default values are preserved exactly. This snapshot intentionally does not include the UDP NodePort change in the newer cLabs chart. On 2026-12-21 cLabs changed maintainer metadata and bundled the original helper templates through a local dependency to replace the unavailable upstream registry. Copyright (C) 2021 StakeWise Labs; AGPL-3.0, with the full license included in the bundled helper library.

The version suffix is only a source-directory name, not part of the chart name. Do not update this snapshot's templates, defaults or versions. Run `python3 scripts/verify-stakewise-snapshots.py` to verify the pinned upstream content. Build with `helm dependency update charts/geth-2.5.8` before packaging.

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| cLabs | <devops@clabs.co> | <https://clabs.co> |
## Source Code

* <https://github.com/ethereum/go-ethereum/>
## Requirements

Kubernetes: `^1.20.0-0`

| Repository | Name | Version |
|------------|------|---------|
| file://../stakewise-common | common(stakewise-common) | 1.0.0 |
## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| additionalLabels.client-type | string | `"execution"` |  |
| affinity | object | `{}` |  |
| authRpc.addr | string | `"0.0.0.0"` |  |
| authRpc.port | string | `"8551"` |  |
| authRpc.vhosts | string | `"*"` |  |
| extraFlags[0] | string | `"--syncmode=snap"` |  |
| fullnameOverride | string | `""` |  |
| global.JWTSecret | string | `""` |  |
| global.imagePullSecrets | list | `[]` |  |
| global.livenessProbe.enabled | bool | `true` |  |
| global.metrics.enabled | bool | `true` |  |
| global.metrics.prometheusRule.enabled | bool | `false` |  |
| global.metrics.serviceMonitor.enabled | bool | `false` |  |
| global.network | string | `"mainnet"` |  |
| global.rbac.create | bool | `true` |  |
| global.readinessProbe.enabled | bool | `true` |  |
| global.replicaCount | int | `1` |  |
| global.secretNameOverride | string | `""` |  |
| global.serviceAccount.create | bool | `true` |  |
| http.api | string | `"web3,eth,net,engine"` |  |
| http.corsDomain | string | `""` |  |
| http.enabled | bool | `true` |  |
| http.port | string | `"8545"` |  |
| http.vhosts | string | `"*"` |  |
| image.pullPolicy | string | `"IfNotPresent"` |  |
| image.registry | string | `"docker.io"` |  |
| image.repository | string | `"ethereum/client-go"` |  |
| image.tag | string | `"v1.15.10"` |  |
| imagePullSecrets | list | `[]` |  |
| initChownData | bool | `true` |  |
| initImage.pullPolicy | string | `"IfNotPresent"` |  |
| initImage.registry | string | `"docker.io"` |  |
| initImage.repository | string | `"bitnami/kubectl"` |  |
| initImage.tag | string | `"1.24"` |  |
| livenessProbe.failureThreshold | int | `3` |  |
| livenessProbe.httpGet.path | string | `"/eth1/liveness"` |  |
| livenessProbe.httpGet.port | string | `"sidecar"` |  |
| livenessProbe.httpGet.scheme | string | `"HTTP"` |  |
| livenessProbe.initialDelaySeconds | int | `900` |  |
| livenessProbe.periodSeconds | int | `30` |  |
| livenessProbe.successThreshold | int | `1` |  |
| livenessProbe.timeoutSeconds | int | `3` |  |
| metrics.flags[0] | string | `"--metrics"` |  |
| metrics.flags[1] | string | `"--pprof"` |  |
| metrics.flags[2] | string | `"--pprof.addr=0.0.0.0"` |  |
| metrics.flags[3] | string | `"--pprof.port=6060"` |  |
| metrics.port | int | `6060` |  |
| metrics.prometheusRule.additionalLabels | object | `{}` |  |
| metrics.prometheusRule.default | bool | `true` |  |
| metrics.prometheusRule.namespace | string | `""` |  |
| metrics.prometheusRule.rules | list | `[]` |  |
| metrics.serviceMonitor.additionalLabels | object | `{}` |  |
| metrics.serviceMonitor.honorLabels | bool | `false` |  |
| metrics.serviceMonitor.interval | string | `"30s"` |  |
| metrics.serviceMonitor.metricRelabelings | list | `[]` |  |
| metrics.serviceMonitor.namespace | string | `""` |  |
| metrics.serviceMonitor.relabellings | list | `[]` |  |
| metrics.serviceMonitor.scrapeTimeout | string | `""` |  |
| nameOverride | string | `""` |  |
| nodeSelector | object | `{}` |  |
| p2pNodePort.annotations | object | `{}` |  |
| p2pNodePort.enabled | bool | `false` |  |
| p2pNodePort.replicaToNodePort | object | `{}` |  |
| p2pNodePort.startAt | int | `31100` |  |
| p2pNodePort.type | string | `"NodePort"` |  |
| persistence.accessModes[0] | string | `"ReadWriteOnce"` |  |
| persistence.annotations | object | `{}` |  |
| persistence.enabled | bool | `true` |  |
| persistence.size | string | `"900Gi"` |  |
| persistence.storageClassName | string | `""` |  |
| podAnnotations | object | `{}` |  |
| podDisruptionBudget.enabled | bool | `true` |  |
| podDisruptionBudget.maxUnavailable | int | `1` |  |
| priorityClassName | string | `""` |  |
| rbac.clusterRules[0].apiGroups[0] | string | `""` |  |
| rbac.clusterRules[0].resources[0] | string | `"nodes"` |  |
| rbac.clusterRules[0].verbs[0] | string | `"get"` |  |
| rbac.clusterRules[0].verbs[1] | string | `"list"` |  |
| rbac.clusterRules[0].verbs[2] | string | `"watch"` |  |
| rbac.name | string | `""` |  |
| rbac.rules[0].apiGroups[0] | string | `""` |  |
| rbac.rules[0].resources[0] | string | `"services"` |  |
| rbac.rules[0].verbs[0] | string | `"get"` |  |
| rbac.rules[0].verbs[1] | string | `"list"` |  |
| rbac.rules[0].verbs[2] | string | `"watch"` |  |
| readinessProbe.failureThreshold | int | `30` |  |
| readinessProbe.httpGet.path | string | `"/eth1/readiness"` |  |
| readinessProbe.httpGet.port | string | `"sidecar"` |  |
| readinessProbe.httpGet.scheme | string | `"HTTP"` |  |
| readinessProbe.initialDelaySeconds | int | `30` |  |
| readinessProbe.periodSeconds | int | `30` |  |
| readinessProbe.successThreshold | int | `1` |  |
| readinessProbe.timeoutSeconds | int | `3` |  |
| resources | object | `{}` |  |
| securityContext.fsGroup | int | `1001` |  |
| securityContext.runAsUser | int | `1001` |  |
| serviceAccount.annotations | object | `{}` |  |
| serviceAccount.name | string | `""` |  |
| sessionAffinity.enabled | bool | `false` |  |
| sessionAffinity.timeoutSeconds | int | `86400` |  |
| sidecar.bindAddr | string | `"0.0.0.0"` |  |
| sidecar.bindPort | int | `3000` |  |
| sidecar.pullPolicy | string | `"IfNotPresent"` |  |
| sidecar.registry | string | `"europe-west4-docker.pkg.dev"` |  |
| sidecar.repository | string | `"stakewiselabs/public/ethnode-sidecar"` |  |
| sidecar.tag | string | `"v1.0.6"` |  |
| svcHeadless | bool | `true` |  |
| terminalTotalDifficulty | string | `""` |  |
| terminationGracePeriodSeconds | int | `300` |  |
| tolerations | object | `{}` |  |
| ws.api | string | `"web3,eth,net,engine"` |  |
| ws.enabled | bool | `true` |  |
| ws.origins | string | `"*"` |  |
| ws.port | string | `"8546"` |  |
