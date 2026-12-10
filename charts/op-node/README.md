# op-node

![Version: 0.5.0](https://img.shields.io/badge/Version-0.5.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v1.0.0](https://img.shields.io/badge/AppVersion-v1.0.0-informational?style=flat-square)

Celo implementation for op-node consensus engine (Optimism Rollup)
Initially based on [dysnix/charts/op-node](https://github.com/dysnix/charts/tree/main/dysnix/op-node).

**Homepage:** <https://clabs.co>

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| cLabs | <devops@clabs.co> | <https://clabs.co> |

## Source Code

* <https://celo.org>
* <https://docs.celo.org>
* <https://clabs.co>
* <https://github.com/celo-org>
* <https://github.com/celo-org/optimism/>

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| affinity | object | `{}` |  |
| command | list | `[]` |  |
| config.altda.daServer | string | `""` |  |
| config.altda.daService | bool | `true` |  |
| config.altda.enabled | bool | `false` |  |
| config.altda.verifyOnRead | bool | `false` |  |
| config.conductor.enabled | bool | `false` |  |
| config.conductor.rpc.namePattern | string | `""` |  |
| config.conductor.rpc.port | string | `""` |  |
| config.conductor.rpc.protocol | string | `""` |  |
| config.conductor.rpc.url | string | `"http://127.0.0.1:8547"` |  |
| config.conductor.rpcTimeout | string | `"1s"` |  |
| config.enableAdmin | bool | `false` |  |
| config.jwt | string | `""` |  |
| config.l1.rpckind | string | `"any"` |  |
| config.l1.runtimeConfigReloadInterval | string | `"10m0s"` |  |
| config.l1.trustrpc | bool | `false` |  |
| config.l2.engineKind | string | `""` |  |
| config.l2.engineRPCTimeout | string | `""` |  |
| config.l2.namePattern | string | `""` |  |
| config.l2.port | string | `""` |  |
| config.l2.protocol | string | `""` |  |
| config.l2.url | string | `"http://op-geth-authrpc:8551"` |  |
| config.log.color | bool | `false` |  |
| config.log.format | string | `"json"` |  |
| config.log.level | string | `"info"` |  |
| config.metrics.enabled | bool | `false` |  |
| config.metrics.port | int | `7300` |  |
| config.network | string | `"op-mainnet"` |  |
| config.p2p.bootnodes | list | `[]` |  |
| config.p2p.discoveryPath | string | `""` |  |
| config.p2p.keys | string | `""` |  |
| config.p2p.nat | bool | `false` |  |
| config.p2p.netrestrict | list | `[]` |  |
| config.p2p.noDiscovery | bool | `false` |  |
| config.p2p.peerStorePath | string | `""` |  |
| config.p2p.peers | object | `{}` |  |
| config.p2p.port | int | `9222` |  |
| config.p2p.sequencer.key | string | `""` |  |
| config.p2p.static | list | `[]` |  |
| config.p2p.useHostPort | bool | `false` |  |
| config.port | int | `9545` |  |
| config.rollup.config | string | `"/celo"` |  |
| config.safedbPath | string | `""` |  |
| config.sequencer.enabled | bool | `false` |  |
| config.sequencer.l1Confs | int | `5` |  |
| config.sequencer.stopped | bool | `false` |  |
| config.sequencer.useFinalized | bool | `false` |  |
| config.syncmode | string | `""` |  |
| config.verifier.l1Confs | int | `0` |  |
| extraArgs | list | `[]` |  |
| fullnameOverride | string | `""` |  |
| gcsConfig.image.pullPolicy | string | `"IfNotPresent"` |  |
| gcsConfig.image.repository | string | `"gcr.io/google.com/cloudsdktool/google-cloud-cli"` |  |
| gcsConfig.image.tag | string | `"latest"` |  |
| gcsConfig.local.datadir | string | `"{{ .Values.config.datadir }}"` |  |
| gcsConfig.local.initializedFile | string | `"{{ .Values.config.datadir }}/.initialized"` |  |
| gcsConfig.remote.baseUrl | string | `"my-snapshot-bucket/{{ .Release.Name }}"` |  |
| gcsConfig.remote.endpointUrl | string | `""` |  |
| image.pullPolicy | string | `"Always"` |  |
| image.repository | string | `"us-west1-docker.pkg.dev/devopsre/celo-blockchain-public/op-node"` | Set repository and tag together in a values file: setting only one combines it with the other's default. |
| image.tag | string | `"celo-v2.2.4@sha256:31d07df62171219106ceed6a2268b32d055d6507a864f999089de20bb73e3b5f"` | A Celo op-node release, pinned by digest. |
| imagePullSecrets | list | `[]` |  |
| ingress.annotations | object | `{}` |  |
| ingress.className | string | `""` |  |
| ingress.enabled | bool | `false` |  |
| ingress.hosts | list | `[]` |  |
| ingress.tls | list | `[]` |  |
| init.image.pullPolicy | string | `"IfNotPresent"` |  |
| init.image.repository | string | `"alpine"` |  |
| init.image.tag | float | `3.19` |  |
| init.rollup.enabled | bool | `false` |  |
| init.rollup.url | string | `""` |  |
| initContainers | list | `[]` |  |
| initFromGCS.enabled | bool | `false` |  |
| initFromGCS.force | bool | `false` |  |
| livenessProbe.enabled | bool | `true` |  |
| livenessProbe.exec | string | `nil` |  |
| livenessProbe.failureThreshold | int | `3` |  |
| livenessProbe.httpGet.path | string | `"/healthz"` |  |
| livenessProbe.httpGet.port | string | `"rpc"` |  |
| livenessProbe.initialDelaySeconds | int | `60` |  |
| livenessProbe.periodSeconds | int | `30` |  |
| livenessProbe.successThreshold | int | `1` |  |
| livenessProbe.timeoutSeconds | int | `5` |  |
| nameOverride | string | `""` |  |
| nodeSelector | object | `{}` |  |
| persistence.mountPath | string | `""` |  |
| persistence.pvc.accessMode | string | `"ReadWriteOnce"` |  |
| persistence.pvc.annotations | string | `nil` |  |
| persistence.pvc.size | string | `"1Gi"` |  |
| persistence.pvc.storageClass | string | `""` |  |
| persistence.type | string | `"pvc"` |  |
| podDisruptionBudget.enabled | bool | `false` |  |
| podDisruptionBudget.maxUnavailable | string | `""` |  |
| podDisruptionBudget.minAvailable | string | `""` |  |
| podSecurityContext | object | `{}` |  |
| priorityClassName | string | `""` |  |
| readinessProbe.enabled | bool | `false` |  |
| replicaCount | int | `1` |  |
| resources | object | `{}` |  |
| secrets.jwt.secretKey | string | `""` |  |
| secrets.jwt.secretName | string | `""` |  |
| secrets.jwt.value | string | `""` |  |
| secrets.l1BeaconUrl.secretKey | string | `""` |  |
| secrets.l1BeaconUrl.secretName | string | `""` |  |
| secrets.l1BeaconUrl.value | string | `""` |  |
| secrets.l1Url.secretKey | string | `""` |  |
| secrets.l1Url.secretName | string | `""` |  |
| secrets.l1Url.value | string | `""` |  |
| secrets.p2pKeys.secretKey | string | `""` |  |
| secrets.p2pKeys.secretName | string | `""` |  |
| secrets.p2pKeys.value | string | `""` |  |
| secrets.sequencerSigningKey.secretKey | string | `""` |  |
| secrets.sequencerSigningKey.secretName | string | `""` |  |
| secrets.sequencerSigningKey.value | string | `""` |  |
| securityContext.allowPrivilegeEscalation | bool | `false` |  |
| securityContext.capabilities.drop[0] | string | `"ALL"` |  |
| securityContext.privileged | bool | `false` |  |
| serviceAccount.annotations | object | `{}` |  |
| serviceAccount.create | bool | `true` |  |
| serviceAccount.name | string | `""` |  |
| serviceMonitor.enabled | bool | `false` |  |
| services.metrics.annotations | object | `{}` |  |
| services.metrics.enabled | bool | `true` |  |
| services.metrics.port | int | `7300` |  |
| services.metrics.publishNotReadyAddresses | bool | `true` |  |
| services.metrics.type | string | `"ClusterIP"` |  |
| services.p2p.annotations | object | `{}` |  |
| services.p2p.clusterIPs | list | `[]` |  |
| services.p2p.enabled | bool | `true` |  |
| services.p2p.loadBalancerClass | string | `""` | loadBalancerClass for the mixedProtocol LoadBalancer Service, e.g. networking.gke.io/l4-regional-external |
| services.p2p.loadBalancerIPs | list | `[]` |  |
| services.p2p.mixedProtocol | bool | `false` | LoadBalancer only: one Service per replica (`-p2p-N`) carrying both the TCP and the UDP port, instead of a `-p2p-N-tcp`/`-p2p-N-udp` pair, so each replica uses one IP and one forwarding rule. Needs a cloud provider with mixed-protocol LoadBalancer support (on GKE, set loadBalancerClass). Turning it on for an existing release replaces the Services; delete the old pair first to free a static IP. |
| services.p2p.nodePorts | list | `[]` |  |
| services.p2p.port | int | `9222` |  |
| services.p2p.publishNotReadyAddresses | bool | `true` |  |
| services.p2p.skipUDPService | bool | `false` |  |
| services.p2p.type | string | `"NodePort"` |  |
| services.rpc.annotations | object | `{}` |  |
| services.rpc.individualServiceEnabled | bool | `true` |  |
| services.rpc.port | int | `9545` |  |
| services.rpc.publishNotReadyAddresses | bool | `false` |  |
| services.rpc.sharedServiceEnabled | bool | `true` |  |
| services.rpc.type | string | `"ClusterIP"` |  |
| sidecarContainers | list | `[]` |  |
| statefulset.annotations | object | `{}` |  |
| statefulset.labels | object | `{}` |  |
| statefulset.podAnnotations | object | `{}` |  |
| terminationGracePeriodSeconds | int | `300` |  |
| tolerations | list | `[]` |  |
| topologySpreadConstraints | list | `[]` |  |
| updateStrategy.type | string | `"RollingUpdate"` |  |

----------------------------------------------
Autogenerated from chart metadata using [helm-docs](https://github.com/norwoodj/helm-docs). To regenerate run `helm-docs` command at this folder.
