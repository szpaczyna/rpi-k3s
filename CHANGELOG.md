# Changelog
## [1.3.0](https://github.com/szpaczyna/rpi-k3s/compare/v1.2.0...v1.3.0) (2026-12-31)


### Features

* **pihole-exporter:** add Grafana dashboard ([#523](https://github.com/szpaczyna/rpi-k3s/issues/523)) ([3044f05](https://github.com/szpaczyna/rpi-k3s/commit/3044f05582fa670eb2629e202989bdd7617232dc))
* **pihole-exporter:** add Pi-hole v6 exporter chart ([#522](https://github.com/szpaczyna/rpi-k3s/issues/522)) ([0f980b5](https://github.com/szpaczyna/rpi-k3s/commit/0f980b5513f3f1a1d8f7c2f41135a47fb7a9ace4))
* **pihole-exporter:** switch to the Go exporter image v0.1.0 ([#529](https://github.com/szpaczyna/rpi-k3s/issues/529)) ([50d970b](https://github.com/szpaczyna/rpi-k3s/commit/50d970ba1beb5013f5df8fad4b4a52627d8cdc38))


### Bug Fixes

* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.24.0 [minor] ([#526](https://github.com/szpaczyna/rpi-k3s/issues/526)) ([bcec5e9](https://github.com/szpaczyna/rpi-k3s/commit/bcec5e987abdbba3c1fcaf0a4c9e436bbcba4813))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.13.6 [patch] ([#513](https://github.com/szpaczyna/rpi-k3s/issues/513)) ([60884ff](https://github.com/szpaczyna/rpi-k3s/commit/60884ff29bc5558b469d64f9a57df73abffe8b0e))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.14.2 [minor] ([#518](https://github.com/szpaczyna/rpi-k3s/issues/518)) ([a20a62c](https://github.com/szpaczyna/rpi-k3s/commit/a20a62cf4b3363d062541aa76bda98670975c724))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.15.1 [minor] ([#528](https://github.com/szpaczyna/rpi-k3s/issues/528)) ([d438d98](https://github.com/szpaczyna/rpi-k3s/commit/d438d983436a520641c247e83ebe3bb78d0bf448))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.15.2 [patch] ([#530](https://github.com/szpaczyna/rpi-k3s/issues/530)) ([3b6deac](https://github.com/szpaczyna/rpi-k3s/commit/3b6deac2969c82b04f54601a1cc1c4197c41b57a))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.16.1 [minor] ([#532](https://github.com/szpaczyna/rpi-k3s/issues/532)) ([b808cf9](https://github.com/szpaczyna/rpi-k3s/commit/b808cf95377a19ae618bff5521fb1f85767aa619))
* **deps:** update gitea/gitea docker tag to v29 [major] ([#527](https://github.com/szpaczyna/rpi-k3s/issues/527)) ([0877ad9](https://github.com/szpaczyna/rpi-k3s/commit/0877ad99a489232a1a043a99c528ee25ac6d983b))
* **deps:** update helm release grafana to v15.7.0 [minor] ([#515](https://github.com/szpaczyna/rpi-k3s/issues/515)) ([c4cabea](https://github.com/szpaczyna/rpi-k3s/commit/c4cabea19ea8699e547d4d084ff6c5026903b982))
* **deps:** update helm release grafana to v15.7.1 [patch] ([#524](https://github.com/szpaczyna/rpi-k3s/issues/524)) ([a4c21bb](https://github.com/szpaczyna/rpi-k3s/commit/a4c21bb5e7f89e541d9c3c5c3b442bd0a54b9ca1))
* **deps:** update helm release grafana to v15.9.0 [minor] ([#533](https://github.com/szpaczyna/rpi-k3s/issues/533)) ([e73fa3e](https://github.com/szpaczyna/rpi-k3s/commit/e73fa3ef96ebfed2ea58bf25f59afe7b7cf1c0f5))
* **deps:** update helm release loki to v7.8.0 [minor] ([#516](https://github.com/szpaczyna/rpi-k3s/issues/516)) ([01b01ad](https://github.com/szpaczyna/rpi-k3s/commit/01b01adb6bbeb76970e44535f9773dd32434ad72))
* **deps:** update helm release prometheus to v31.3.3 [patch] ([#520](https://github.com/szpaczyna/rpi-k3s/issues/520)) ([e531d01](https://github.com/szpaczyna/rpi-k3s/commit/e531d01f973cf77c8bf64b997bc09fc9af77e8f7))
* **deps:** update helm release prometheus to v31.3.4 [patch] ([#525](https://github.com/szpaczyna/rpi-k3s/issues/525)) ([c46bd87](https://github.com/szpaczyna/rpi-k3s/commit/c46bd87f4f8125d20254a618449ebbfb57b36f94))
* **deps:** update helm release traefik to v43.4.0 [minor] ([#519](https://github.com/szpaczyna/rpi-k3s/issues/519)) ([42dc1ff](https://github.com/szpaczyna/rpi-k3s/commit/42dc1ff40b4de20a3b1b011e314b9405c2a383b6))
* **deps:** update lscr.io/linuxserver/radarr docker tag to v7.1.2 [minor] ([#517](https://github.com/szpaczyna/rpi-k3s/issues/517)) ([4a5bf9a](https://github.com/szpaczyna/rpi-k3s/commit/4a5bf9a2b066a8d67ea6c0e2eec1f7f7c42db02f))
* **deps:** update szpaczyn/transmission-exporter docker tag to v1.0.5 ([#512](https://github.com/szpaczyna/rpi-k3s/issues/512)) ([a598eba](https://github.com/szpaczyna/rpi-k3s/commit/a598eba24028f02ae8513fe6c64b87ff940fe37e))
* **deps:** update szpaczyn/transmission-exporter docker tag to v1.0.6 [patch] ([#531](https://github.com/szpaczyna/rpi-k3s/issues/531)) ([d5b74c6](https://github.com/szpaczyna/rpi-k3s/commit/d5b74c63a527b8f33a8e07aafae50e2d82643112))
* **deps:** update szpaczyn/whoops docker tag to v1.5.3 [patch] ([#521](https://github.com/szpaczyna/rpi-k3s/issues/521)) ([735073d](https://github.com/szpaczyna/rpi-k3s/commit/735073dd598f7f1a76cc04b6be601afafcc0133e))


### Miscellaneous

* **deps:** updated curl to 8.24.0 ([7ac8f38](https://github.com/szpaczyna/rpi-k3s/commit/7ac8f380f5cd8ba7304f0d401cc0b4b61979900f))

## [1.2.0](https://github.com/szpaczyna/rpi-k3s/compare/v1.1.1...v1.2.0) (2026-12-23)


### Features

* **sshd:** disable forwarding, allow only root, accept FIDO2 keys ([#502](https://github.com/szpaczyna/rpi-k3s/issues/502)) ([2ea3cd6](https://github.com/szpaczyna/rpi-k3s/commit/2ea3cd6f93476ddf2ec2b5921b28ec8f1ca8a5d2))
* **sshd:** pin key exchange, cipher and host key algorithms ([#501](https://github.com/szpaczyna/rpi-k3s/issues/501)) ([517beaa](https://github.com/szpaczyna/rpi-k3s/commit/517beaac1fc675c4e34cc2657de4fe414c41fe44))
* **sshd:** sign host keys with an SSH host CA ([#503](https://github.com/szpaczyna/rpi-k3s/issues/503)) ([86cbf84](https://github.com/szpaczyna/rpi-k3s/commit/86cbf84ff83a57f1a8efe597e80acd03e0e8cf0c))


### Bug Fixes

* **booklore:** move back to the Temurin base image ([#491](https://github.com/szpaczyna/rpi-k3s/issues/491)) ([94c4924](https://github.com/szpaczyna/rpi-k3s/commit/94c4924a21e5f85b5fdf8bebf2d469cc8b2b1592))
* **deps:** update ghcr.io/gethomepage/homepage docker tag to v2.11.0 [minor] ([#508](https://github.com/szpaczyna/rpi-k3s/issues/508)) ([10fe06a](https://github.com/szpaczyna/rpi-k3s/commit/10fe06ae178c0048a1ade485d917bb04a6c7511e))
* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.23.0 [minor] ([#504](https://github.com/szpaczyna/rpi-k3s/issues/504)) ([e6120b2](https://github.com/szpaczyna/rpi-k3s/commit/e6120b2d0f4f33de22b84b7e32933156390b2b90))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v5.13.5 [minor] ([#509](https://github.com/szpaczyna/rpi-k3s/issues/509)) ([18d3aa6](https://github.com/szpaczyna/rpi-k3s/commit/18d3aa697da869e2cb24ddedb7f556685ecd3b11))
* **deps:** update grafana/grafana docker tag to v13.4.1 [patch] ([#506](https://github.com/szpaczyna/rpi-k3s/issues/506)) ([e210db6](https://github.com/szpaczyna/rpi-k3s/commit/e210db6c286fb8cc4ce03d218dfc66ed39abacbd))
* **deps:** update helm release cert-manager to v1.22.0 [minor] ([#511](https://github.com/szpaczyna/rpi-k3s/issues/511)) ([f11dbd7](https://github.com/szpaczyna/rpi-k3s/commit/f11dbd766552ff2dc2ee3fd60d22e1b25c6ed2d2))
* **deps:** update helm release grafana to v15.5.1 [patch] ([#505](https://github.com/szpaczyna/rpi-k3s/issues/505)) ([69c7966](https://github.com/szpaczyna/rpi-k3s/commit/69c79663602b426909ff3658afbe748f8b7192b3))
* **deps:** update helm release grafana to v15.5.3 [patch] ([#507](https://github.com/szpaczyna/rpi-k3s/issues/507)) ([c4ef527](https://github.com/szpaczyna/rpi-k3s/commit/c4ef5277f799f20b8224911322996098777fcc7f))
* **deps:** update lscr.io/linuxserver/prowlarr docker tag to v3.2.1 [minor] ([#510](https://github.com/szpaczyna/rpi-k3s/issues/510)) ([6081ef1](https://github.com/szpaczyna/rpi-k3s/commit/6081ef1a3323980e141e0b0d7f43bcb030a4ae23))
* **deps:** update szpaczyn/speedtest-exporter docker tag to v2.2.4 [patch] ([#493](https://github.com/szpaczyna/rpi-k3s/issues/493)) ([382daaa](https://github.com/szpaczyna/rpi-k3s/commit/382daaa21f672821eb178b16239ab2e13823bcbb))
* **deps:** update szpaczyn/speedtest-exporter docker tag to v2.2.5 ([522a67c](https://github.com/szpaczyna/rpi-k3s/commit/522a67c04d4227bd4276633d4134f996679699cd))
* **deps:** update szpaczyn/transmission-exporter docker tag to v1.0.4 [patch] ([#498](https://github.com/szpaczyna/rpi-k3s/issues/498)) ([6d2800a](https://github.com/szpaczyna/rpi-k3s/commit/6d2800ac5127693b588a1656dde67f9475810431))
* **deps:** update szpaczyn/whoops docker tag to v1.5.1 [patch] ([#499](https://github.com/szpaczyna/rpi-k3s/issues/499)) ([93da03d](https://github.com/szpaczyna/rpi-k3s/commit/93da03df1093bd60722304ff4202a9c6f3c6b07b))
* **deps:** update szpaczyn/whoops docker tag to v1.5.2 ([c477a71](https://github.com/szpaczyna/rpi-k3s/commit/c477a716c698b1a4981fad65a4fa4e68e942284b))
* **deps:** update vaultwarden/server docker tag to v1.38.0 [minor] ([#500](https://github.com/szpaczyna/rpi-k3s/issues/500)) ([4c1f4e1](https://github.com/szpaczyna/rpi-k3s/commit/4c1f4e15d94fd99e733064f32d366d86e1529c0c))


### Miscellaneous

* add Buy Me a Coffee funding link and badge ([#497](https://github.com/szpaczyna/rpi-k3s/issues/497)) ([25665c4](https://github.com/szpaczyna/rpi-k3s/commit/25665c4687943bf94933b20c79871dfa7ea0ab81))
* remove unused .versionrc.json ([#496](https://github.com/szpaczyna/rpi-k3s/issues/496)) ([12c2235](https://github.com/szpaczyna/rpi-k3s/commit/12c2235cc89a2a682c8e084b7a0a9f552bfb794a))


### CI/CD

* capture v-prefixed cert-manager chart version in renovate regex ([98731cc](https://github.com/szpaczyna/rpi-k3s/commit/98731cc221d144a5a316d50aa712c6c2ce7246ea))
* unify release-please, tests, and Renovate patch labels ([#494](https://github.com/szpaczyna/rpi-k3s/issues/494)) ([96fd8a5](https://github.com/szpaczyna/rpi-k3s/commit/96fd8a5c1e10c1d14f86c9bb054f315ee0334c2f))


### Documentation

* update AGENTS.md for all coding agents ([#495](https://github.com/szpaczyna/rpi-k3s/issues/495)) ([b4f7686](https://github.com/szpaczyna/rpi-k3s/commit/b4f768698dd8bee62e69776222f747a55046e52d))

## [1.1.1](https://github.com/szpaczyna/rpi-k3s/compare/v1.1.0...v1.1.1) (2026-12-19)


### Bug Fixes

* **traefik:** let the image follow the chart appVersion ([#476](https://github.com/szpaczyna/rpi-k3s/issues/476)) ([390cb1f](https://github.com/szpaczyna/rpi-k3s/commit/390cb1f26f33d6d224fc25566087278087692e92))
* **traefik:** select the GatewayClass by name instead of label ([#477](https://github.com/szpaczyna/rpi-k3s/issues/477)) ([9f6aec2](https://github.com/szpaczyna/rpi-k3s/commit/9f6aec2b2ce7d4261ff568970ac44001ac68844c))


### Miscellaneous

* **deps:** update alpine/kubectl docker tag to v1.37.4 [patch] ([#462](https://github.com/szpaczyna/rpi-k3s/issues/462)) ([034b5eb](https://github.com/szpaczyna/rpi-k3s/commit/034b5ebd6fbc09e46967422b62de82c6ca8186ac))
* **deps:** update alpine/kubectl docker tag to v1.38.0 [minor] ([#486](https://github.com/szpaczyna/rpi-k3s/issues/486)) ([0c61a52](https://github.com/szpaczyna/rpi-k3s/commit/0c61a523926d67693ce5ecad826a58c97b247160))
* **deps:** update dependency community.sops to v2.5.2 [patch] ([#458](https://github.com/szpaczyna/rpi-k3s/issues/458)) ([db157c5](https://github.com/szpaczyna/rpi-k3s/commit/db157c5e1f69d0a72b930b2abea047a268f8d12f))
* **deps:** update dependency pyyaml to v6.0.5 [patch] ([#470](https://github.com/szpaczyna/rpi-k3s/issues/470)) ([bdf769c](https://github.com/szpaczyna/rpi-k3s/commit/bdf769c372b4f88c045c94d5d88e1ff5566eaac9))
* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.22.0 [minor] ([#473](https://github.com/szpaczyna/rpi-k3s/issues/473)) ([3ed09b0](https://github.com/szpaczyna/rpi-k3s/commit/3ed09b0d7610f3084c3f0e997baeac7f272be88c))
* **deps:** update gitea/gitea docker tag to v28.5.0 [minor] ([#484](https://github.com/szpaczyna/rpi-k3s/issues/484)) ([c7714bd](https://github.com/szpaczyna/rpi-k3s/commit/c7714bd60d1fa0a3ef5fea908d4aff5c77131a6e))
* **deps:** update goacme/lego docker tag to v5.10.2 [patch] ([#461](https://github.com/szpaczyna/rpi-k3s/issues/461)) ([fab5361](https://github.com/szpaczyna/rpi-k3s/commit/fab536116968da9947e694adf20824a6c349976b))
* **deps:** update goacme/lego docker tag to v5.10.3 [patch] ([#466](https://github.com/szpaczyna/rpi-k3s/issues/466)) ([f947162](https://github.com/szpaczyna/rpi-k3s/commit/f9471624ebee18a1ef4a7450fef2fdb66953ec97))
* **deps:** update googleapis/release-please-action action to v5.0.3 [patch] ([#471](https://github.com/szpaczyna/rpi-k3s/issues/471)) ([51a17e1](https://github.com/szpaczyna/rpi-k3s/commit/51a17e12e7f628e782085200b01146b83f5f46fb))
* **deps:** update googleapis/release-please-action action to v5.0.4 [patch] ([#488](https://github.com/szpaczyna/rpi-k3s/issues/488)) ([e1d9918](https://github.com/szpaczyna/rpi-k3s/commit/e1d991851ed8d47bad6b824fbb9af25631788711))
* **deps:** update helm release fluent-bit to v0.59.1 [patch] ([#489](https://github.com/szpaczyna/rpi-k3s/issues/489)) ([8622e66](https://github.com/szpaczyna/rpi-k3s/commit/8622e66db532b35028d06a3c4debc22c1076dcdd))
* **deps:** update helm release grafana to v15.2.0 [minor] ([#480](https://github.com/szpaczyna/rpi-k3s/issues/480)) ([11fae5a](https://github.com/szpaczyna/rpi-k3s/commit/11fae5a97f2775fc4c89bbb306fc146ce37b4366))
* **deps:** update helm release grafana to v15.4.0 [minor] ([#483](https://github.com/szpaczyna/rpi-k3s/issues/483)) ([c4b66d8](https://github.com/szpaczyna/rpi-k3s/commit/c4b66d8d25cd2f79c5e85f0ad7fb740025a2eb0e))
* **deps:** update helm release grafana to v15.4.1 [patch] ([#485](https://github.com/szpaczyna/rpi-k3s/issues/485)) ([17600c1](https://github.com/szpaczyna/rpi-k3s/commit/17600c1568c8b2274ef24cc0fd2a52d651c13370))
* **deps:** update helm release grafana to v15.5.0 [minor] ([#487](https://github.com/szpaczyna/rpi-k3s/issues/487)) ([bbd43f1](https://github.com/szpaczyna/rpi-k3s/commit/bbd43f146841e65ecb7d812ba1f9d90bab1cd306))
* **deps:** update helm release prometheus to v31.3.1 [minor] ([#481](https://github.com/szpaczyna/rpi-k3s/issues/481)) ([e62dcfa](https://github.com/szpaczyna/rpi-k3s/commit/e62dcfada230eb68d007aa1ddc8dbba752f1c044))
* **deps:** update helm release traefik to v43.3.0 [minor] ([#467](https://github.com/szpaczyna/rpi-k3s/issues/467)) ([6ea374f](https://github.com/szpaczyna/rpi-k3s/commit/6ea374f4b0b80406daf8a41613a517282d884ff7))
* **deps:** update helm release traefik to v43.3.1 [patch] ([#482](https://github.com/szpaczyna/rpi-k3s/issues/482)) ([d9a2b2f](https://github.com/szpaczyna/rpi-k3s/commit/d9a2b2f40e214b79de9d044429d954dcb47e43de))
* **deps:** update helm release x509-certificate-exporter to v4.2.7 [patch] ([#490](https://github.com/szpaczyna/rpi-k3s/issues/490)) ([7b62167](https://github.com/szpaczyna/rpi-k3s/commit/7b62167226d72b428280aef90b331de2ba7a9d29))
* **deps:** update lscr.io/linuxserver/bazarr docker tag to v1.6.3 [patch] ([#464](https://github.com/szpaczyna/rpi-k3s/issues/464)) ([f926811](https://github.com/szpaczyna/rpi-k3s/commit/f926811a42d21368c14f64541343465252442365))
* **deps:** update lscr.io/linuxserver/transmission docker tag to v4.1.5 [patch] ([#463](https://github.com/szpaczyna/rpi-k3s/issues/463)) ([0d93b21](https://github.com/szpaczyna/rpi-k3s/commit/0d93b21d0c159530c9e2f2fa298b72057d576cae))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.96.0 [minor] ([#468](https://github.com/szpaczyna/rpi-k3s/issues/468)) ([6603c74](https://github.com/szpaczyna/rpi-k3s/commit/6603c74fb2f23f3ce29ae92a33376db6112bd0e1))
* **deps:** update rancher/local-path-provisioner docker tag to v0.0.39 [patch] ([#465](https://github.com/szpaczyna/rpi-k3s/issues/465)) ([e8155cc](https://github.com/szpaczyna/rpi-k3s/commit/e8155cc39ec2262923d7659fafe1f919c97e909f))
* **traefik-external:** drop manual Gateway API CRD install ([#469](https://github.com/szpaczyna/rpi-k3s/issues/469)) ([d3205e8](https://github.com/szpaczyna/rpi-k3s/commit/d3205e8c341a1bb1e24d8149c708d8d650ff33ed))
* **traefik:** run one replica per instance ([#478](https://github.com/szpaczyna/rpi-k3s/issues/478)) ([bb6b4c3](https://github.com/szpaczyna/rpi-k3s/commit/bb6b4c394bbe9bc09cd4229bd03fff2cfc0aa50a))
* **whoops:** bump to v1.5.0 ([#459](https://github.com/szpaczyna/rpi-k3s/issues/459)) ([f02bf00](https://github.com/szpaczyna/rpi-k3s/commit/f02bf004b32216595fe67b72eed0a0e79b9caa74))


### CI/CD

* skip chart version bump check for Renovate PRs ([#474](https://github.com/szpaczyna/rpi-k3s/issues/474)) ([30d309e](https://github.com/szpaczyna/rpi-k3s/commit/30d309ef5233e52683ce45ceed069a867ca6dfc6))
* skip kind setup when no chart needs testing ([#475](https://github.com/szpaczyna/rpi-k3s/issues/475)) ([720472b](https://github.com/szpaczyna/rpi-k3s/commit/720472b747d0508a17854f405c3db0f5d55eb04e))


### Documentation

* **traefik:** describe the single-replica HPA setup ([#479](https://github.com/szpaczyna/rpi-k3s/issues/479)) ([b75b240](https://github.com/szpaczyna/rpi-k3s/commit/b75b2404af727841ef1918a90154b70a76908cc2))

## [1.1.0](https://github.com/szpaczyna/rpi-k3s/compare/v1.0.0...v1.1.0) (2026-12-11)


### Features

* **whoops:** serve whoops on the internal gateway only ([#431](https://github.com/szpaczyna/rpi-k3s/issues/431)) ([fdb8816](https://github.com/szpaczyna/rpi-k3s/commit/fdb88168cbc6e409f8345be22c24feb12aacef28))


### Bug Fixes

* **ansible:** disable brcmfmac firmware supplicant on gentoo hosts ([#432](https://github.com/szpaczyna/rpi-k3s/issues/432)) ([7bb12fe](https://github.com/szpaczyna/rpi-k3s/commit/7bb12fed88407ab99c7e589e618957f6cdc5a198))
* **ansible:** require typed confirmation in k3s-nuke ([#404](https://github.com/szpaczyna/rpi-k3s/issues/404)) ([f790585](https://github.com/szpaczyna/rpi-k3s/commit/f790585231f0554a84f4ea2292ceef117b349e9b))
* bump max_query_series in loki config ([6b6d12e](https://github.com/szpaczyna/rpi-k3s/commit/6b6d12e8ca1bab4bbff34efb7044017fa42f630d))
* deploy lan-cert in make all, fix GeoLite2 schedule, drop legacy Longhorn cleanup ([#403](https://github.com/szpaczyna/rpi-k3s/issues/403)) ([be3bbd6](https://github.com/szpaczyna/rpi-k3s/commit/be3bbd60bdbea0b5a4328a4f5198c44d964ba448))
* **longhorn:** let Prometheus scrape longhorn-manager metrics ([#401](https://github.com/szpaczyna/rpi-k3s/issues/401)) ([c7559ba](https://github.com/szpaczyna/rpi-k3s/commit/c7559baf966a49aec7734e8efe8defd68cdc3afa))
* **longhorn:** run two replicas of csi-attacher and csi-provisioner ([#456](https://github.com/szpaczyna/rpi-k3s/issues/456)) ([dafded1](https://github.com/szpaczyna/rpi-k3s/commit/dafded1ca7f8266690f65d88f265aeca9a46cae3))
* **media-stack:** skip the flood download when the pinned version is installed ([#405](https://github.com/szpaczyna/rpi-k3s/issues/405)) ([235a6a1](https://github.com/szpaczyna/rpi-k3s/commit/235a6a1e247a2a04cc100a707d05e07534889809))
* **renovate:** open update PRs immediately instead of weekly ([#445](https://github.com/szpaczyna/rpi-k3s/issues/445)) ([a7fd7be](https://github.com/szpaczyna/rpi-k3s/commit/a7fd7beaee319b9c4aefb3b574e46f6f0b1550b4))
* **system-upgrade-controller:** allow upgrade jobs 60 minutes before the deadline ([#457](https://github.com/szpaczyna/rpi-k3s/issues/457)) ([bab588a](https://github.com/szpaczyna/rpi-k3s/commit/bab588a4c26e9f09da8b3c9984dc568900f88ad2))
* **system-upgrade-controller:** use alpine/kubectl for upgrade jobs ([#444](https://github.com/szpaczyna/rpi-k3s/issues/444)) ([d95b072](https://github.com/szpaczyna/rpi-k3s/commit/d95b0726f5d385526e28325ffb96816486583b91))
* **whoops:** admit only the internal gateway and run as non-root ([#453](https://github.com/szpaczyna/rpi-k3s/issues/453)) ([31235f2](https://github.com/szpaczyna/rpi-k3s/commit/31235f29264858dbc22e54fa351e7cc1af2b2b9f))


### Miscellaneous

* **deps:** update dependency ansible-core to v2.22.1 [patch] ([#407](https://github.com/szpaczyna/rpi-k3s/issues/407)) ([1c5a16e](https://github.com/szpaczyna/rpi-k3s/commit/1c5a16e0555a42c74001cb8439ebb385034c165a))
* **deps:** update dependency community.general to v14.1.0 [minor] ([#411](https://github.com/szpaczyna/rpi-k3s/issues/411)) ([a9205ee](https://github.com/szpaczyna/rpi-k3s/commit/a9205ee9c4c8ab39a7ccc7d3f6ce2e613f267e29))
* **deps:** update dependency helm to v4.3.3 [patch] ([#433](https://github.com/szpaczyna/rpi-k3s/issues/433)) ([b883be6](https://github.com/szpaczyna/rpi-k3s/commit/b883be6766fc1873c73ac0e288854c8862f737a8))
* **deps:** update ghcr.io/gethomepage/homepage docker tag to v2.10.0 [minor] ([#447](https://github.com/szpaczyna/rpi-k3s/issues/447)) ([72bd6c1](https://github.com/szpaczyna/rpi-k3s/commit/72bd6c1555d93ecf52f0034e8df9cbc0088f9ee3))
* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.20.1 [patch] ([#408](https://github.com/szpaczyna/rpi-k3s/issues/408)) ([b08c98c](https://github.com/szpaczyna/rpi-k3s/commit/b08c98cbb5213979847c10d9e7f526a8f1f6a48f))
* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.21.0 [minor] ([#439](https://github.com/szpaczyna/rpi-k3s/issues/439)) ([5cd46d4](https://github.com/szpaczyna/rpi-k3s/commit/5cd46d4807fbd29c0698b1267babb22e62288744))
* **deps:** update gitea/gitea docker tag to v28.4.0 [minor] ([#428](https://github.com/szpaczyna/rpi-k3s/issues/428)) ([72df3a8](https://github.com/szpaczyna/rpi-k3s/commit/72df3a8a3ed12f28e6aae883554320a30a965615))
* **deps:** update goacme/lego docker tag to v5.10.1 [minor] ([#448](https://github.com/szpaczyna/rpi-k3s/issues/448)) ([267174c](https://github.com/szpaczyna/rpi-k3s/commit/267174c073fc56a797a061f215b8658c2e92f28f))
* **deps:** update goacme/lego docker tag to v5.9.0 [minor] ([#409](https://github.com/szpaczyna/rpi-k3s/issues/409)) ([804c34f](https://github.com/szpaczyna/rpi-k3s/commit/804c34f785d26306c68b5127e06a688912e0c602))
* **deps:** update googleapis/release-please-action action to v5.0.2 [patch] ([#434](https://github.com/szpaczyna/rpi-k3s/issues/434)) ([b526f57](https://github.com/szpaczyna/rpi-k3s/commit/b526f57d6b876344631acf21a9869ae9195544a9))
* **deps:** update grafana/grafana docker tag to v13.4.0 [minor] ([#440](https://github.com/szpaczyna/rpi-k3s/issues/440)) ([f8635b4](https://github.com/szpaczyna/rpi-k3s/commit/f8635b459a7125c25364489e361caf3b9c890d06))
* **deps:** update helm release fluent-bit to v0.59.0 [minor] ([#412](https://github.com/szpaczyna/rpi-k3s/issues/412)) ([47007b9](https://github.com/szpaczyna/rpi-k3s/commit/47007b961f9dd67c4629cb9a9d21d34318d907ca))
* **deps:** update helm release grafana to v14.7.1 [minor] ([#413](https://github.com/szpaczyna/rpi-k3s/issues/413)) ([2ffbe9f](https://github.com/szpaczyna/rpi-k3s/commit/2ffbe9f057d4f8d84b26ba68d14eae4821f1470d))
* **deps:** update helm release grafana to v14.8.0 [minor] ([#441](https://github.com/szpaczyna/rpi-k3s/issues/441)) ([aea0d8d](https://github.com/szpaczyna/rpi-k3s/commit/aea0d8d30610f2c32cb321c4b5e32cbef0a5cc02))
* **deps:** update helm release grafana to v14.9.0 [minor] ([#442](https://github.com/szpaczyna/rpi-k3s/issues/442)) ([547624b](https://github.com/szpaczyna/rpi-k3s/commit/547624b9a9212a6d4c7c546f7d7e4ca1c219902e))
* **deps:** update helm release grafana to v15 [major] ([#452](https://github.com/szpaczyna/rpi-k3s/issues/452)) ([2e2425f](https://github.com/szpaczyna/rpi-k3s/commit/2e2425f11dfca09e126298ea06770339701e3436))
* **deps:** update helm release longhorn to v1.13.0 [minor] ([#236](https://github.com/szpaczyna/rpi-k3s/issues/236)) ([4cac926](https://github.com/szpaczyna/rpi-k3s/commit/4cac9261ed419a4f16111adfe15eca0969c9be94))
* **deps:** update helm release prometheus to v31.0.2 [patch] ([#410](https://github.com/szpaczyna/rpi-k3s/issues/410)) ([0604e48](https://github.com/szpaczyna/rpi-k3s/commit/0604e48417dc116578985402dd73a090a7629825))
* **deps:** update helm release prometheus to v31.1.0 [minor] ([#443](https://github.com/szpaczyna/rpi-k3s/issues/443)) ([a25711d](https://github.com/szpaczyna/rpi-k3s/commit/a25711d21c1fa673517ad2838fab7184dcd4fd09))
* **deps:** update helm release prometheus to v31.2.0 [minor] ([#449](https://github.com/szpaczyna/rpi-k3s/issues/449)) ([1af2be3](https://github.com/szpaczyna/rpi-k3s/commit/1af2be338d7cd5d62e1a8b8721f32f92992894c1))
* **deps:** update helm release traefik to v43.1.0 [minor] ([#429](https://github.com/szpaczyna/rpi-k3s/issues/429)) ([f288027](https://github.com/szpaczyna/rpi-k3s/commit/f288027123393047ea5b536cb2d86ce6c1822c8b))
* **deps:** update helm release traefik to v43.2.0 [minor] ([#450](https://github.com/szpaczyna/rpi-k3s/issues/450)) ([8f4efff](https://github.com/szpaczyna/rpi-k3s/commit/8f4efff7d1401bc74432de26e2fce03d0c0c7841))
* **deps:** update helm release x509-certificate-exporter to v4.2.5 [patch] ([#435](https://github.com/szpaczyna/rpi-k3s/issues/435)) ([244006d](https://github.com/szpaczyna/rpi-k3s/commit/244006d949d93c4b7517552346cdae49a21e2c68))
* **deps:** update helm release x509-certificate-exporter to v4.2.6 [patch] ([#446](https://github.com/szpaczyna/rpi-k3s/issues/446)) ([a5436d1](https://github.com/szpaczyna/rpi-k3s/commit/a5436d18a4559865a4763303376ec8e9ce023101))
* **deps:** update nginx docker tag to v1.31.11 [patch] ([#436](https://github.com/szpaczyna/rpi-k3s/issues/436)) ([3dab484](https://github.com/szpaczyna/rpi-k3s/commit/3dab484255a7c2e1160490c269c64cae0cb9c2d3))
* **deps:** update python docker tag to v3.15 [minor] ([#414](https://github.com/szpaczyna/rpi-k3s/issues/414)) ([150a1e8](https://github.com/szpaczyna/rpi-k3s/commit/150a1e81db3b1f5ed1de1148e359a63666719d93))
* **deps:** update python docker tag to v3.15.3 [patch] ([#437](https://github.com/szpaczyna/rpi-k3s/issues/437)) ([0f05d61](https://github.com/szpaczyna/rpi-k3s/commit/0f05d6176c8977df4fd47646bdd26110641030ca))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.17.0 [minor] ([#451](https://github.com/szpaczyna/rpi-k3s/issues/451)) ([17e0b58](https://github.com/szpaczyna/rpi-k3s/commit/17e0b58310e6fc0cd8d24a8c7bc0408c205f1fb9))
* **deps:** update rancher/local-path-provisioner docker tag to v0.0.38 [patch] ([#415](https://github.com/szpaczyna/rpi-k3s/issues/415)) ([73c54b0](https://github.com/szpaczyna/rpi-k3s/commit/73c54b02108835e3e64324e29f03d61f72b84cc0))
* **deps:** update redis docker tag to v8.12.1 [minor] ([#430](https://github.com/szpaczyna/rpi-k3s/issues/430)) ([1fbbfd7](https://github.com/szpaczyna/rpi-k3s/commit/1fbbfd714cfc042c2e17750855ffee6bd7e8b1bf))
* **deps:** update redis docker tag to v8.12.2 [patch] ([#438](https://github.com/szpaczyna/rpi-k3s/issues/438)) ([4a6a622](https://github.com/szpaczyna/rpi-k3s/commit/4a6a6226ea58462afc049105c800fa187fa14ca0))
* **deps:** update speedtest exporter docker tag to v.2.2.2 ([7056def](https://github.com/szpaczyna/rpi-k3s/commit/7056def02f70d79b52ea1b15487b885075cc8eac))
* **deps:** update szpaczyn/transmission-exporter docker tag to v1.0.3 [patch] ([#426](https://github.com/szpaczyna/rpi-k3s/issues/426)) ([c1f41a5](https://github.com/szpaczyna/rpi-k3s/commit/c1f41a569b13c81fd9d632edbf42796d9d0b5e3f))
* **deps:** update vaultwarden/server docker tag to v1.37.5 [patch] ([#427](https://github.com/szpaczyna/rpi-k3s/issues/427)) ([ea1a1ba](https://github.com/szpaczyna/rpi-k3s/commit/ea1a1babeefe78ec988656506b2c47e9a47cd0d0))
* **deps:** update whoops docker tag to 1.3.8 ([4699670](https://github.com/szpaczyna/rpi-k3s/commit/46996703e0e2fb4b35fa8a28b652ac99ecd07729))
* **deps:** updated grafana-backup-tool to 1.4.3 ([#417](https://github.com/szpaczyna/rpi-k3s/issues/417)) ([f69f322](https://github.com/szpaczyna/rpi-k3s/commit/f69f322e66356d81f3b3a319e1497945abe33dcb))
* **docs:** added small note ([3c9b788](https://github.com/szpaczyna/rpi-k3s/commit/3c9b788dee2bcdcdb8919efcb8ce923b81424d50))
* **homepage:** bump to v2.9.1 ([#420](https://github.com/szpaczyna/rpi-k3s/issues/420)) ([95a9709](https://github.com/szpaczyna/rpi-k3s/commit/95a9709e2a5983395e23f66970633ab988a3f5e4))
* **media-stack:** bump lidarr to 3.1.6 ([#418](https://github.com/szpaczyna/rpi-k3s/issues/418)) ([5be6c20](https://github.com/szpaczyna/rpi-k3s/commit/5be6c2031a9460a09d4f0a2860a7c925da686b56))
* **media-stack:** bump prowlarr to 3.1.0 ([#422](https://github.com/szpaczyna/rpi-k3s/issues/422)) ([21b18b8](https://github.com/szpaczyna/rpi-k3s/commit/21b18b8f104ba60a9df99d40deca78bd25e9b656))
* **media-stack:** bump radarr to 7.0.3 ([#421](https://github.com/szpaczyna/rpi-k3s/issues/421)) ([361e6da](https://github.com/szpaczyna/rpi-k3s/commit/361e6da4c4d9b6052d452a47cad8b391c6857ae4))
* **media-stack:** bump transmission to 4.1.4 ([#419](https://github.com/szpaczyna/rpi-k3s/issues/419)) ([07824d0](https://github.com/szpaczyna/rpi-k3s/commit/07824d0073f9de108d93f68c7c2a72410d9c623b))
* **media-stack:** disable Sentry analytics in the *arr apps ([#425](https://github.com/szpaczyna/rpi-k3s/issues/425)) ([6b7ea02](https://github.com/szpaczyna/rpi-k3s/commit/6b7ea02c824ce0b1a037ba189a9892468fe7092f))
* **renovate:** scan values-public.yaml and the media-stack images map ([#423](https://github.com/szpaczyna/rpi-k3s/issues/423)) ([67d705d](https://github.com/szpaczyna/rpi-k3s/commit/67d705dea94bfdccbf70e915c18aa444c77e681f))
* **system-upgrade-controller:** drop the unused plan channel ([#406](https://github.com/szpaczyna/rpi-k3s/issues/406)) ([7809b2b](https://github.com/szpaczyna/rpi-k3s/commit/7809b2b5c68767db9df80d01477727e9e1a0f660))
* **unifipoller:** bump to v5.12.0 ([#424](https://github.com/szpaczyna/rpi-k3s/issues/424)) ([88581f0](https://github.com/szpaczyna/rpi-k3s/commit/88581f0fdd1829a76c3196b18bdb7296e8a7197f))
* **whoops:** bump to v1.3.7 ([#416](https://github.com/szpaczyna/rpi-k3s/issues/416)) ([aa67e8a](https://github.com/szpaczyna/rpi-k3s/commit/aa67e8a5b79a4de5a628b02b9604ded04acc8762))
* **whoops:** bump to v1.4.2 ([#454](https://github.com/szpaczyna/rpi-k3s/issues/454)) ([cff2886](https://github.com/szpaczyna/rpi-k3s/commit/cff28869f3a1c90bfeac4bafecf1594e7160e4ff))

## [1.0.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.7.0...v1.0.0) (2026-11-29)


### Features

* **auth:** put LAN web UIs behind Authelia forward-auth ([#370](https://github.com/szpaczyna/rpi-k3s/issues/370)) ([89824f8](https://github.com/szpaczyna/rpi-k3s/commit/89824f8a1c1c4d7fc6e85cbe9fdeeaa06602ca9a))
* **auth:** sign in to Grafana, Gitea, Vaultwarden and BookLore through Authelia OIDC ([#372](https://github.com/szpaczyna/rpi-k3s/issues/372)) ([2f553fc](https://github.com/szpaczyna/rpi-k3s/commit/2f553fc2bfb9d68bd74ec62b369557760db8a77f))
* **dns:** move LAN names from .home to lan.shpaq.org ([#367](https://github.com/szpaczyna/rpi-k3s/issues/367)) ([af1ddf4](https://github.com/szpaczyna/rpi-k3s/commit/af1ddf4e3aad67cb10a1559ef5d4bd174612fa06))
* **dockerhub-exporter:** add Helm chart and Grafana dashboard ([#352](https://github.com/szpaczyna/rpi-k3s/issues/352)) ([f64e291](https://github.com/szpaczyna/rpi-k3s/commit/f64e291f72a478ce7945760e93a2730670a2f03a))
* **grafana:** upgrade to Grafana 13.3.2 on the grafana-community chart ([#386](https://github.com/szpaczyna/rpi-k3s/issues/386)) ([8bf0a98](https://github.com/szpaczyna/rpi-k3s/commit/8bf0a98f242ef80f67a67720048a09ec1b9331d8))
* **lan-cert:** issue Let's Encrypt wildcard for lan.shpaq.org with lego ([#366](https://github.com/szpaczyna/rpi-k3s/issues/366)) ([035eb33](https://github.com/szpaczyna/rpi-k3s/commit/035eb3359670ba98b883d23bb41e08286adffe56))
* **longhorn:** upgrade to version 1.12.2 ([76affb1](https://github.com/szpaczyna/rpi-k3s/commit/76affb1dc84b8925a084f18d4c578a624126970b))
* **media-postgresql:** add a PostgreSQL 17 instance for the *arr apps ([#396](https://github.com/szpaczyna/rpi-k3s/issues/396)) ([40f41cf](https://github.com/szpaczyna/rpi-k3s/commit/40f41cfab01a06d7e5c2a39ba8cd5af0e8e0cb9a))
* **media-stack:** declare Prowlarr and Bazarr integrations in values ([#398](https://github.com/szpaczyna/rpi-k3s/issues/398)) ([07595b2](https://github.com/szpaczyna/rpi-k3s/commit/07595b2911c7b06eedf7c27f2ebaf52e9074fc60))
* **media-stack:** migrate transmission exporter to j-dumbell image ([#344](https://github.com/szpaczyna/rpi-k3s/issues/344)) ([44bc00b](https://github.com/szpaczyna/rpi-k3s/commit/44bc00be23aa282e57f23044c8cacc131d3416f2))
* **media-stack:** move the *arr apps to media-postgresql ([#397](https://github.com/szpaczyna/rpi-k3s/issues/397)) ([cf87819](https://github.com/szpaczyna/rpi-k3s/commit/cf87819329dee8302e26bb912143b065b981e111))
* **pihole:** drop .home device records and the home revServer ([#373](https://github.com/szpaczyna/rpi-k3s/issues/373)) ([3d4f20a](https://github.com/szpaczyna/rpi-k3s/commit/3d4f20ae6280ff03634b1344fdd106a21fba0123))
* **renovate:** move from the in-cluster CronJob to the Mend Renovate app ([#384](https://github.com/szpaczyna/rpi-k3s/issues/384)) ([c438038](https://github.com/szpaczyna/rpi-k3s/commit/c4380388724e6b590f5dbc460c5c7ccb6d9d70a6))
* **speedtest:** add TCP probes and bump exporter to v2.1.1 ([#353](https://github.com/szpaczyna/rpi-k3s/issues/353)) ([120d77b](https://github.com/szpaczyna/rpi-k3s/commit/120d77b9c0f227bda739bc14a8cb6d9ac0543d91))
* **speedtest:** bump exporter to v2.2.0 ([#355](https://github.com/szpaczyna/rpi-k3s/issues/355)) ([69eeff1](https://github.com/szpaczyna/rpi-k3s/commit/69eeff1c12e0c6e0a9ee93b87e1ce067c92424f5))
* **speedtest:** bump exporter to v2.2.1 ([#365](https://github.com/szpaczyna/rpi-k3s/issues/365)) ([bc40cc7](https://github.com/szpaczyna/rpi-k3s/commit/bc40cc78e86bdd6904e8dc85aa1cfc291c4363e9))
* **speedtest:** switch to speedtest-exporter v2.0.0 and /metrics ([#349](https://github.com/szpaczyna/rpi-k3s/issues/349)) ([2dd7255](https://github.com/szpaczyna/rpi-k3s/commit/2dd7255a71993638f12730deb573317d0c395f46))


### Bug Fixes

* **ansible:** load unit changes on k3s restart and stop blanket service restarts ([#328](https://github.com/szpaczyna/rpi-k3s/issues/328)) ([ca8b88d](https://github.com/szpaczyna/rpi-k3s/commit/ca8b88d862cbc02b778b5ec983f72149c667b132))
* **ansible:** set the lan.shpaq.org search domain on all hosts ([#385](https://github.com/szpaczyna/rpi-k3s/issues/385)) ([65afbd6](https://github.com/szpaczyna/rpi-k3s/commit/65afbd6db59610ae8a6f08c3a68043e1f0cb6dd6))
* **apps-postgresql:** load customConfig and grow the volume to 10Gi ([#394](https://github.com/szpaczyna/rpi-k3s/issues/394)) ([f1c06f6](https://github.com/szpaczyna/rpi-k3s/commit/f1c06f6b9035de5d210d32725008bcf3c4873f59))
* **apps-postgresql:** manage pg_hba.conf and require scram-sha-256 ([#395](https://github.com/szpaczyna/rpi-k3s/issues/395)) ([e50fce2](https://github.com/szpaczyna/rpi-k3s/commit/e50fce2083d84594a26739f2a391dee5c118515b))
* **apps-postgresql:** rotate bitwarden, gitea and kanboard passwords, drop keycloak ([#391](https://github.com/szpaczyna/rpi-k3s/issues/391)) ([ca8ec6d](https://github.com/szpaczyna/rpi-k3s/commit/ca8ec6d8ad1549fd6acce011b8e2fcecf6adbda9))
* **bitwarden:** clear rollingUpdate when switching to Recreate ([#330](https://github.com/szpaczyna/rpi-k3s/issues/330)) ([265f69c](https://github.com/szpaczyna/rpi-k3s/commit/265f69c9d4c0ae562d3e061cc68e72e4caab0db5))
* **booklore:** run v2.4.0 as uid 568 with a startup probe ([#334](https://github.com/szpaczyna/rpi-k3s/issues/334)) ([c21340b](https://github.com/szpaczyna/rpi-k3s/commit/c21340b9da9d0aabdb31e39073e8637cac92e585))
* **ci:** provide media-stack secret and host path in kind ([#368](https://github.com/szpaczyna/rpi-k3s/issues/368)) ([11e1f1a](https://github.com/szpaczyna/rpi-k3s/commit/11e1f1a27e52f5111bfb2b6c49b915a69a05f344))
* harden backups and CI checks, drop dead docs tooling ([#354](https://github.com/szpaczyna/rpi-k3s/issues/354)) ([1e33585](https://github.com/szpaczyna/rpi-k3s/commit/1e33585a7b5c8643d2d9338e95330a215d4dbf27))
* **helm:** follow-ups for metallb, middlewares, bitwarden and CI ([#329](https://github.com/szpaczyna/rpi-k3s/issues/329)) ([c23ba23](https://github.com/szpaczyna/rpi-k3s/commit/c23ba2335a706e83d0c152f09b1769897d8b612d))
* **helm:** put auth.shpaq.org behind security-chain and remove drift and dead code ([#327](https://github.com/szpaczyna/rpi-k3s/issues/327)) ([f2d1fd1](https://github.com/szpaczyna/rpi-k3s/commit/f2d1fd19de96bfb551ab42dc13b6c1bbeeb52311))
* **loki:** retain the PVC when the StatefulSet is scaled down or deleted ([f594d98](https://github.com/szpaczyna/rpi-k3s/commit/f594d98b0f3b52cd3d977681fe450a5ed049086f))
* **media-stack:** enable bazarr episode subtitle metrics, drop Authelia from homepage ([#387](https://github.com/szpaczyna/rpi-k3s/issues/387)) ([c5a9024](https://github.com/szpaczyna/rpi-k3s/commit/c5a90245574403cba93bd8846d0c49f9d33515a4))
* **media-stack:** grow readarr config volume to 2Gi ([#371](https://github.com/szpaczyna/rpi-k3s/issues/371)) ([48f1062](https://github.com/szpaczyna/rpi-k3s/commit/48f10625bfd8cb97051001f7d0736498ed639289))
* **media-stack:** keep 5 rotated log files per Servarr app ([#399](https://github.com/szpaczyna/rpi-k3s/issues/399)) ([a0a1b9e](https://github.com/szpaczyna/rpi-k3s/commit/a0a1b9e87a92c6dc53865ab3c13c3c22ece0b675))
* **media-stack:** log at info level in the Servarr apps ([#400](https://github.com/szpaczyna/rpi-k3s/issues/400)) ([d499471](https://github.com/szpaczyna/rpi-k3s/commit/d499471b8c76a12e09d31469a2c15e9432f15594))
* **media-stack:** pin readarr API key to the exporter secret ([#374](https://github.com/szpaczyna/rpi-k3s/issues/374)) ([15ca786](https://github.com/szpaczyna/rpi-k3s/commit/15ca786a3becb0da1122c36474d4361af75ea837))
* **media-stack:** pin UrlBase and API key for the *arr apps via env ([#388](https://github.com/szpaczyna/rpi-k3s/issues/388)) ([a6f70f9](https://github.com/szpaczyna/rpi-k3s/commit/a6f70f93bc403ef2753fd020aaaf327e8c8f5d98))
* **media-stack:** scrape readarr in kubernetes-pods-slow with a 45s timeout ([#389](https://github.com/szpaczyna/rpi-k3s/issues/389)) ([067f2df](https://github.com/szpaczyna/rpi-k3s/commit/067f2df5870b8d199ff5709c99d3db5d56449274))
* new media apikeys ([92ea80b](https://github.com/szpaczyna/rpi-k3s/commit/92ea80b14c4f832de0beced14a29cadf162689cd))
* **nginx:** CVE-2026-123633 / 	CVE-2026-123007 ([8f3a20a](https://github.com/szpaczyna/rpi-k3s/commit/8f3a20ab1d33f1a442ea0ab85ae28fb05c4f1e2b))
* **postgresql:** fail backup jobs on dump errors and ignore decrypted secrets ([#326](https://github.com/szpaczyna/rpi-k3s/issues/326)) ([e0ea74f](https://github.com/szpaczyna/rpi-k3s/commit/e0ea74f52f66ab8b4af4ac38ef29a59c39b45a5f))
* removed unused databases and roles ([c2d6a80](https://github.com/szpaczyna/rpi-k3s/commit/c2d6a80a66d455e0cb0da7f2123b4a1c525d8e23))
* **speedtest:** drop prometheus.io scrape annotations ([#351](https://github.com/szpaczyna/rpi-k3s/issues/351)) ([d070cdd](https://github.com/szpaczyna/rpi-k3s/commit/d070cdd7b99a76456baf3a815be60c425c8fc96b))
* **speedtest:** use Recreate strategy for the hostNetwork pod ([#350](https://github.com/szpaczyna/rpi-k3s/issues/350)) ([243d7fd](https://github.com/szpaczyna/rpi-k3s/commit/243d7fde6240bb741eb6222d276cde7184fc92f0))
* **version-checker:** rotate Docker Hub token ([b9ab414](https://github.com/szpaczyna/rpi-k3s/commit/b9ab414f92cb41e5dbd46b744a0200b93fa307b9))
* **x509:** update dashboard for v4 metrics ([#369](https://github.com/szpaczyna/rpi-k3s/issues/369)) ([4b1c0db](https://github.com/szpaczyna/rpi-k3s/commit/4b1c0dbfcf77527348bf31e8586ae40bac5b5932))


### Miscellaneous

* **deps:** ansible-lint 26.11.1, booklore mariadb 11.8.10 ([#381](https://github.com/szpaczyna/rpi-k3s/issues/381)) ([e3185d2](https://github.com/szpaczyna/rpi-k3s/commit/e3185d23b16ab69c210179788f3ab3d6be5f5193))
* **deps:** update dependency community.general to v14 [major] ([#341](https://github.com/szpaczyna/rpi-k3s/issues/341)) ([7b6aacf](https://github.com/szpaczyna/rpi-k3s/commit/7b6aacf25a81c0441de22578f23996251f17703e))
* **deps:** update dependency html-proofer to v5 [major] ([#342](https://github.com/szpaczyna/rpi-k3s/issues/342)) ([a582252](https://github.com/szpaczyna/rpi-k3s/commit/a582252e0c9f1ee724f4ba179a4ebf27b589fa98))
* **deps:** update dependency pyyaml to v6.0.4 [patch] ([#357](https://github.com/szpaczyna/rpi-k3s/issues/357)) ([29167ce](https://github.com/szpaczyna/rpi-k3s/commit/29167ce56acacc1dcbb1f278745ce9f4ed15cdf8))
* **deps:** update dependency rubocop to v1 [major] ([#343](https://github.com/szpaczyna/rpi-k3s/issues/343)) ([6abef7f](https://github.com/szpaczyna/rpi-k3s/commit/6abef7f6aeb4c612566cdc216fa3f9dcc9b77146))
* **deps:** update ghcr.io/promhippie/dockerhub-exporter docker tag to v2.20.0 [minor] ([#361](https://github.com/szpaczyna/rpi-k3s/issues/361)) ([61b2841](https://github.com/szpaczyna/rpi-k3s/commit/61b2841de39b109d8fe0042d55c9483b96553b0b))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.447.1 [minor] ([#338](https://github.com/szpaczyna/rpi-k3s/issues/338)) ([6257317](https://github.com/szpaczyna/rpi-k3s/commit/62573179f640c9265e5929542a99c4a0f8e97a30))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v47 [major] ([#363](https://github.com/szpaczyna/rpi-k3s/issues/363)) ([21db31c](https://github.com/szpaczyna/rpi-k3s/commit/21db31c33d1ff80e68b3e2d1eda47da14cbc7b06))
* **deps:** update helm release authelia to v0.11.23 [patch] ([#392](https://github.com/szpaczyna/rpi-k3s/issues/392)) ([ff5c209](https://github.com/szpaczyna/rpi-k3s/commit/ff5c209deab5cf5e20c074bf1ad0cea54056b909))
* **deps:** update helm release loki to v7.7.0 [minor] ([#339](https://github.com/szpaczyna/rpi-k3s/issues/339)) ([44b48ab](https://github.com/szpaczyna/rpi-k3s/commit/44b48ab2f81d8aba9c96178d3fdb51f4b4a2e010))
* **deps:** update helm release prometheus to v29.47.2 [minor] ([#340](https://github.com/szpaczyna/rpi-k3s/issues/340)) ([0d22a98](https://github.com/szpaczyna/rpi-k3s/commit/0d22a982370b7b8e62921f1639040204e102f145))
* **deps:** update helm release traefik to v42.4.1 [patch] ([#336](https://github.com/szpaczyna/rpi-k3s/issues/336)) ([ea7d15c](https://github.com/szpaczyna/rpi-k3s/commit/ea7d15cbf5e8b82789d1028508dd0c9c6486bc11))
* **deps:** update helm release traefik to v43 [major] ([#364](https://github.com/szpaczyna/rpi-k3s/issues/364)) ([e46f308](https://github.com/szpaczyna/rpi-k3s/commit/e46f308f5d3cb447d87ecdb2ea2a6a12bc75fb0b))
* **deps:** update nginx docker tag to v1.31.10 [patch] ([#360](https://github.com/szpaczyna/rpi-k3s/issues/360)) ([6dccf20](https://github.com/szpaczyna/rpi-k3s/commit/6dccf202128bcde5c8c6a81864472f4c7b48801a))
* **deps:** update prometheus/node-exporter docker tag to v1.13.1 [minor] ([#393](https://github.com/szpaczyna/rpi-k3s/issues/393)) ([6d058d4](https://github.com/szpaczyna/rpi-k3s/commit/6d058d4e5435bd85a132efcbe02eab36c8876dcd))
* **deps:** update python docker tag to v3.15.2 [minor] ([#319](https://github.com/szpaczyna/rpi-k3s/issues/319)) ([edbdf92](https://github.com/szpaczyna/rpi-k3s/commit/edbdf92d6b4fefd064abc094f28f1423dd4a71f2))
* **deps:** update rancher/system-upgrade-controller docker tag to v0.21.1 [patch] ([#337](https://github.com/szpaczyna/rpi-k3s/issues/337)) ([c70eb3c](https://github.com/szpaczyna/rpi-k3s/commit/c70eb3cbb3c9d6a0e044a2e7a2ab6f98cd7e7dac))
* **lan-cert:** update lego to v5.8.1 and kubectl to 1.37.3 ([#383](https://github.com/szpaczyna/rpi-k3s/issues/383)) ([f529a79](https://github.com/szpaczyna/rpi-k3s/commit/f529a79d58392e56eb2ffbae5781ecbc20e183a5))
* **media-stack:** bump transmission exporter to v1.0.1 ([#345](https://github.com/szpaczyna/rpi-k3s/issues/345)) ([6d0a5c0](https://github.com/szpaczyna/rpi-k3s/commit/6d0a5c063effd6c887dd212f4f85398947786f44))
* **media-stack:** bump transmission exporter to v1.0.2 ([#346](https://github.com/szpaczyna/rpi-k3s/issues/346)) ([3fe339f](https://github.com/szpaczyna/rpi-k3s/commit/3fe339f60affa83b885f5ae59d57beb3275b3074))
* **pre-commit:** run shellcheck from the local binary ([3fd7a1f](https://github.com/szpaczyna/rpi-k3s/commit/3fd7a1ff89d24240ae23f1705349099ef63f0844))
* **prometheus:** update chart to 31.0.0 ([#382](https://github.com/szpaczyna/rpi-k3s/issues/382)) ([be58407](https://github.com/szpaczyna/rpi-k3s/commit/be58407ce1f742a58ab8d26256582fd8fe7cd0e3))
* **speedtest:** switch to speedtest-exporter v1.2.0 image ([#348](https://github.com/szpaczyna/rpi-k3s/issues/348)) ([0220dec](https://github.com/szpaczyna/rpi-k3s/commit/0220deca0d939523811d29b4629636b1a3f0334d))
* **version-checker:** bump image to v0.12.0 ([#347](https://github.com/szpaczyna/rpi-k3s/issues/347)) ([42ec596](https://github.com/szpaczyna/rpi-k3s/commit/42ec59694163e9577432e88028819d166845d8a3))
* **whoops:** bump to v1.3.0 ([#322](https://github.com/szpaczyna/rpi-k3s/issues/322)) ([737686d](https://github.com/szpaczyna/rpi-k3s/commit/737686db45c6866ccdcd86e82f53b4d378a3ea48))
* **whoops:** bump to v1.3.1 ([#324](https://github.com/szpaczyna/rpi-k3s/issues/324)) ([ac16e16](https://github.com/szpaczyna/rpi-k3s/commit/ac16e16c1118a9bc231bf042ce88d294e6a19542))
* **whoops:** bump to v1.3.2 ([#325](https://github.com/szpaczyna/rpi-k3s/issues/325)) ([8bcdd63](https://github.com/szpaczyna/rpi-k3s/commit/8bcdd63d488506ffbfa6353b3cc252cb6ead0080))
* **whoops:** bump to v1.3.3 ([#332](https://github.com/szpaczyna/rpi-k3s/issues/332)) ([40328b0](https://github.com/szpaczyna/rpi-k3s/commit/40328b07934aca7ac43acdb3d31befba2f0c0366))
* **whoops:** bump to v1.3.4 ([#333](https://github.com/szpaczyna/rpi-k3s/issues/333)) ([97f2ea4](https://github.com/szpaczyna/rpi-k3s/commit/97f2ea44638f082a18a178cd5ce2520d10812b6d))


### CI/CD

* install booklore and middlewares in Chart Testing on arm64 ([#331](https://github.com/szpaczyna/rpi-k3s/issues/331)) ([656ce2b](https://github.com/szpaczyna/rpi-k3s/commit/656ce2bab576dc5efa5c081ea3f795c8cfacf652))


### Documentation

* **speedtest:** describe the exporter's 10 minute result cache ([9a3f974](https://github.com/szpaczyna/rpi-k3s/commit/9a3f9747761b6b0d3caccbbfab2d22cd7c9e1e6d))


### Refactoring

* **postgresql:** move the morphine chart to cluster/helm/apps-postgresql ([#390](https://github.com/szpaczyna/rpi-k3s/issues/390)) ([ab9c27f](https://github.com/szpaczyna/rpi-k3s/commit/ab9c27fedc69701d6e27551d026aa0543c06716b))

## [0.7.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.8...v0.7.0) (2026-11-16)


### Features

* add dotfiles playbook for all nodes ([#311](https://github.com/szpaczyna/rpi-k3s/issues/311)) ([9e9776d](https://github.com/szpaczyna/rpi-k3s/commit/9e9776de2a553f81c4b18f888263a0c314104e1e))
* **ansible:** join and remove k3s workers one at a time ([#294](https://github.com/szpaczyna/rpi-k3s/issues/294)) ([e8b3b6a](https://github.com/szpaczyna/rpi-k3s/commit/e8b3b6af43fae9e6940208a4ebca065b14e46fae))
* **homepage:** add Homepage dashboard at homepage.home ([#293](https://github.com/szpaczyna/rpi-k3s/issues/293)) ([48e73cd](https://github.com/szpaczyna/rpi-k3s/commit/48e73cda5f0fc3382c4de2627f5657cb65e6edc6))
* **logging:** ship host auth and fail2ban logs to Loki ([#285](https://github.com/szpaczyna/rpi-k3s/issues/285)) ([b6f44f4](https://github.com/szpaczyna/rpi-k3s/commit/b6f44f4abab47cb7716e10ea12e9f8de7c98e05b))
* **monitoring:** added custom httproute metric ([a3875d7](https://github.com/szpaczyna/rpi-k3s/commit/a3875d71345a2acde30507a2d7af7dec34b47ea3))
* **monitoring:** added NodeSelector to kubeStateMetrics ([7195304](https://github.com/szpaczyna/rpi-k3s/commit/71953046cd62a832e9156c305158b6124d6f9d55))
* refine dotfiles role (zoxide, tmux, nvim) ([#312](https://github.com/szpaczyna/rpi-k3s/issues/312)) ([05946f3](https://github.com/szpaczyna/rpi-k3s/commit/05946f34e7c27e23f60f317b1f2cc9eebeb84d6a))
* **sshd:** restrict port 22 to Poland and ban scanners sooner ([#289](https://github.com/szpaczyna/rpi-k3s/issues/289)) ([9db1f6c](https://github.com/szpaczyna/rpi-k3s/commit/9db1f6c42203b8961d1527488c1096e4241ea276))
* **x509:** switch to upstream chart 4.2.2 ([#284](https://github.com/szpaczyna/rpi-k3s/issues/284)) ([bc5340a](https://github.com/szpaczyna/rpi-k3s/commit/bc5340ab8cd95b885e5e0ba30df5327f1e2cedb5))


### Bug Fixes

* added fd-find to installed packages ([2e1f16d](https://github.com/szpaczyna/rpi-k3s/commit/2e1f16dda0298f17a9e49473cb205a0710b069f0))
* bump booklore memory limit ([5529729](https://github.com/szpaczyna/rpi-k3s/commit/552972951a387075a5d06ea6c543a0cd0372335f))
* changed chroma to pygmentize in zsh env ([bc8fcd8](https://github.com/szpaczyna/rpi-k3s/commit/bc8fcd8f97f4e6d341ade6ae1039a1c8cdf09eab))
* **gitea:** increased memory limits ([e38e729](https://github.com/szpaczyna/rpi-k3s/commit/e38e72982e180b9600d1bc3be0dc75044e42b2f7))
* **helm:** align appVersion with images, make files/index.html authoritative, drop dead helper ([#268](https://github.com/szpaczyna/rpi-k3s/issues/268)) ([0681a66](https://github.com/szpaczyna/rpi-k3s/commit/0681a66ffc7afbbb67891f592ad63ac4ba70e385))
* **helm:** quote openweather values, remove duplicate gentoo manifests, fix stale doc references ([#269](https://github.com/szpaczyna/rpi-k3s/issues/269)) ([27cbf1f](https://github.com/szpaczyna/rpi-k3s/commit/27cbf1f79e1260a0717895566b2566ffc47d39b4))
* **k3s:** disable flannel DirectRouting (routes flushed by networkd) ([#315](https://github.com/szpaczyna/rpi-k3s/issues/315)) ([e2343b4](https://github.com/szpaczyna/rpi-k3s/commit/e2343b4ed5dcd9233deafcfcf618fcfe8075b465))
* **logging:** extract sshd client address by its port ([#288](https://github.com/szpaczyna/rpi-k3s/issues/288)) ([b324d33](https://github.com/szpaczyna/rpi-k3s/commit/b324d3360aedd57d5b3a6ec214e46a119e12f0cc))
* **logging:** ship host logs from blueberry only ([#287](https://github.com/szpaczyna/rpi-k3s/issues/287)) ([fbf4f57](https://github.com/szpaczyna/rpi-k3s/commit/fbf4f57da20d67872295ebb72517ca42b358abea))
* **make:** added help to makefile and changed default action ([25cf625](https://github.com/szpaczyna/rpi-k3s/commit/25cf62547c51a2fe3137352e3783e48ef5a412e3))
* **media-stack:** switch readarr image to pennydreadful/bookshelf (softcover) ([#314](https://github.com/szpaczyna/rpi-k3s/issues/314)) ([51e8a47](https://github.com/szpaczyna/rpi-k3s/commit/51e8a4706014d2c02fd8aa0a22db4d4b7e1cdcec))
* render fdfind alias condition outside raw block ([#313](https://github.com/szpaczyna/rpi-k3s/issues/313)) ([213429f](https://github.com/szpaczyna/rpi-k3s/commit/213429f44a92883427b278cf8bd59000b744685b))
* **renovate:** secrets update ([96f3359](https://github.com/szpaczyna/rpi-k3s/commit/96f335936c98a4f3506965591ec79a646a53f51e))
* restore package.json and package-lock.json for release-please ([#286](https://github.com/szpaczyna/rpi-k3s/issues/286)) ([9268eb7](https://github.com/szpaczyna/rpi-k3s/commit/9268eb794277c5d0fa0f0ed1555b69e2cc7cdc10))
* **shpaq-org:** render landing page consistently on mobile ([#300](https://github.com/szpaczyna/rpi-k3s/issues/300)) ([35bab65](https://github.com/szpaczyna/rpi-k3s/commit/35bab659edbb25f230e7c52f54815ceba71595d6))
* **system-upgrade-controller:** default deploy version to values.yaml ([#321](https://github.com/szpaczyna/rpi-k3s/issues/321)) ([6f391b0](https://github.com/szpaczyna/rpi-k3s/commit/6f391b0dfc94771c5503c73e5ca20b65ac0e50b8))
* **traefik:** move service fields into spec for chart 42.4.0 ([#320](https://github.com/szpaczyna/rpi-k3s/issues/320)) ([323d699](https://github.com/szpaczyna/rpi-k3s/commit/323d699c613a12188164c60aac30faec65511143))
* **x509-certificate-exporter:** correct rbacProxy values keys ([#266](https://github.com/szpaczyna/rpi-k3s/issues/266)) ([0a40e59](https://github.com/szpaczyna/rpi-k3s/commit/0a40e5964b26159f23bc64acec9a9f06f62974fc))
* zsh_reload function ([67154e8](https://github.com/szpaczyna/rpi-k3s/commit/67154e8d0ba1d3807327568b4d4cfc7b505481aa))


### Miscellaneous

* clean up unused charts and dead scripts ([#281](https://github.com/szpaczyna/rpi-k3s/issues/281)) ([9f77432](https://github.com/szpaczyna/rpi-k3s/commit/9f77432866f92e63e5526a55b031c39241413b46))
* **deps:** update azure/setup-helm action to v5.1.0 [minor] ([#318](https://github.com/szpaczyna/rpi-k3s/issues/318)) ([73c66ff](https://github.com/szpaczyna/rpi-k3s/commit/73c66ffebcefae5fa764b8b582a11dafd70259e5))
* **deps:** update dependency ansible-core to v2.22.0 [minor] ([#304](https://github.com/szpaczyna/rpi-k3s/issues/304)) ([0b84cd2](https://github.com/szpaczyna/rpi-k3s/commit/0b84cd2630f3d998f4b29fbe3288780c4f025427))
* **deps:** update dependency ansible-lint to v26.11.0 [minor] ([#305](https://github.com/szpaczyna/rpi-k3s/issues/305)) ([aa03da1](https://github.com/szpaczyna/rpi-k3s/commit/aa03da160731e8b91f453569ea6a7a01b8538f5e))
* **deps:** update dependency community.sops to v2.5.1 [patch] ([#316](https://github.com/szpaczyna/rpi-k3s/issues/316)) ([af51c15](https://github.com/szpaczyna/rpi-k3s/commit/af51c15612873c0f837c3ac3fd84c1aeb940c77a))
* **deps:** update dependency helm to v4.3.2 [patch] ([#317](https://github.com/szpaczyna/rpi-k3s/issues/317)) ([eb48df6](https://github.com/szpaczyna/rpi-k3s/commit/eb48df634bcf293373279974a667e74d1f997ed3))
* **deps:** update dependency kubernetes-sigs/kind to v0.33.0 [minor] ([#298](https://github.com/szpaczyna/rpi-k3s/issues/298)) ([6104c71](https://github.com/szpaczyna/rpi-k3s/commit/6104c711aca24366ea7a1e045e2f4467527435ce))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.381.1 [minor] ([#276](https://github.com/szpaczyna/rpi-k3s/issues/276)) ([6a6794b](https://github.com/szpaczyna/rpi-k3s/commit/6a6794b07e66029b589077938354498cf28e69b4))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.395.1 [minor] ([#292](https://github.com/szpaczyna/rpi-k3s/issues/292)) ([a05a099](https://github.com/szpaczyna/rpi-k3s/commit/a05a09994a7c1f1bfd358a21560dac995aff9c0a))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.396.1 [minor] ([#299](https://github.com/szpaczyna/rpi-k3s/issues/299)) ([bf2e0b6](https://github.com/szpaczyna/rpi-k3s/commit/bf2e0b6d51099e97fb50e6f8eb11f78a464d1c4c))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.430.3 [minor] ([#306](https://github.com/szpaczyna/rpi-k3s/issues/306)) ([a4b76a0](https://github.com/szpaczyna/rpi-k3s/commit/a4b76a05e385bc8cd777ed203b4dbff0800a0558))
* **deps:** update helm release loki to v7.5.0 [minor] ([#277](https://github.com/szpaczyna/rpi-k3s/issues/277)) ([5bd27bb](https://github.com/szpaczyna/rpi-k3s/commit/5bd27bbb47e9b102d266a95be4f4291d0a347651))
* **deps:** update helm release metallb to v0.16.2 [patch] ([#301](https://github.com/szpaczyna/rpi-k3s/issues/301)) ([12b4279](https://github.com/szpaczyna/rpi-k3s/commit/12b4279ad09aa17a02191d7ac2a090c58e2114e7))
* **deps:** update helm release traefik to v42.1.3 [minor] ([#280](https://github.com/szpaczyna/rpi-k3s/issues/280)) ([3e0932e](https://github.com/szpaczyna/rpi-k3s/commit/3e0932e1fbe8f30bde925de7db9c6ac3e7b0215c))
* **deps:** update helm release traefik to v42.4.0 [minor] ([#307](https://github.com/szpaczyna/rpi-k3s/issues/307)) ([5b979e5](https://github.com/szpaczyna/rpi-k3s/commit/5b979e58639987a8c36921e06ef71a67fda19ae4))
* **deps:** update helm release x509-certificate-exporter to v4.2.4 [patch] ([#302](https://github.com/szpaczyna/rpi-k3s/issues/302)) ([7825492](https://github.com/szpaczyna/rpi-k3s/commit/78254929f01951d77699a7f8fae4e67fb322624c))
* **deps:** update helm/kind-action action to v1.15.2 [patch] ([#303](https://github.com/szpaczyna/rpi-k3s/issues/303)) ([b369f9e](https://github.com/szpaczyna/rpi-k3s/commit/b369f9e379c799f396a3d8d015937a2847ec7b90))
* **deps:** update lscr.io/linuxserver/mariadb docker tag to v11.8.9 [patch] ([#272](https://github.com/szpaczyna/rpi-k3s/issues/272)) ([5e34547](https://github.com/szpaczyna/rpi-k3s/commit/5e3454795ec1ff42c73ef395cd952b365090e962))
* **deps:** update nginx docker tag to v1.31.8 [patch] ([#273](https://github.com/szpaczyna/rpi-k3s/issues/273)) ([eab1f5d](https://github.com/szpaczyna/rpi-k3s/commit/eab1f5defba3ce27767f1d35342b2d3cf3bf24c8))
* **deps:** update nginxinc/nginx-unprivileged docker tag to v1.31 [minor] ([#278](https://github.com/szpaczyna/rpi-k3s/issues/278)) ([58aaf85](https://github.com/szpaczyna/rpi-k3s/commit/58aaf85ab807ebb31a004f179a1862fe6b4583fd))
* **deps:** update quay.io/brancz/kube-rbac-proxy docker tag to v0.23.1 [patch] ([#291](https://github.com/szpaczyna/rpi-k3s/issues/291)) ([d1b2c70](https://github.com/szpaczyna/rpi-k3s/commit/d1b2c700668abe59a2ac6c115439e5e018be778f))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.94.2 [patch] ([#274](https://github.com/szpaczyna/rpi-k3s/issues/274)) ([4dd00c3](https://github.com/szpaczyna/rpi-k3s/commit/4dd00c3fcba4a0f4a07ed27438d097bf538ac44e))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.95.2 [minor] ([#308](https://github.com/szpaczyna/rpi-k3s/issues/308)) ([e876bda](https://github.com/szpaczyna/rpi-k3s/commit/e876bdac5846aa81a1a8209bcd8567564db1a10c))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.15.1 [patch] ([#275](https://github.com/szpaczyna/rpi-k3s/issues/275)) ([8ef80d9](https://github.com/szpaczyna/rpi-k3s/commit/8ef80d9dec1e9413c393ef29f1fad8fdfe2b8f50))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.16.0 [minor] ([#309](https://github.com/szpaczyna/rpi-k3s/issues/309)) ([b3b833d](https://github.com/szpaczyna/rpi-k3s/commit/b3b833d4f5381ff5447d80cc6e07090c00cc3eec))
* **deps:** update rancher/system-upgrade-controller docker tag to v0.21.0 [minor] ([#310](https://github.com/szpaczyna/rpi-k3s/issues/310)) ([d0f6a0a](https://github.com/szpaczyna/rpi-k3s/commit/d0f6a0a76c82ba2e6eb746d888fd0decca37a57b))
* **helm:** unify deploy scripts, chart helpers, labels and CI stubs ([#279](https://github.com/szpaczyna/rpi-k3s/issues/279)) ([b9444e2](https://github.com/szpaczyna/rpi-k3s/commit/b9444e2163ffbdb2b1c824c66c03a70287fc9624))
* **release:** set bump-patch-for-minor-pre-major to false ([#290](https://github.com/szpaczyna/rpi-k3s/issues/290)) ([0beddd3](https://github.com/szpaczyna/rpi-k3s/commit/0beddd3317f48c83bdf773979a5fee9fb9f46274))
* remove unused package.json and package-lock.json ([4223b2f](https://github.com/szpaczyna/rpi-k3s/commit/4223b2fc45411887d990557c6aff71860b8a78ef))
* **scripts:** keep only deploy_template.sh and sops-check.sh ([#282](https://github.com/szpaczyna/rpi-k3s/issues/282)) ([8816a28](https://github.com/szpaczyna/rpi-k3s/commit/8816a2873d7b830d57aac24d9915416049848190))
* **traefik:** align external instance label with internal ([4efb313](https://github.com/szpaczyna/rpi-k3s/commit/4efb31321a41bd5dc0a1105c1673d65167a366da))
* updated python version to 3.14.10 ([d6400dc](https://github.com/szpaczyna/rpi-k3s/commit/d6400dce07906ba7e35c0eda620881e6f732820e))
* **whoops:** bump to 1.1.2 and add SECRET_KEY ([#295](https://github.com/szpaczyna/rpi-k3s/issues/295)) ([03cad8c](https://github.com/szpaczyna/rpi-k3s/commit/03cad8c0f2c483917e052945853691311ee1eac5))
* **whoops:** bump to 1.2.2 ([#296](https://github.com/szpaczyna/rpi-k3s/issues/296)) ([d1d7e61](https://github.com/szpaczyna/rpi-k3s/commit/d1d7e612257f4035c53d7cc23d4d712e7462abff))
* **whoops:** bump to v1.2.2 ([2743a7c](https://github.com/szpaczyna/rpi-k3s/commit/2743a7c94dc8dd0a3e0b2f09b2117ebaa755267d))


### CI/CD

* label kind nodes so worker-pinned charts can schedule ([#270](https://github.com/szpaczyna/rpi-k3s/issues/270)) ([617bac3](https://github.com/szpaczyna/rpi-k3s/commit/617bac36e5591161db157ef34a208d41c1729458))
* update GitHub Actions to latest versions ([#297](https://github.com/szpaczyna/rpi-k3s/issues/297)) ([4e66128](https://github.com/szpaczyna/rpi-k3s/commit/4e661285e4a9646d1d027fc32a96c0775116cd1d))


### Documentation

* fix stale references to removed unused/ directory ([72aa808](https://github.com/szpaczyna/rpi-k3s/commit/72aa80806de50ac4f03b8789d74ef43710501c52))
* **helm:** add missing chart READMEs, ignore graphify-out ([#267](https://github.com/szpaczyna/rpi-k3s/issues/267)) ([0db283b](https://github.com/szpaczyna/rpi-k3s/commit/0db283b185811abfe29e8e97594a0a2e4e98d9a2))
* refresh README chart list and repository structure ([#283](https://github.com/szpaczyna/rpi-k3s/issues/283)) ([74bfddf](https://github.com/szpaczyna/rpi-k3s/commit/74bfddf1190c0bb5cc03a492eecf78df55624534))
* updated copilot instructions ([7d9fd69](https://github.com/szpaczyna/rpi-k3s/commit/7d9fd69511bf2a09f99ac603ad0e8a6e9ad4a982))

## [0.6.8](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.7...v0.6.8) (2026-10-18)


### Features

* **ansible:** add fail2ban prometheus exporter role ([#229](https://github.com/szpaczyna/rpi-k3s/issues/229)) ([39cb220](https://github.com/szpaczyna/rpi-k3s/commit/39cb2200ed7223b8ef7b904de998626fa0344944))
* **ansible:** manage sshd config and fail2ban across host groups ([#228](https://github.com/szpaczyna/rpi-k3s/issues/228)) ([fadf20f](https://github.com/szpaczyna/rpi-k3s/commit/fadf20f78fa82e25b6fb1fd52c635a8b6fb40d46))
* **ansible:** rebuild provisioning for Ubuntu 26.04 + add gentoo/pihole/k3s roles ([#226](https://github.com/szpaczyna/rpi-k3s/issues/226)) ([e1a48d0](https://github.com/szpaczyna/rpi-k3s/commit/e1a48d01410dd2cdeaa9d8d163604552d83e4b62))
* **ansible:** zramctl completion ([88f1e86](https://github.com/szpaczyna/rpi-k3s/commit/88f1e864ce4d8a853eba6b584e57a47c11f7b39e))
* **longhorn:** upgrade to version 1.12.1 ([2260d1f](https://github.com/szpaczyna/rpi-k3s/commit/2260d1f5038bb2460bec20ce7a56b0a056061bec))
* **media-stack:** move media to media.home with a landing page ([#263](https://github.com/szpaczyna/rpi-k3s/issues/263)) ([961e601](https://github.com/szpaczyna/rpi-k3s/commit/961e601c06808319f7426d076245786e5254b1d4))
* move grafana, prometheus, longhorn, loki and pihole to *.home ([#264](https://github.com/szpaczyna/rpi-k3s/issues/264)) ([61c76b9](https://github.com/szpaczyna/rpi-k3s/commit/61c76b914cf05cfa8ba076dce383ba6700b341fd))
* **traefik:** add traefik-internal for the *.home LAN domain ([#262](https://github.com/szpaczyna/rpi-k3s/issues/262)) ([b04cbcb](https://github.com/szpaczyna/rpi-k3s/commit/b04cbcbd1fff3f531e04d8f211f1bca672756621))


### Bug Fixes

* **ansible:** drop unused collections and the removed yaml callback ([#259](https://github.com/szpaczyna/rpi-k3s/issues/259)) ([f8929b2](https://github.com/szpaczyna/rpi-k3s/commit/f8929b2bbd7d89a5e63809c3c87289a1144481b6))
* **ansible:** pin PyYAML for the inventory script ([#261](https://github.com/szpaczyna/rpi-k3s/issues/261)) ([b3f092e](https://github.com/szpaczyna/rpi-k3s/commit/b3f092e826cafe45091ed16b008f077432c1b1fd))
* **ansible:** run inventory_transform with the venv interpreter ([#260](https://github.com/szpaczyna/rpi-k3s/issues/260)) ([63718da](https://github.com/szpaczyna/rpi-k3s/commit/63718daf4556ad276083f8627c7a01e27c46905d))
* **ansible:** shrink initramfs so the boot payload fits twice ([#258](https://github.com/szpaczyna/rpi-k3s/issues/258)) ([03828e3](https://github.com/szpaczyna/rpi-k3s/commit/03828e3b37610595f8d7f8f3b93963b516b48232))
* disable loki/grafana analytics reporting ([738a107](https://github.com/szpaczyna/rpi-k3s/commit/738a10736de3a68bef57d6017c817ec4efc062ef))
* **gitea:** restore SSH access and repair mirror recovery script ([#227](https://github.com/szpaczyna/rpi-k3s/issues/227)) ([1d7153c](https://github.com/szpaczyna/rpi-k3s/commit/1d7153c7a4c89badaef35181eb61bc4f0fe088d1))
* make shellcheck happy ([24e85e3](https://github.com/szpaczyna/rpi-k3s/commit/24e85e319825e31098a53a7fabf057dce29074f9))
* **provisioning:** pyaml version ([0bc6767](https://github.com/szpaczyna/rpi-k3s/commit/0bc676777d38077359b23a15cb188ed3d9bfe434))
* **renovate:** stop requiring an in-repo renovate.json ([#224](https://github.com/szpaczyna/rpi-k3s/issues/224)) ([2b34bfa](https://github.com/szpaczyna/rpi-k3s/commit/2b34bfaa98838cb87774731613f32eb8c71da5fb))
* **renovate:** stop treating this repo as disabled after onboarding PR close ([#231](https://github.com/szpaczyna/rpi-k3s/issues/231)) ([b17e81f](https://github.com/szpaczyna/rpi-k3s/commit/b17e81fc15bc960de5361adeb87e3dbafec7365c))
* **traefik:** enable safeNaming for the CRD provider ([a541272](https://github.com/szpaczyna/rpi-k3s/commit/a5412726dc9c18a87cb74c8392ad524d220eee9a))


### Miscellaneous

* **deps:** update actions/checkout action to v7 [major] ([#240](https://github.com/szpaczyna/rpi-k3s/issues/240)) ([2180c35](https://github.com/szpaczyna/rpi-k3s/commit/2180c35bd09f9c86dbf34dc3b37dbe7406a4bbe2))
* **deps:** update curlimages/curl docker tag to v8.23.0 [minor] ([#254](https://github.com/szpaczyna/rpi-k3s/issues/254)) ([977a9ef](https://github.com/szpaczyna/rpi-k3s/commit/977a9ef66e6855240b7a94c44111cc8c70b0f089))
* **deps:** update dependency ansible-lint to v26.10.1 [minor] ([#232](https://github.com/szpaczyna/rpi-k3s/issues/232)) ([bc16a17](https://github.com/szpaczyna/rpi-k3s/commit/bc16a17a44a05ec710e75d4f37621fdee8fa6762))
* **deps:** update dependency ansible.posix to v2 [major] ([#241](https://github.com/szpaczyna/rpi-k3s/issues/241)) ([65862f3](https://github.com/szpaczyna/rpi-k3s/commit/65862f3652428c851fee35624f8a465181ef22b1))
* **deps:** update dependency community.general to v13 [major] ([#243](https://github.com/szpaczyna/rpi-k3s/issues/243)) ([c29dbde](https://github.com/szpaczyna/rpi-k3s/commit/c29dbde9ea84050c0e295050d2f7859de2efa3ed))
* **deps:** update dependency community.sops to v2 [major] ([#244](https://github.com/szpaczyna/rpi-k3s/issues/244)) ([16bf50c](https://github.com/szpaczyna/rpi-k3s/commit/16bf50c0070c157016ea220079c7f5267efb53d9))
* **deps:** update dependency kubernetes to v37 [major] ([#246](https://github.com/szpaczyna/rpi-k3s/issues/246)) ([48d95a7](https://github.com/szpaczyna/rpi-k3s/commit/48d95a75eebd5ef8ffc825505a9b51d25edce754))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.366.3 [minor] ([#235](https://github.com/szpaczyna/rpi-k3s/issues/235)) ([e68a18d](https://github.com/szpaczyna/rpi-k3s/commit/e68a18d52715562613d6295af9743960baef2e5c))
* **deps:** update helm release loki to v7 [major] ([#256](https://github.com/szpaczyna/rpi-k3s/issues/256)) ([ed500b6](https://github.com/szpaczyna/rpi-k3s/commit/ed500b686dbad1af840ebc777a728563e37fe993))
* **deps:** update helm release prometheus to v29.37.0 [minor] ([#255](https://github.com/szpaczyna/rpi-k3s/issues/255)) ([ed5d8b8](https://github.com/szpaczyna/rpi-k3s/commit/ed5d8b86f5a803aea83f8e093e87f7bc196d071e))
* **deps:** update helm release traefik to v41.7.1 [minor] ([#237](https://github.com/szpaczyna/rpi-k3s/issues/237)) ([332b62a](https://github.com/szpaczyna/rpi-k3s/commit/332b62af7f91fed0bca20bb42e54373ce0f062ea))
* **deps:** update helm release traefik to v42 [major] ([#257](https://github.com/szpaczyna/rpi-k3s/issues/257)) ([10cd2bb](https://github.com/szpaczyna/rpi-k3s/commit/10cd2bb1c9768708200972d6db8ce07bf8a1252e))
* **deps:** update influxdb docker tag to v1.13.1 [minor] ([#238](https://github.com/szpaczyna/rpi-k3s/issues/238)) ([158165e](https://github.com/szpaczyna/rpi-k3s/commit/158165e0923bd3f92654a73a18f43cbbe6e32c53))
* **deps:** update nextcloud docker tag to v35 [major] ([#252](https://github.com/szpaczyna/rpi-k3s/issues/252)) ([aa7844d](https://github.com/szpaczyna/rpi-k3s/commit/aa7844dc4f27a90076dbeccf79ff953e7cc14b9a))
* **deps:** update nginx docker tag to v1.31.7 [patch] ([#253](https://github.com/szpaczyna/rpi-k3s/issues/253)) ([eeda581](https://github.com/szpaczyna/rpi-k3s/commit/eeda581b4eaba9b0f15bf019aca0c20043c41584))


### Documentation

* **authelia:** cut the README back to what an operator needs ([3b769c8](https://github.com/szpaczyna/rpi-k3s/commit/3b769c8588324e1a227ac2f4ae09a9315e97a37a))
* drop debugging transcripts from the *.home chart READMEs ([#265](https://github.com/szpaczyna/rpi-k3s/issues/265)) ([a36ed1d](https://github.com/szpaczyna/rpi-k3s/commit/a36ed1d444ece18f47e41e53273127f53e9f8dbb))
* record that Authelia now guards whoops.shpaq.org only ([47e9d53](https://github.com/szpaczyna/rpi-k3s/commit/47e9d53e6681db9feb59a043276784ad76292c45))


### Refactoring

* drop dead config left by the *.home migration ([fd4e273](https://github.com/szpaczyna/rpi-k3s/commit/fd4e27384d91e4003bd37e581310c65d9992ddbe))
* **k3s:** manage cluster from config.yaml and keep workloads off the control plane ([#230](https://github.com/szpaczyna/rpi-k3s/issues/230)) ([a443d86](https://github.com/szpaczyna/rpi-k3s/commit/a443d860a66ad222d9267c6aee7375c63a1feec5))

## [0.6.7](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.6...v0.6.7) (2026-10-05)


### Features

* handoff to gitignore ([1b3a25a](https://github.com/szpaczyna/rpi-k3s/commit/1b3a25aad698c769662469fd7a2a1e017a15b576))
* **makefile:** add per-component and make all deploy targets ([#214](https://github.com/szpaczyna/rpi-k3s/issues/214)) ([da0cba3](https://github.com/szpaczyna/rpi-k3s/commit/da0cba34aaee9c66a9f68b0688969797cd133a60))
* **renovate:** tag PR titles with update type ([#213](https://github.com/szpaczyna/rpi-k3s/issues/213)) ([2565a20](https://github.com/szpaczyna/rpi-k3s/commit/2565a206ee08b14a4a72078c685d2847288726d9))


### Bug Fixes

* **authelia:** pin image to 4.39.24 to match chart 0.11.22 ([#218](https://github.com/szpaczyna/rpi-k3s/issues/218)) ([d487b83](https://github.com/szpaczyna/rpi-k3s/commit/d487b835fbe78cd2069ea783cf8c1f55c8741ff8))
* **cluster:** raise CPU limits where the week of data hit the quota ([#167](https://github.com/szpaczyna/rpi-k3s/issues/167)) ([33ba6ac](https://github.com/szpaczyna/rpi-k3s/commit/33ba6acc0f317173aad9058c4b4f46eef30826a4))
* **cluster:** size pod memory limits from Prometheus data and move workloads to workers ([#165](https://github.com/szpaczyna/rpi-k3s/issues/165)) ([ad9ac92](https://github.com/szpaczyna/rpi-k3s/commit/ad9ac922aa0af64319b5ce101e3b87867b7361dd))
* **gitea:** add CAP_FOWNER to unblock the v28 image's startup chmod ([#222](https://github.com/szpaczyna/rpi-k3s/issues/222)) ([3d3f4cd](https://github.com/szpaczyna/rpi-k3s/commit/3d3f4cd6bcdfa2363d9a68adba2d92383f487c0f))
* **gitea:** stop forcing admin password change after every deploy ([#220](https://github.com/szpaczyna/rpi-k3s/issues/220)) ([96eba3d](https://github.com/szpaczyna/rpi-k3s/commit/96eba3d59c0e0122037e498b8f4db7f10e8e9d12))
* **grafana:** drop persistence.volumeName that blocks chart upgrades ([#217](https://github.com/szpaczyna/rpi-k3s/issues/217)) ([ecb81eb](https://github.com/szpaczyna/rpi-k3s/commit/ecb81eb1b4a7dcb350549ba5689270645edf23e4))
* **longhorn:** set resources for system-managed CSI components ([#166](https://github.com/szpaczyna/rpi-k3s/issues/166)) ([4c1a332](https://github.com/szpaczyna/rpi-k3s/commit/4c1a33210e92d8136ff246bd163a06c357330ef1))
* **media-stack:** drop hardcoded media namespace from templates ([#212](https://github.com/szpaczyna/rpi-k3s/issues/212)) ([b2a03e8](https://github.com/szpaczyna/rpi-k3s/commit/b2a03e841bccc48607e094a697413ffbddc5e300))
* **postgres-backup:** create per-db backup directory if missing ([#221](https://github.com/szpaczyna/rpi-k3s/issues/221)) ([e449370](https://github.com/szpaczyna/rpi-k3s/commit/e449370375c841cc6259a34a8007187f24d6494e))
* **renovate:** add custom managers for helm/*/deploy chart versions ([#210](https://github.com/szpaczyna/rpi-k3s/issues/210)) ([d8284a8](https://github.com/szpaczyna/rpi-k3s/commit/d8284a869828a59512ae6066e46ca75ce75bc929))
* **system:** align auditd rules and sysctl with arm64 node state ([#163](https://github.com/szpaczyna/rpi-k3s/issues/163)) ([c898a67](https://github.com/szpaczyna/rpi-k3s/commit/c898a675f6a19ea48a84bcbb7161276befdfa7ac))
* **system:** split sysctl by role and drop dead kernel 7.0 keys ([#164](https://github.com/szpaczyna/rpi-k3s/issues/164)) ([d1ea354](https://github.com/szpaczyna/rpi-k3s/commit/d1ea354c644413e6bf36037210ee2bc6fa9a2ab5))
* **varia:** use autoscaling/v2 metrics in the coredns HPA ([#168](https://github.com/szpaczyna/rpi-k3s/issues/168)) ([a4dc7f0](https://github.com/szpaczyna/rpi-k3s/commit/a4dc7f0b42fa40cf7f6be2d886f8b6f6048f723f))


### Miscellaneous

* **deps:** update alpine/kubectl docker tag to v1.37.1 ([#162](https://github.com/szpaczyna/rpi-k3s/issues/162)) ([6f52a3c](https://github.com/szpaczyna/rpi-k3s/commit/6f52a3cc08f6cdcf2426fb0a9c58a2724d662108))
* **deps:** update brancz/kube-rbac-proxy docker tag to v0.23.0 ([#170](https://github.com/szpaczyna/rpi-k3s/issues/170)) ([8462434](https://github.com/szpaczyna/rpi-k3s/commit/846243456234a0f3912307f0e653ed446201698c))
* **deps:** update curlimages/curl docker tag to v8.22.0 ([#172](https://github.com/szpaczyna/rpi-k3s/issues/172)) ([fc32d15](https://github.com/szpaczyna/rpi-k3s/commit/fc32d15a46eff3b901ee4e33addf6ce66691dc50))
* **deps:** update ghcr.io/renovatebot/charts/renovate docker tag to v46.337.0 ([#173](https://github.com/szpaczyna/rpi-k3s/issues/173)) ([7fea3a6](https://github.com/szpaczyna/rpi-k3s/commit/7fea3a6ec9fe9850e422c702629010456dc6c649))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v3.5.0 ([#175](https://github.com/szpaczyna/rpi-k3s/issues/175)) ([9791575](https://github.com/szpaczyna/rpi-k3s/commit/9791575d47e8aa0ed3c0e1de1e49f90cb96b07d4))
* **deps:** update grafana/grafana docker tag to v10.4.19-security-01 ([#169](https://github.com/szpaczyna/rpi-k3s/issues/169)) ([640334a](https://github.com/szpaczyna/rpi-k3s/commit/640334a448cb7e0908030c7f1a0f7e7aa9af32ea))
* **deps:** update helm release authelia to v0.11.22 ([#174](https://github.com/szpaczyna/rpi-k3s/issues/174)) ([ba88b04](https://github.com/szpaczyna/rpi-k3s/commit/ba88b04c7215e2729f0489185a0debae0632a81b))
* **deps:** update helm release fluent-bit to v0.58.3 ([#176](https://github.com/szpaczyna/rpi-k3s/issues/176)) ([f1dc2a0](https://github.com/szpaczyna/rpi-k3s/commit/f1dc2a0a4ebccb333dccfa47e8cb9a78c2743480))
* **deps:** update helm release grafana to v10.5.15 ([#177](https://github.com/szpaczyna/rpi-k3s/issues/177)) ([c8f874f](https://github.com/szpaczyna/rpi-k3s/commit/c8f874f180b3671c80091b28dd4c1e27e75ceab8))
* **deps:** update helm release loki to v6.55.0 ([#178](https://github.com/szpaczyna/rpi-k3s/issues/178)) ([81ee578](https://github.com/szpaczyna/rpi-k3s/commit/81ee57892fca9649f8b617a784ea9af6f0ab2195))
* **deps:** update helm release prometheus to v29.35.0 ([#179](https://github.com/szpaczyna/rpi-k3s/issues/179)) ([195aa19](https://github.com/szpaczyna/rpi-k3s/commit/195aa197e28f87cee39385db7fa4d51c61ac9023))
* **deps:** update helm release traefik to v41.6.1 ([#180](https://github.com/szpaczyna/rpi-k3s/issues/180)) ([6b81620](https://github.com/szpaczyna/rpi-k3s/commit/6b8162060802454299896bd202c2bcbe416c8bdf))
* **deps:** update lscr.io/linuxserver/bazarr docker tag to v1.6.2 ([#182](https://github.com/szpaczyna/rpi-k3s/issues/182)) ([1c6f401](https://github.com/szpaczyna/rpi-k3s/commit/1c6f4013316d7665789b818ff32ff0c113e4c191))
* **deps:** update lscr.io/linuxserver/mariadb docker tag to v11.8.8 ([#183](https://github.com/szpaczyna/rpi-k3s/issues/183)) ([15528dc](https://github.com/szpaczyna/rpi-k3s/commit/15528dc5494036d44b9289d11588bd28787430a4))
* **deps:** update lscr.io/linuxserver/prowlarr docker tag to v2.6.5 ([#184](https://github.com/szpaczyna/rpi-k3s/issues/184)) ([0d787d1](https://github.com/szpaczyna/rpi-k3s/commit/0d787d177767ef48eff5820c35d720ffe5599186))
* **deps:** update lscr.io/linuxserver/radarr docker tag to v6.4.4 ([#185](https://github.com/szpaczyna/rpi-k3s/issues/185)) ([acb1c23](https://github.com/szpaczyna/rpi-k3s/commit/acb1c2337d3177046659484499373c6aa1c7a212))
* **deps:** update lscr.io/linuxserver/transmission docker tag to v4.1.3 ([#186](https://github.com/szpaczyna/rpi-k3s/issues/186)) ([fb913c3](https://github.com/szpaczyna/rpi-k3s/commit/fb913c350c85189d9bdc2e8354a027a2a5be88ee))
* **deps:** update quay.io/brancz/kube-rbac-proxy docker tag to v0.23.0 ([#187](https://github.com/szpaczyna/rpi-k3s/issues/187)) ([321d73b](https://github.com/szpaczyna/rpi-k3s/commit/321d73b715b4369f10872ea9f112ba59ce8c1f3e))
* **deps:** update quay.io/frrouting/frr docker tag to v10 ([#194](https://github.com/szpaczyna/rpi-k3s/issues/194)) ([0221a24](https://github.com/szpaczyna/rpi-k3s/commit/0221a24b08668d2ca6db72e441a3f4a3b91b551d))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.94.1 ([#188](https://github.com/szpaczyna/rpi-k3s/issues/188)) ([7f766e2](https://github.com/szpaczyna/rpi-k3s/commit/7f766e2af36bf93d14893365de0a95129438399f))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.15.0 ([#189](https://github.com/szpaczyna/rpi-k3s/issues/189)) ([8f461c0](https://github.com/szpaczyna/rpi-k3s/commit/8f461c081ead85938f33a4c3c0e4f70a77cdf757))
* **deps:** update redis docker tag to v8 ([#195](https://github.com/szpaczyna/rpi-k3s/issues/195)) ([197efcd](https://github.com/szpaczyna/rpi-k3s/commit/197efcd5396c6ce3fb50c455bfa9813ecd018446))
* **deps:** update vaultwarden/server docker tag to v1.37.3 ([#161](https://github.com/szpaczyna/rpi-k3s/issues/161)) ([01e8b8c](https://github.com/szpaczyna/rpi-k3s/commit/01e8b8ceaa82b237228ddd6f659657c4e276b502))
* **deps:** updated cluster to 1.37 ([297ad45](https://github.com/szpaczyna/rpi-k3s/commit/297ad456a7f00ada75cf5bd0527b5e3386e9091c))


### CI/CD

* **chart-testing:** auto-create namespaces referenced by rendered charts ([#211](https://github.com/szpaczyna/rpi-k3s/issues/211)) ([1df76b8](https://github.com/szpaczyna/rpi-k3s/commit/1df76b87e626cad697396d60e5d821e0d3323d32))
* **chart-testing:** fake a longhorn StorageClass in the kind cluster ([#215](https://github.com/szpaczyna/rpi-k3s/issues/215)) ([633d5ec](https://github.com/szpaczyna/rpi-k3s/commit/633d5ec00a4076bfd97fe3737deb697966d75f29))
* **chart-testing:** skip ACME certificate issuance in kind ([#216](https://github.com/szpaczyna/rpi-k3s/issues/216)) ([3955935](https://github.com/szpaczyna/rpi-k3s/commit/3955935461c8966d893a73cdc633195a7afd5df4))
* **kubeconform:** lint encrypted-secret charts via placeholder values ([#209](https://github.com/szpaczyna/rpi-k3s/issues/209)) ([b53bb0e](https://github.com/szpaczyna/rpi-k3s/commit/b53bb0e4e7f7a0e9700340ec5470d27decefda9b))


### Documentation

* dedupe merge-commit entries in CHANGELOG for 0.6.5 and 0.6.6 ([bac7dc4](https://github.com/szpaczyna/rpi-k3s/commit/bac7dc413c0f8c258c03a5405ea7bc5f2a4813e2))
* sync GH Pages index with README workloads list ([f156d86](https://github.com/szpaczyna/rpi-k3s/commit/f156d867d2710c0be958f37737c87bd6623ea01d))


### Refactoring

* **cluster:** move renovate, SUC and Gateway API into Helm, drop core/ ([#171](https://github.com/szpaczyna/rpi-k3s/issues/171)) ([20f7f02](https://github.com/szpaczyna/rpi-k3s/commit/20f7f02ae7f063a8efedf009785aa7d12c405fa7))

## [0.6.6](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.5...v0.6.6) (2026-09-29)


### Miscellaneous

* **deps:** update alpine docker tag to v3.24.2 ([f5c56ce](https://github.com/szpaczyna/rpi-k3s/commit/f5c56ce3dd3b88c2f3d0df5a3802795ab2e96e84))
* **deps:** update ghcr.io/authelia/authelia docker tag to v4.39.25 ([2182bab](https://github.com/szpaczyna/rpi-k3s/commit/2182bab23a42cb4b8063f1e950542a19562fc675))
* **deps:** update ghcr.io/authelia/authelia docker tag to v4.39.28 ([603644f](https://github.com/szpaczyna/rpi-k3s/commit/603644ff1f5d1c409bb10e95c497649311515be8))
* **deps:** update gitea/gitea docker tag to v1.27.3 ([72403a5](https://github.com/szpaczyna/rpi-k3s/commit/72403a569ceb108f2107429712df8b62bbab54f9))
* **deps:** update kanboard/kanboard docker tag to v1.2.54 ([fad0f94](https://github.com/szpaczyna/rpi-k3s/commit/fad0f9418cc7cdf640ccab0cb7d55185ec14340f))
* **deps:** update lscr.io/linuxserver/sonarr docker tag to v4.0.20 ([fb75786](https://github.com/szpaczyna/rpi-k3s/commit/fb75786ff1204f0baf036bc52db01fa0af079d25))
* **deps:** update nginx docker tag to v1.31.5 ([99cc7ab](https://github.com/szpaczyna/rpi-k3s/commit/99cc7ab73332879692c781e5ec28f296980ab6b3))
* **deps:** update nginx docker tag to v1.31.6 ([dda36fa](https://github.com/szpaczyna/rpi-k3s/commit/dda36fa49ed92f899697edd5fe570f645e78adb1))


### CI/CD

* create traefik namespace in chart-testing job ([700129e](https://github.com/szpaczyna/rpi-k3s/commit/700129e0c50748b67acb382f58bda4ef08d8e63e))
* install cert-manager CRDs before chart tests ([38aa07e](https://github.com/szpaczyna/rpi-k3s/commit/38aa07ec130344d7555e5fb03c8fed749453ab63))

## [0.6.5](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.4...v0.6.5) (2026-08-28)


### Features

* added default www backend ([9317aba](https://github.com/szpaczyna/rpi-k3s/commit/9317abad72f729c3a9824152c6fa1ff7b333ee48))
* make linter happy, moved kubectl images from bitnami to alpine ([44ca39a](https://github.com/szpaczyna/rpi-k3s/commit/44ca39a697bffdec1f078d16a5fabd10debf356e))
* secrets reorganization, yamllint update ([3000bf0](https://github.com/szpaczyna/rpi-k3s/commit/3000bf037b751a367a9f9a02a380226dd49c1d1b))
* speedtest helm chart, removed influxdb ([fdb7efa](https://github.com/szpaczyna/rpi-k3s/commit/fdb7efac2724730b51ef40ad47b5b35196b12247))
* upgraded k3s to 1.36 ([0552553](https://github.com/szpaczyna/rpi-k3s/commit/05525539085f253d65cdded532dc5093ef14658f))


### Bug Fixes

* authelia configuration fix ([836ca0e](https://github.com/szpaczyna/rpi-k3s/commit/836ca0e3dad33383ebb4f75015b99ed43219a4be))
* Certificates issues, rewritten ([7b9ea19](https://github.com/szpaczyna/rpi-k3s/commit/7b9ea191f7ce6b5fca5b30179a605574563c7a10))
* nodeSelector for upgrade ([4b35f13](https://github.com/szpaczyna/rpi-k3s/commit/4b35f13cbe683d4fd60158b4d87d12ac88be2b42))
* reorganization along with readmes ([5d8e42e](https://github.com/szpaczyna/rpi-k3s/commit/5d8e42e9faf388f3f379bf8a52ce7f17e9c6ac5c))
* updated linter ([7336f82](https://github.com/szpaczyna/rpi-k3s/commit/7336f82371baf3d408bdde0557a505a22321d660))


### Miscellaneous

* **deps:** update busybox docker tag ([26550eb](https://github.com/szpaczyna/rpi-k3s/commit/26550ebba381b01244dedcc26b8d9a9b1745849e))
* **deps:** update gitea/gitea docker tag to v1.27.2 ([f8bd4b4](https://github.com/szpaczyna/rpi-k3s/commit/f8bd4b4199113aa20b8c623fc70bd31e7c64fcbb))
* **deps:** update lscr.io/linuxserver/calibre-web docker tag to v0.6.27 ([2d1542c](https://github.com/szpaczyna/rpi-k3s/commit/2d1542c6a742877986f02e4c7f0c9fc379dcc994))
* **deps:** update nginx docker tag to v1.31.4 ([7282117](https://github.com/szpaczyna/rpi-k3s/commit/72821173f4b6a99fa1fae81c0e1cc5029912d134))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.93.1 ([629e4e8](https://github.com/szpaczyna/rpi-k3s/commit/629e4e808b6e12fee9ba3c83c76f6b047d814c61))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.14.0 ([525f7c8](https://github.com/szpaczyna/rpi-k3s/commit/525f7c8077dbe280d432b6dee4bfbdea402e928b))
* **deps:** update rancher/local-path-provisioner docker tag to v0.0.37 ([7aee1d0](https://github.com/szpaczyna/rpi-k3s/commit/7aee1d023f243876f59d4505bf78b6e674e22de8))
* **deps:** update rancher/mirrored-coredns-coredns docker tag to v1.14.7 ([8f49ee2](https://github.com/szpaczyna/rpi-k3s/commit/8f49ee28bd85247bfec581bfeed3b0c2eb619a9f))
* **deps:** update redis docker tag to v7.4.11 ([8d8dd57](https://github.com/szpaczyna/rpi-k3s/commit/8d8dd578ec0d034a62f67f8485402d3b4598e1b3))
* **deps:** update vaultwarden/server docker tag to v1.37.2 ([d4fa093](https://github.com/szpaczyna/rpi-k3s/commit/d4fa093d24827c52298b234998bd68e57f112c93))


### Documentation

* readme updates ([824b730](https://github.com/szpaczyna/rpi-k3s/commit/824b730201f8e54572e232765cdcf31920b911f0))

## [0.6.4](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.3...v0.6.4) (2026-08-20)


### Features

* added minichart with middlewares ([0d9ccc3](https://github.com/szpaczyna/rpi-k3s/commit/0d9ccc34a1565084103bb70b61b3ce2b3a4581e7))
* additional log entry for geoblock, new chain ([c0fa548](https://github.com/szpaczyna/rpi-k3s/commit/c0fa548d0a8fea8c21aee65fec21db4a98e22e6c))
* adjustements for new traefik configuration ([10f2f93](https://github.com/szpaczyna/rpi-k3s/commit/10f2f930d963e3fd2eb80e53fa564ed935e60871))
* cert manager bump and small changes ([d7a51d2](https://github.com/szpaczyna/rpi-k3s/commit/d7a51d256e1f3a400e0e31bc790fd0a0127c9af6))
* cert-manager update due to traefik changes ([9627b3b](https://github.com/szpaczyna/rpi-k3s/commit/9627b3bdf1a765745c6acb49f55ec8a20f2d1dfa))
* deleted gentoo raw manifests ([23c8927](https://github.com/szpaczyna/rpi-k3s/commit/23c8927a5e40ab365f45ad1195b68665b8996ec4))
* disable geoblocking on main page ([d57dcc3](https://github.com/szpaczyna/rpi-k3s/commit/d57dcc3852ed037fd0d6c4b966e35a5bef45a333))
* gentoo distcc simple helm chart ([c73ea24](https://github.com/szpaczyna/rpi-k3s/commit/c73ea24c97d35ed60e914e7be26fc06dd0cff32b))
* loki with maxmind geoip ([d556101](https://github.com/szpaczyna/rpi-k3s/commit/d556101ed5df7e571be694cad1a25023659bf63d))
* move app to sso ([7279d35](https://github.com/szpaczyna/rpi-k3s/commit/7279d35b0808d7840dcc67e15a1e291ba27cae63))
* pihole moved to simple helm chart ([9afb396](https://github.com/szpaczyna/rpi-k3s/commit/9afb3960db702f22e4a0c54733e89251aa426864))
* postgres exporter version bump and reconfiguration ([53c55e8](https://github.com/szpaczyna/rpi-k3s/commit/53c55e8f6bc3bed3a157f05e15c7d02fdc0092c7))
* sso/authelia deployment ([90f6149](https://github.com/szpaczyna/rpi-k3s/commit/90f614979c741334f7e9dff3a061d909abaceec5))
* traefik changes ([2afa791](https://github.com/szpaczyna/rpi-k3s/commit/2afa791a5b5fc6420195c9b95a645f0d6ef86a13))
* traefik logging expanded ([2b73318](https://github.com/szpaczyna/rpi-k3s/commit/2b733187e603bef2e8bab5906a90b3176cfd2cac))
* traefik security related plugins ([a010325](https://github.com/szpaczyna/rpi-k3s/commit/a010325ee7c58da5d98fd0ecf6fcbe780834801b))
* traefik version bump, changes in logs and media middleware ([c54d229](https://github.com/szpaczyna/rpi-k3s/commit/c54d2293084ec3db08e79b4277ee0741dd8339e1))


### Bug Fixes

* added gateway crds to chart testing ([840ec2a](https://github.com/szpaczyna/rpi-k3s/commit/840ec2aa125e2d52e094d2fc2c867600606edaf5))

## [0.6.3](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.2...v0.6.3) (2026-08-04)


### Features

* addressed security concerns in gitea and booklore | disable ([be09198](https://github.com/szpaczyna/rpi-k3s/commit/be09198f7a96b7f177d8916a9ed6c379ea49c346))
* adjust longhorn for traefik ([eb00170](https://github.com/szpaczyna/rpi-k3s/commit/eb0017011059c9c5923d2f171033885cc5478373))
* adjust nextcloud for traefik ([733c004](https://github.com/szpaczyna/rpi-k3s/commit/733c0042589152bc25c30e6d0a86df56367cbc0a))
* adjust prometheus for traefik ([d446f51](https://github.com/szpaczyna/rpi-k3s/commit/d446f5186beb6b53ac50e427c2dbc9b06b9711ed))
* cert-manager configuration update for traefik ([021b614](https://github.com/szpaczyna/rpi-k3s/commit/021b614be4c092932dfeb8f2911815151a8bc429))
* gateway-api CRDs ([7abc28f](https://github.com/szpaczyna/rpi-k3s/commit/7abc28f36417567ea9b6c510916d7a1816288fe2))
* move bitwarden to traefik ([91fa375](https://github.com/szpaczyna/rpi-k3s/commit/91fa375197d09e04417ef9e45d5f863652e57d84))
* move default website to traefik ([ac8e6c9](https://github.com/szpaczyna/rpi-k3s/commit/ac8e6c9d973232b2f43e54c4a8543af1cce38355))
* move media-stack to traefik ([694bcec](https://github.com/szpaczyna/rpi-k3s/commit/694bcecbeaa6d2df63a98ef2dd498813a7bc23dc))
* move pihole to traefik ([77da84b](https://github.com/szpaczyna/rpi-k3s/commit/77da84b2ee7a85a7299b1a2e66226f70eceef70d))
* move whoops to traefik ([b2936f3](https://github.com/szpaczyna/rpi-k3s/commit/b2936f3444e111a19d0ca243372b8e455c6b6965))
* moved booklore to traefik ([21c757e](https://github.com/szpaczyna/rpi-k3s/commit/21c757ea2421492f6787e571e8bf1ef14df5b3a3))
* moved gitea to traefik ([b51f7be](https://github.com/szpaczyna/rpi-k3s/commit/b51f7bedf8eb4265aa94127fea02b422e36f5f23))
* moved grafana to traefik ([7f1e923](https://github.com/szpaczyna/rpi-k3s/commit/7f1e923f995baa73e70c72d7beddf0d3445be6e0))
* moved kanboard to traefik ([8e8f547](https://github.com/szpaczyna/rpi-k3s/commit/8e8f5474848516a2596635523eff418a7ff00546))
* removed velero ([2dc3ff0](https://github.com/szpaczyna/rpi-k3s/commit/2dc3ff0596bd00dbab1b651c1acf091b2873575e))
* traefik replacement for ingress nginx ([567ce3a](https://github.com/szpaczyna/rpi-k3s/commit/567ce3a7cf973fa3cca9d140a29197ae7d606949))


### Bug Fixes

* removed stale ingressClass ([225567b](https://github.com/szpaczyna/rpi-k3s/commit/225567b9e808a5d62e56ac7a220318eaeb0757a7))


### Documentation

* documentation update ([10c3f92](https://github.com/szpaczyna/rpi-k3s/commit/10c3f92e7dcc93dd5791062c78ef5f9b57760663))

## [0.6.2](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.1...v0.6.2) (2026-07-31)


### Features

* metallb metrics in prom ([8bc8ea5](https://github.com/szpaczyna/rpi-k3s/commit/8bc8ea526f51015785cd36755bc2cd946c2441b4))
* migrated postgresql from bitnami chart to groundhog2k chart ([432398a](https://github.com/szpaczyna/rpi-k3s/commit/432398a456bc22bd4535df401aea7f3310a4db35))


### Miscellaneous

* **deps:** update lscr.io/linuxserver/sonarr docker tag to v4.0.19 ([b61493b](https://github.com/szpaczyna/rpi-k3s/commit/b61493bde054cddbf007e1b3a232acbb5f01078e))
* **deps:** update quay.io/frrouting/frr docker tag to v9.1.3 ([9c46626](https://github.com/szpaczyna/rpi-k3s/commit/9c46626e733e847700e13d6237fba8ab62daeaeb))


### Documentation

* readme ([232fc5b](https://github.com/szpaczyna/rpi-k3s/commit/232fc5bd9eeff01e7fe6290116e5882afbd7f638))

## [0.6.1](https://github.com/szpaczyna/rpi-k3s/compare/v0.6.0...v0.6.1) (2026-07-30)


### Bug Fixes

* adjust renovate config for wider check ([d2aad28](https://github.com/szpaczyna/rpi-k3s/commit/d2aad28829df2991d6d43afbb28462e941959056))
* adjust renovate config for wider check ([332b415](https://github.com/szpaczyna/rpi-k3s/commit/332b41563179fc13944b1d659e070bbb7d79960f))
* bitwarden version bump ([1a79c91](https://github.com/szpaczyna/rpi-k3s/commit/1a79c9141ad19623d8252915a919b0bafe8ddd2c))
* configure release-please and renovate for automatic dependency releases ([7b0e5a1](https://github.com/szpaczyna/rpi-k3s/commit/7b0e5a13be33d0b20e591220885b622ec484647b))
* configure release-please and renovate for automatic dependency releases ([7f189c2](https://github.com/szpaczyna/rpi-k3s/commit/7f189c223c5195cec1a17eb87d0a44176196d28d))
* make version checker finally work ([5c8792d](https://github.com/szpaczyna/rpi-k3s/commit/5c8792dd2975b2864d5e707aa0fbb9ebc8268ea0))
* more renovate related work ([3820e01](https://github.com/szpaczyna/rpi-k3s/commit/3820e01e5d68fad2a0cb39dd57eb5218a7f841d0))
* more renovate related work ([465dc67](https://github.com/szpaczyna/rpi-k3s/commit/465dc670cd30411ed1cd690085376e5fc06027af))
* removed comment with tag ([87d0d64](https://github.com/szpaczyna/rpi-k3s/commit/87d0d64a82e71220a78142e8ff952c96499df6db))


### Miscellaneous

* **deps:** update ghcr.io/unpoller/unpoller docker tag to v3.3.3 ([00af972](https://github.com/szpaczyna/rpi-k3s/commit/00af9725fa8ee769ccbc298dc6cdd2df58d3189c))
* **deps:** update ghcr.io/unpoller/unpoller docker tag to v3.3.3 ([fb4b4e6](https://github.com/szpaczyna/rpi-k3s/commit/fb4b4e6d47e5af08567eef269c5af4f6ba8f2102))
* **deps:** update gitea/gitea docker tag to v1.27.0 ([2403016](https://github.com/szpaczyna/rpi-k3s/commit/24030164f66be3be6af2429b21569dd69e3ad9ec))
* **deps:** update nginx docker tag to v1.31.3 ([3e22a49](https://github.com/szpaczyna/rpi-k3s/commit/3e22a49b0395c0e638bac61e9e9c937595f37c67))
* **deps:** update quay.io/brancz/kube-rbac-proxy docker tag to v0.22.1 ([9b19f4c](https://github.com/szpaczyna/rpi-k3s/commit/9b19f4c9ff98323224862fb909cd68f4e91d1ab9))
* **deps:** update quay.io/jetstack/version-checker docker tag to v0.11.0 ([17cf935](https://github.com/szpaczyna/rpi-k3s/commit/17cf935aa3d706604b57f0a9f3d497c53bcc11f9))
* **deps:** update quay.io/prometheus-operator/prometheus-config-reloader docker tag to v0.92.1 ([08bf77c](https://github.com/szpaczyna/rpi-k3s/commit/08bf77c8a873502bfc66f4db1d9e5cc8208e081e))
* **deps:** update quay.io/prometheus/prometheus docker tag to v3.13.1 ([51824ef](https://github.com/szpaczyna/rpi-k3s/commit/51824ef024a4f167ffae4558983a2c54a2353b95))
* **deps:** update rancher/mirrored-coredns-coredns docker tag to v1.14.6 ([1dccbe5](https://github.com/szpaczyna/rpi-k3s/commit/1dccbe5ce0e771e78d1979f261dd34049d0936a4))
* **deps:** update rancher/mirrored-coredns-coredns docker tag to v1.14.6 ([1e81c25](https://github.com/szpaczyna/rpi-k3s/commit/1e81c254434e37f1fb6d6351949f4005a598d241))
* **deps:** update rancher/mirrored-library-traefik docker tag to v3.7.8 ([92ca5f0](https://github.com/szpaczyna/rpi-k3s/commit/92ca5f0c7748850d35c682e11fb7d6961292e975))
* **deps:** update rancher/mirrored-library-traefik docker tag to v3.7.8 ([b45ddd7](https://github.com/szpaczyna/rpi-k3s/commit/b45ddd79d74c08965d6163d9d6c587dea6bec1d1))
* include dependency updates ([c447e01](https://github.com/szpaczyna/rpi-k3s/commit/c447e011bc9d277aecafabe440ba22d42e9b14cd))
* updated readme ([671f188](https://github.com/szpaczyna/rpi-k3s/commit/671f188ecc8a74dde72a68fdd7422369fe0b5c9f))

## [0.6.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.5.4...v0.6.0) (2026-07-22)


### Features

* direct shellcheck excluding encrypted and upstream files ([bb4ea20](https://github.com/szpaczyna/rpi-k3s/commit/bb4ea2069dc626e010e046bd33de6de29d7daab5))


### Bug Fixes

* cleared npm dependencies ([b31240f](https://github.com/szpaczyna/rpi-k3s/commit/b31240fc476314966f1a25698b1d8e89ea08e749))
* make shellcheck happy ([63064a4](https://github.com/szpaczyna/rpi-k3s/commit/63064a4e7fdc973bf7e4a51718872c1f1da263fd))
* reinitialized pre-commit | pre-commit fixes ([307c7d9](https://github.com/szpaczyna/rpi-k3s/commit/307c7d98da354223de6cb6bde0252bcc65215e49))
* updated actions to andress node20 deprecation ([547c1e3](https://github.com/szpaczyna/rpi-k3s/commit/547c1e3739cd8ef038aa22c7fdc29cc434b1022e))
* updated all deprecated actions ([c35bcd2](https://github.com/szpaczyna/rpi-k3s/commit/c35bcd234a312584a7fd40deac0b80ec70b09216))
* updated markdownlint action ([4b48557](https://github.com/szpaczyna/rpi-k3s/commit/4b4855721f9ce18b8a57b78aa94cd3c21c0fcd1b))

## [0.5.4](https://github.com/szpaczyna/rpi-k3s/compare/v0.5.3...v0.5.4) (2026-07-22)


### Bug Fixes

* make linter happy ([d74204e](https://github.com/szpaczyna/rpi-k3s/commit/d74204e4600c5e2aee6c6973d880ebe6e94c7e0b))

## [0.5.3](https://github.com/szpaczyna/rpi-k3s/compare/v0.5.2...v0.5.3) (2026-07-22)


### Bug Fixes

* make markdownlint happy ([18f260e](https://github.com/szpaczyna/rpi-k3s/commit/18f260e9e113e815641227efd27f5712541c0cf0))

## [0.5.2](https://github.com/szpaczyna/rpi-k3s/compare/v0.5.1...v0.5.2) (2026-07-22)


### Bug Fixes

* added helmignore ([6cbb158](https://github.com/szpaczyna/rpi-k3s/commit/6cbb158c1b76b25ac4a0cbf118f5ac7dba03d972))
* law and order - some sanitation and removed duplicates ([bc37998](https://github.com/szpaczyna/rpi-k3s/commit/bc37998a83fa8ad4044ec98e10edc1be56da07f8))
* remove unused grafana json charts definitions ([9a95223](https://github.com/szpaczyna/rpi-k3s/commit/9a95223d5f54180dd889d420ae7c27437e0be507))
* standardize chart.yaml for custom charts ([4867022](https://github.com/szpaczyna/rpi-k3s/commit/48670223248b1d529b3ce31db9e3915bc1325ef8))
* standardize deploy and decrypt scripts ([3deadf9](https://github.com/szpaczyna/rpi-k3s/commit/3deadf9b5d3ef948c1c72431f345328013ac9766))
* standardize deploy and decrypt scripts ([27d074e](https://github.com/szpaczyna/rpi-k3s/commit/27d074eecd85670d93ad740f77b9d5eb8061f23f))

## [0.5.1](https://github.com/szpaczyna/rpi-k3s/compare/v0.5.0...v0.5.1) (2026-06-27)


### Bug Fixes

* updated unpoller chart version ([edee671](https://github.com/szpaczyna/rpi-k3s/commit/edee671866cf1fe25044c5d932d02f4aff12c567))

## [0.5.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.4.0...v0.5.0) (2026-06-22)


### Features

* updated release action ([dfa02f7](https://github.com/szpaczyna/rpi-k3s/commit/dfa02f766fdf86ceb8e2e98d412c8d19ccfccf66))

## [0.4.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.3.2...v0.4.0) (2026-06-22)


### Features

* metallb version bump ([969d6c2](https://github.com/szpaczyna/rpi-k3s/commit/969d6c20e67567555aaddbc8e816370d95bfc00d))
* unpoller version bump ([b73bfb8](https://github.com/szpaczyna/rpi-k3s/commit/b73bfb88c07d460d0fee1b02fb4c750fb7015822))


### Bug Fixes

* prom helm chart bump ([762790a](https://github.com/szpaczyna/rpi-k3s/commit/762790a8456595d41d7101b19bc3f1d80ed737e3))

## [0.3.2](https://github.com/szpaczyna/rpi-k3s/compare/v0.3.1...v0.3.2) (2026-06-14)


### Bug Fixes

* prom retention size added ([ebb2ad8](https://github.com/szpaczyna/rpi-k3s/commit/ebb2ad800dbe81945e7f6250dcd7b431b4e89e6b))

## [0.3.1](https://github.com/szpaczyna/rpi-k3s/compare/v0.3.0...v0.3.1) (2026-05-30)


### Bug Fixes

* Added action which will trigger release if needed ([9634061](https://github.com/szpaczyna/rpi-k3s/commit/9634061d7c63c5bf854e557fc02db2851e41f359))

## [0.3.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.2.0...v0.3.0) (2026-05-16)


### Features

* a few version bumps ([4725881](https://github.com/szpaczyna/rpi-k3s/commit/47258812ac5c2002b9ab9cecf1cdc64e1051ba3a))
* a few version bumps ([294492c](https://github.com/szpaczyna/rpi-k3s/commit/294492cae8f848447231062cf3b0317a2aa35c4f))
* a few version bumps, script for erx node-exporter installation, updated dashboards ([dd111a4](https://github.com/szpaczyna/rpi-k3s/commit/dd111a470099c05e15981a084d9aab7061dbf1e6))
* add workflows perms ([5901859](https://github.com/szpaczyna/rpi-k3s/commit/5901859d681a93d423a794cb31d4524d957656f6))
* added copilot instructions ([cd0b360](https://github.com/szpaczyna/rpi-k3s/commit/cd0b360f50f0d5718ed5e86508cfab354c76ed17))
* added default backend to nginx ([b2802b0](https://github.com/szpaczyna/rpi-k3s/commit/b2802b030a9293b974ce9da243a2fc896c845234))
* added ignore path to checks ([f812afa](https://github.com/szpaczyna/rpi-k3s/commit/f812afa3d5db477712b9f2062f57f4bec65a8ee9))
* added PUID/PGID to transmission ([b2e68ee](https://github.com/szpaczyna/rpi-k3s/commit/b2e68eecf12b6b249ea693cf477dff02a1cf853f))
* added version-checker annotation to grafana ([938036f](https://github.com/szpaczyna/rpi-k3s/commit/938036fbe82ac9583cb56fe513bd9dfb4616a33c))
* adjusted renovate cronjob time ([98bb576](https://github.com/szpaczyna/rpi-k3s/commit/98bb57643cfce03ad11f87795313f2a3df356cf1))
* AI generated workflows ([4cd1350](https://github.com/szpaczyna/rpi-k3s/commit/4cd13508285194b00aa4a614e15390e784a339c5))
* AI generated workflows v2 ([31988ca](https://github.com/szpaczyna/rpi-k3s/commit/31988ca3ba041917f98d9e1ab4e1037257468ae0))
* allowed ingress snippets ([83e621c](https://github.com/szpaczyna/rpi-k3s/commit/83e621cbada6a0da5acdbd3853bd7ab05f6c6733))
* another gitignore update ([b11d088](https://github.com/szpaczyna/rpi-k3s/commit/b11d0882141c3d6b090d75e3ef440335e405b33f))
* backup jobs history limit adjustement ([9c329dd](https://github.com/szpaczyna/rpi-k3s/commit/9c329dde611b64516ce83882ac75f91b6f39975e))
* backup jobs history limit adjustement ([f0668fe](https://github.com/szpaczyna/rpi-k3s/commit/f0668feae545afa2817196761272c98c2cff6815))
* backup jobs history limit adjustement ([5ccebe1](https://github.com/szpaczyna/rpi-k3s/commit/5ccebe1a8b58fb41e2fed8de03e54c96f8962bce))
* bazarr directory mappings change / k3s sqlite backup job ([26d1165](https://github.com/szpaczyna/rpi-k3s/commit/26d11653389cc91f0325b3225d2b6a6aacc2bfe5))
* bitwarden image change and bump, nc and nginx bump ([d9a4e0a](https://github.com/szpaczyna/rpi-k3s/commit/d9a4e0a3e050742afc0141fad7928372dce58a8d))
* bitwarden upgrade ([ece85b3](https://github.com/szpaczyna/rpi-k3s/commit/ece85b388c25e8fde0a6e6e107ab88d966a24854))
* bitwarden version bump ([914474a](https://github.com/szpaczyna/rpi-k3s/commit/914474a99217f5dd242e0eac89011e3a8065e170))
* bitwarden version bump to 1.30.5 ([6c97043](https://github.com/szpaczyna/rpi-k3s/commit/6c97043b842c10986f7b0359e36b10c5b02107e5))
* bitwarden, gitea and cert-exporter version bump ([db87e36](https://github.com/szpaczyna/rpi-k3s/commit/db87e366bce03d98b12c9e2fe49d734d8af64216))
* bitwarden/prometheus version bump, grafana downgrade to 11, k3s upgrade to 1.33.3 ([8f9a973](https://github.com/szpaczyna/rpi-k3s/commit/8f9a973b60b19ed6504d4f912c1b1fcc85d7eb1d))
* booklore as a calibre replacement ([92281c1](https://github.com/szpaczyna/rpi-k3s/commit/92281c12ba421d910b1700a9cd15765a95295aba))
* booklore deployment, media stack vbumps, grafana/influx tuning ([a59d0d5](https://github.com/szpaczyna/rpi-k3s/commit/a59d0d548f0dac3fac15e1a12099f2ef4053dc4b))
* bw version bump, updated ip for he-tunnel ([9892ca0](https://github.com/szpaczyna/rpi-k3s/commit/9892ca08c8bcf6894d205309ab94ef7eea7990b9))
* calibre replacement initial chart ([f392679](https://github.com/szpaczyna/rpi-k3s/commit/f39267912bafd37fa1dd9749f83f71d2990ebd42))
* calibre-web-automated tests ([796c4b6](https://github.com/szpaczyna/rpi-k3s/commit/796c4b60a345015976162bab9a19d89bb0ce9a40))
* cert-exporter version bump ([c041302](https://github.com/szpaczyna/rpi-k3s/commit/c0413024a47c4f616433858958a95b4865f12ac8))
* cert-manager version bump ([6093207](https://github.com/szpaczyna/rpi-k3s/commit/60932073280b4e2c6492bd84bb2dbd3291596557))
* cert-manager version bump ([c49bc6d](https://github.com/szpaczyna/rpi-k3s/commit/c49bc6dd773b2b358d6bb085fdefc79eb44b6566))
* change DB url and version bumps ([c01725c](https://github.com/szpaczyna/rpi-k3s/commit/c01725c39c367b1d50f1cd12c0695e5097b1390d))
* change gitea ssh endpoint and version bump ([250cd51](https://github.com/szpaczyna/rpi-k3s/commit/250cd515c297808f81afbdff47705dc17641e508))
* change jackett image, bump exportarr version, bump metallb ([060cd43](https://github.com/szpaczyna/rpi-k3s/commit/060cd438c091a6ea5c383bf4afeda1873995a24a))
* change paths in exporter to local ones ([f34d1d4](https://github.com/szpaczyna/rpi-k3s/commit/f34d1d4f1170f461857e20b8db2ebc74ef8cb579))
* change postgresql image to bitnami, bump gitea ([16d96b3](https://github.com/szpaczyna/rpi-k3s/commit/16d96b35299ebf6f82ee3955f3f26819f76ff2b3))
* change workflows to use aggregated linter action ([5cab49a](https://github.com/szpaczyna/rpi-k3s/commit/5cab49a8e9a584441e86eec5f74f120d0f3f8b2a))
* changed cert-manager resolver and updated booklore values ([f8c1ff1](https://github.com/szpaczyna/rpi-k3s/commit/f8c1ff1026a2678ad956b89a1d6ef9524da10d19))
* changed default website chart to be more generic ([3e2ae30](https://github.com/szpaczyna/rpi-k3s/commit/3e2ae3085998b3817533a36ec9aa6153b842b81f))
* changed lidarr image ([47fb353](https://github.com/szpaczyna/rpi-k3s/commit/47fb3534dd961fac3219208840f2c481a917fcb5))
* changed piholeproxy name to short one, unifi version bump ([6da039d](https://github.com/szpaczyna/rpi-k3s/commit/6da039d6b6bd50571b9af24a5c9bb0ffb6b6a14c))
* changed repository to lscr.io ([7f84515](https://github.com/szpaczyna/rpi-k3s/commit/7f84515d9dbb73ae7def819a421cde0389614d4b))
* changed resources for unifi and gitea, bitwarden and version checker version bumps ([2a5fbaf](https://github.com/szpaczyna/rpi-k3s/commit/2a5fbaf6b4d1aec97eb3e7209464bd0a8234e343))
* changed storage class, updated postgresql values to latest helm chart version ([c2986c2](https://github.com/szpaczyna/rpi-k3s/commit/c2986c2b5903c61d766c4b22fe3d3faa5af4d0c3))
* changed succesful job limit ([066e888](https://github.com/szpaczyna/rpi-k3s/commit/066e8887347fa498a1685528603b43723cae1f2e))
* changed transmission image ([a9967b1](https://github.com/szpaczyna/rpi-k3s/commit/a9967b11eb050ba784cccaccd70687d16ac5e3c6))
* changes in postgres conf, unif/coredns vbump ([09a5c1b](https://github.com/szpaczyna/rpi-k3s/commit/09a5c1b6095a1eec739fe9fd49c101559ff4a2b2))
* cleaned unused resources and move metallb to helm chart ([d3d4090](https://github.com/szpaczyna/rpi-k3s/commit/d3d409003889de93220ed9d369a59db79093aea6))
* cluster upgrade to 1.26.4 ([b4c86d7](https://github.com/szpaczyna/rpi-k3s/commit/b4c86d75534d71268b16556a9a6abb41239e06ce))
* cluster upgrade to 1.26.4 ([9fb40c1](https://github.com/szpaczyna/rpi-k3s/commit/9fb40c1980cc88906678f2979db8573db2b936bb))
* cluster upgrade to 1.30, coredns upgrade, erx dhcpv6, version-checker bump ([0f6b1e2](https://github.com/szpaczyna/rpi-k3s/commit/0f6b1e2e1bbe9e9f76ff98ee2e28e379538c8e81))
* container name in media ns ([47a176c](https://github.com/szpaczyna/rpi-k3s/commit/47a176c5c89568ff98e7ba047012b10f1fb12fa2))
* dashboards update ([249f4cf](https://github.com/szpaczyna/rpi-k3s/commit/249f4cf48c98774dbf5bb3a8246a636ef05a52ae))
* default replicas change to 3 ([cfdb919](https://github.com/szpaczyna/rpi-k3s/commit/cfdb9191731715fd8c2f090cd1fbe1defee11a78))
* disable shellcheck ([708dd53](https://github.com/szpaczyna/rpi-k3s/commit/708dd53303c5dca5e356486abe2d4e279985e6de))
* downgrade grafana ([57e666d](https://github.com/szpaczyna/rpi-k3s/commit/57e666de61928b14c0ee37c57b62a7dad9ca18f2))
* enable ingress snippets, nextcloud version bump ([d137dbb](https://github.com/szpaczyna/rpi-k3s/commit/d137dbb02491ba772c1518a4940623545425db57))
* enabled exportarr ([b4c04de](https://github.com/szpaczyna/rpi-k3s/commit/b4c04ded2da709c4adc30c081cc1402ff7cdb569))
* event-exporter for loki ([526a421](https://github.com/szpaczyna/rpi-k3s/commit/526a42142b7e53648791398439badf9238aa9b6d))
* event-exporter version bump ([af08792](https://github.com/szpaczyna/rpi-k3s/commit/af08792d3619a1fd2140e0273792d73fa4dd61ef))
* export apple health with workout routes into grafana ([92e349f](https://github.com/szpaczyna/rpi-k3s/commit/92e349f7f0660d35766063b98d8d02938d9b0789))
* exportarr and calibre-web version bump ([a8001fa](https://github.com/szpaczyna/rpi-k3s/commit/a8001fa02ec0bc6920a4292e9aa49886c155379d))
* exportarr update to v2.0.0 ([cd99508](https://github.com/szpaczyna/rpi-k3s/commit/cd99508c5432146effe5adf4b447b080fdc92f88))
* exportarr vbump ([4d4aa64](https://github.com/szpaczyna/rpi-k3s/commit/4d4aa64c520e9cf38e8b19a1316c3dc266716272))
* extend prom disksize ([11c13e3](https://github.com/szpaczyna/rpi-k3s/commit/11c13e30890a9976d5de2796901b00c92925e937))
* few version bumps ([b029d70](https://github.com/szpaczyna/rpi-k3s/commit/b029d701f407879b0af4c3336ca5c9d382a5c7f1))
* few version bumps ([ec7b103](https://github.com/szpaczyna/rpi-k3s/commit/ec7b103462d38017c7cd79e7dc7085402f34c43e))
* few version bumps ([bfcb921](https://github.com/szpaczyna/rpi-k3s/commit/bfcb92110d8147be219999be1fbd586c7c17fe48))
* few version bumps ([4b98413](https://github.com/szpaczyna/rpi-k3s/commit/4b984135c63f7f08963bc8fdbcf45beb91b295a0))
* fixed images in media stack, ingress nginx vbump ([ac90dec](https://github.com/szpaczyna/rpi-k3s/commit/ac90dec624356d807089ce5d52e7d823e9788a04))
* fixed openweather exporter and some renovate configuration ([1152750](https://github.com/szpaczyna/rpi-k3s/commit/1152750629aff02f51424df8c59440ce89f3eeee))
* full backup postgres job ([3389464](https://github.com/szpaczyna/rpi-k3s/commit/338946425d9f618f02bb2efed987549213632a4c))
* further renovate tuning ([de19ffc](https://github.com/szpaczyna/rpi-k3s/commit/de19ffc72b42801cae9e1b34110c8111ce55ad49))
* gentoo distcc for compilation ([999cae7](https://github.com/szpaczyna/rpi-k3s/commit/999cae7419a3c1ffa25a38a5f717a97c63eb5ca9))
* gentoo distcc stuff ([7790485](https://github.com/szpaczyna/rpi-k3s/commit/779048584acff79184b7b8dc6d06e75b206f3164))
* gitea upgrade, prometheus values upgrade ([6f07b3d](https://github.com/szpaczyna/rpi-k3s/commit/6f07b3d4f2701ef7668c02b1eba2299f25c0cbe5))
* gitea vbump, fix upgrade plan yaml ([9c45abb](https://github.com/szpaczyna/rpi-k3s/commit/9c45abbaec7fc290d63ad7d9fbbd6ac7cac86084))
* gitea version bump ([0749697](https://github.com/szpaczyna/rpi-k3s/commit/0749697a2d22bd2f7df2a2f14b7569d6321314c8))
* gitea, cert-manager, grafana and cert exporter vbump ([17b0823](https://github.com/szpaczyna/rpi-k3s/commit/17b0823c9cd0724649552e47668d2e5ebab1f430))
* gitea, kanboard, local-path-provisioner, curl version bump ([83aaccc](https://github.com/szpaczyna/rpi-k3s/commit/83aacccb750433c752fcda837962aba6bf8b86ed))
* grafana backup tool ([85851ab](https://github.com/szpaczyna/rpi-k3s/commit/85851ab29e4e6fe1d4f4118034b0d7d50e4aaca2))
* grafana downgrade, updated deprecated annotations in unifi, longhorn/prom vbump ([b0dfcfc](https://github.com/szpaczyna/rpi-k3s/commit/b0dfcfcc24921886bfe7e1e32973948eb82a0b52))
* grafana values and deploy script ([6738e45](https://github.com/szpaczyna/rpi-k3s/commit/6738e45d921dac2e8ec87eb73ce78e8dbc1be8db))
* grafana version bump ([e0c489d](https://github.com/szpaczyna/rpi-k3s/commit/e0c489dad1018e86dd78aecafa5d74e5438191ce))
* grafana version bump ([c1630f9](https://github.com/szpaczyna/rpi-k3s/commit/c1630f9fb56946519ee5981ef610fd38d9077447))
* grafana version bump ([90a87ad](https://github.com/szpaczyna/rpi-k3s/commit/90a87ad99700e5f85a79b472cd5690b30cc4e525))
* grafana, calibre-web version bump ([b5c222c](https://github.com/szpaczyna/rpi-k3s/commit/b5c222c503cb09f50184a75d8c0fa3a8608cbac9))
* grafana, nextcloud, local-path-provisioner, prometheus versions bump ([38dea7a](https://github.com/szpaczyna/rpi-k3s/commit/38dea7a7c75f70111efb9e15d1e28a0602e51f84))
* grafana, nginx version bump ([06ad6a2](https://github.com/szpaczyna/rpi-k3s/commit/06ad6a24ebfc353870d6b1e494e0feecf10b4d9d))
* grafana/loki/unifi_poller version bump ([46257aa](https://github.com/szpaczyna/rpi-k3s/commit/46257aa814e24a05a9bb55d8a169db29b6437248))
* have no idea what ([1fe75a1](https://github.com/szpaczyna/rpi-k3s/commit/1fe75a199103efaf01e84e40891c68103377f5e9))
* he.net tunnel script ([730b2be](https://github.com/szpaczyna/rpi-k3s/commit/730b2beb227d5ce1a6a2d2238eb2668236cfbda7))
* health data scripts and dashboard ([2aefbf3](https://github.com/szpaczyna/rpi-k3s/commit/2aefbf3b49e88540369fb0d84d5eb18826e961d2))
* i have no clue ([1249eae](https://github.com/szpaczyna/rpi-k3s/commit/1249eae220c02fb243b53a2c3146542001ed83dc))
* i have no idea ([8566de8](https://github.com/szpaczyna/rpi-k3s/commit/8566de8fabba752dd9a14bcaea551b4e5f7922b3))
* i have no idea what changed ([371677b](https://github.com/szpaczyna/rpi-k3s/commit/371677bba93fad7129e38f0dcbadfc98e9442be3))
* i have no idea what im commiting ([701d644](https://github.com/szpaczyna/rpi-k3s/commit/701d64411b119917e40b0da6e9a064cf7a4d64c6))
* influxdb version bump ([a9d8c55](https://github.com/szpaczyna/rpi-k3s/commit/a9d8c55b9f6aaedfc866f8cf3c5fbc58525baf73))
* ingress controller version bump ([c7a8d2b](https://github.com/szpaczyna/rpi-k3s/commit/c7a8d2bdcf1dd173111ec3a3340038f4b675839e))
* ingress nginx vbump ([21da93f](https://github.com/szpaczyna/rpi-k3s/commit/21da93f45d3545f18834fb4ae97f9b76708dbaa4))
* ingress version bump, influxdb tune ([70c4f54](https://github.com/szpaczyna/rpi-k3s/commit/70c4f547e62612dd6342b77b8a9c6cf97e75caae))
* ingress-nginx update, longhorn update, lpp update ([e5d13a6](https://github.com/szpaczyna/rpi-k3s/commit/e5d13a65ee35e3436629771c2601622a82ba6fcc))
* ingress-nginx upgrade ([044e8c5](https://github.com/szpaczyna/rpi-k3s/commit/044e8c5bbf37f891cad68597b40bef1ff53d738a))
* ingress-nginx, bitwarden, kanboard, longhorn csi vbumps ([2bd158f](https://github.com/szpaczyna/rpi-k3s/commit/2bd158f643a5a598db106fc3e4c5987f41138ddc))
* k3s upgrade to 1.31.5 ([7701db6](https://github.com/szpaczyna/rpi-k3s/commit/7701db620eaa4633ec1ff616a1fc3c9fff322601))
* kanboard update ([4de7142](https://github.com/szpaczyna/rpi-k3s/commit/4de7142c6316a47b84df1a9574f7f27531f8d5f2))
* kanboard version bump ([87272ad](https://github.com/szpaczyna/rpi-k3s/commit/87272ade532599d33c9a177965ebcf6e0768670b))
* kanboard, grafana & metallb version bump ([a9e6ab5](https://github.com/szpaczyna/rpi-k3s/commit/a9e6ab5686aa9610c361613a0e2ec266fb21f2bb))
* kanboard/gitea version bump ([891fe72](https://github.com/szpaczyna/rpi-k3s/commit/891fe725c7abe2b1353748aefc0a78191914fdd9))
* kanbord updated chart version ([bc0601e](https://github.com/szpaczyna/rpi-k3s/commit/bc0601ea917fa95b88ebbf6c97699134c9eb35b2))
* kube-linter adjustements ([a02883a](https://github.com/szpaczyna/rpi-k3s/commit/a02883abfe1be9046bba55cb59501ec1d5111531))
* kube-linter adjustements ([d40f274](https://github.com/szpaczyna/rpi-k3s/commit/d40f27479336b118c60b005cda8afc778a94813d))
* labels, nodeselector and node affinity updates ([06fc671](https://github.com/szpaczyna/rpi-k3s/commit/06fc671da48ec5ba66885cc8a83a341584340f7e))
* limit gitea api access && cleanup chart, unifi version bump, kanboard version bump, influxdb changed limits and fsync ([4fc9fa9](https://github.com/szpaczyna/rpi-k3s/commit/4fc9fa9c5ed42d8f8a42ef65d96f2e043289a374))
* local-path-provisioner and transmission version bumps ([592bafd](https://github.com/szpaczyna/rpi-k3s/commit/592bafdfc984b6f5fa1e2e1e9de65ce25a28f9f7))
* longhorn  version bump ([05e7754](https://github.com/szpaczyna/rpi-k3s/commit/05e77542070878c16d2614f3cdb9c9998dd82c88))
* longhorn and version checker version bump ([e419eb4](https://github.com/szpaczyna/rpi-k3s/commit/e419eb40c1b617f293678e037d28668065a0e361))
* longhorn and whoops vbump ([86af8f0](https://github.com/szpaczyna/rpi-k3s/commit/86af8f040cfb3f2c935ed3d152d94a59ac280bdf))
* longhorn bump to 1.5.3 ([25634a7](https://github.com/szpaczyna/rpi-k3s/commit/25634a76762682c8c3ddbf934d13436ec7d2e616))
* longhorn cleanup script ([b90f483](https://github.com/szpaczyna/rpi-k3s/commit/b90f4831a6d6ab7c4ae610e9371ff4926c13cf5f))
* longhorn csi vbumps ([b9d8b8c](https://github.com/szpaczyna/rpi-k3s/commit/b9d8b8c0d28ef69553b514bcf1a780135c24b363))
* longhorn upgrade to 1.4.0 ([e67e36f](https://github.com/szpaczyna/rpi-k3s/commit/e67e36f842444a541ca2c3bfbe7e2100bb801890))
* longhorn version bump and removed ingress ([5ab6416](https://github.com/szpaczyna/rpi-k3s/commit/5ab64167ca5381dd090750123de801a2c8f9e846))
* longhorn version bump to 1.6 and added killing pod feature ([1ece365](https://github.com/szpaczyna/rpi-k3s/commit/1ece3658b1acc7291b95e64b907ddd3869cab617))
* longhorn version bump to 1.6.1 ([639b165](https://github.com/szpaczyna/rpi-k3s/commit/639b165c0757809dad5f26908c98b5114ba5d3fa))
* longhorn/bitwarden/nextcloud version bump, apple health dashboard for influxdb ([c44b536](https://github.com/szpaczyna/rpi-k3s/commit/c44b536fd761fd4785076e0e3b2e3926a6f91b3e))
* longhorn/k3w vbump ([737d1b3](https://github.com/szpaczyna/rpi-k3s/commit/737d1b3e4bb49684f243d0f57f5b61d0cfda9926))
* lots of stuff ([bf66364](https://github.com/szpaczyna/rpi-k3s/commit/bf66364811947e489d64272c5f5bc3ebed56176c))
* lower resources for gentoo deployment ([e4ef624](https://github.com/szpaczyna/rpi-k3s/commit/e4ef62478fda24b145f913ea3a257881cbcf27f6))
* lower resources for influxdb ([90b6c4f](https://github.com/szpaczyna/rpi-k3s/commit/90b6c4fed9d0a3a676aa864bfd0875661ca8b9e9))
* make shellcheck a bit happier ([e9a6563](https://github.com/szpaczyna/rpi-k3s/commit/e9a6563b8724c213a205859a270681352513ea09))
* making some order ([cb1aaa2](https://github.com/szpaczyna/rpi-k3s/commit/cb1aaa21587da3926fd9e5de8ce852840f95f5cd))
* media helm chart, some order ([9ac4290](https://github.com/szpaczyna/rpi-k3s/commit/9ac4290cc6c297913ca5458b05b9dfeb4cadbe25))
* media updates ([4881359](https://github.com/szpaczyna/rpi-k3s/commit/48813596aa55503a04594989e8a6d30ce1290976))
* media vbumps ([1ac3e95](https://github.com/szpaczyna/rpi-k3s/commit/1ac3e95cfb02c945f57d31262817b017613b41a2))
* media version bumps ([ed4b6da](https://github.com/szpaczyna/rpi-k3s/commit/ed4b6da4880fa2196588e7481b65c0432323908f))
* media versions bump ([d80a562](https://github.com/szpaczyna/rpi-k3s/commit/d80a56243672f329c0347dafdd046264f147c8bb))
* **media:** added ingress class and fix exportarr ([424c4b5](https://github.com/szpaczyna/rpi-k3s/commit/424c4b560e43f44fc21f3bb57769728c64cc2608))
* metallb LB change for UDR7 ([34c26cc](https://github.com/szpaczyna/rpi-k3s/commit/34c26cc9927d83c670437fcf5872766998e1f52b))
* metallb vbump to 0.14.2 ([fd49aeb](https://github.com/szpaczyna/rpi-k3s/commit/fd49aeb8667c023d3d89631089dd6cfe5367fc1a))
* metallb verion bump ([bc83729](https://github.com/szpaczyna/rpi-k3s/commit/bc837296f8c8ea8e009f8f98be393ba1f1ab0192))
* metallb version bump ([a9fac14](https://github.com/szpaczyna/rpi-k3s/commit/a9fac14a0c13fe0ea9064ee5995a5728b44700ff))
* metallb version bump ([ca26538](https://github.com/szpaczyna/rpi-k3s/commit/ca265385e9607f81d139ee3f5077d040b828cd30))
* metallb version bump and backup ([f3d3931](https://github.com/szpaczyna/rpi-k3s/commit/f3d3931b39437e865dd561ce499a56e77f6e14b5))
* metallb, bitwarden and version-checker versions bump ([8f89b0f](https://github.com/szpaczyna/rpi-k3s/commit/8f89b0f5d647f45d23d6cccdce6b6b93e4f9362e))
* metallb, ingress-nginx, version-checker vbump ([0d53ee2](https://github.com/szpaczyna/rpi-k3s/commit/0d53ee26d55732c15cc4121f62ffafe6fde745b0))
* metallb, nginx, x509-cert-exporter bumps ([7af0a07](https://github.com/szpaczyna/rpi-k3s/commit/7af0a07344e82c3a7ee639974288eda5d713fc08))
* minimal grafana values | added etcd prometheus scraper ([41b8f5f](https://github.com/szpaczyna/rpi-k3s/commit/41b8f5f3ca4a316abfe85d8952bf86192e86c656))
* missing resources req/lim ([d585274](https://github.com/szpaczyna/rpi-k3s/commit/d585274a7d6954b91afa9e72c11d3a364bdec351))
* monitoring stack version bump ([8f5ba39](https://github.com/szpaczyna/rpi-k3s/commit/8f5ba398566143787e0b9d5b65ac1b32d0621b84))
* move booklore db to the same pod ([88520ed](https://github.com/szpaczyna/rpi-k3s/commit/88520edd1fd47e22f04171148cec7cc8dca729d4))
* move cert-manager to helm chart ([4bf62d9](https://github.com/szpaczyna/rpi-k3s/commit/4bf62d9c23175c620155d05168d1e6ddc39e01a5))
* move gentoo to statefulset ([344c4d5](https://github.com/szpaczyna/rpi-k3s/commit/344c4d5105bdf70e4dc1cda11f213ad4317ce3b5))
* move gentoo to statefulset ([5c5d526](https://github.com/szpaczyna/rpi-k3s/commit/5c5d526f1e1b2038c852b1bef3faa256f8a2cfd3))
* move images from k8s-at-home to onedr0p ([da06cb7](https://github.com/szpaczyna/rpi-k3s/commit/da06cb7a37fedc68dce7c51367f38c3c6ded4bf3))
* move prom to helm, move elk to unused ([c43e4d4](https://github.com/szpaczyna/rpi-k3s/commit/c43e4d4923251a709a009812bfbcac5a5b03822a))
* move psql to bitnamilegacy and vbump gitea ([565e893](https://github.com/szpaczyna/rpi-k3s/commit/565e89367f45bb77d4f5dfd3bcc66c0278b32090))
* moved booklore to own image, added init container ([3066fcc](https://github.com/szpaczyna/rpi-k3s/commit/3066fccb4b2781eb9927a4ed9a19b6d6b09722fd))
* moved from standard-version to release-please ([e713824](https://github.com/szpaczyna/rpi-k3s/commit/e7138242ce33892024ba226fbbbac2c3ca0a3786))
* moved grafana to helm ([f53ea11](https://github.com/szpaczyna/rpi-k3s/commit/f53ea11c43e6bd686286f84212b48b96d79cc95c))
* moved grafana to helm ([76bda3d](https://github.com/szpaczyna/rpi-k3s/commit/76bda3dbf93fc0b9878480d9f6e213109ca9b856))
* moved images to lscr.io and added exportarr ([d4f72ae](https://github.com/szpaczyna/rpi-k3s/commit/d4f72ae96de83e50f0d4c2d8911d4c9a20c2cae1))
* moved local-path-provisioner to helm, prom/grafana/ingress_nginx versions bump ([1093c35](https://github.com/szpaczyna/rpi-k3s/commit/1093c3586872fb7cf1d6cd1d6cd869c823cd1619))
* moved media stuff to own pvcs ([9f6f084](https://github.com/szpaczyna/rpi-k3s/commit/9f6f0848b7e1e5b37fcc7f4f927c862267f3b2b5))
* moved npd to proper directory ([f0b29c7](https://github.com/szpaczyna/rpi-k3s/commit/f0b29c7a8e5333dfebbb51f0b32838ed89d9abb5))
* new helm values for prometheus ([8403bf0](https://github.com/szpaczyna/rpi-k3s/commit/8403bf0e5e07bf5732e783c419415b8809dace0f))
* new loki setup ([5136334](https://github.com/szpaczyna/rpi-k3s/commit/51363347002939fc68ecc8ff7281e33c32f5fea5))
* new whoops image ([abecca1](https://github.com/szpaczyna/rpi-k3s/commit/abecca1051db2386f2244daa4053663c8636c568))
* nginx logging stuff ([bc1df2d](https://github.com/szpaczyna/rpi-k3s/commit/bc1df2d35db5c1ca7c81456bb3cb97f4607e5671))
* nginx update ([227d9f9](https://github.com/szpaczyna/rpi-k3s/commit/227d9f9d3df3a1a264a4ff46fd0f1b54106073ba))
* nginx vbumps ([9416dd3](https://github.com/szpaczyna/rpi-k3s/commit/9416dd3aaf7f7bcd1ded5d114c62d69af1b2462b))
* nginx version bump ([95a2c0a](https://github.com/szpaczyna/rpi-k3s/commit/95a2c0a5b522d93f9693297e695c3001c22befd4))
* nginx, bitwarden and nextcloud version bump ([c0c32f6](https://github.com/szpaczyna/rpi-k3s/commit/c0c32f6521b894b8db5812e7966d200fc8bde62f))
* nginx, grafana, readarr version bump; secrule removed from media ingress ([e6059f5](https://github.com/szpaczyna/rpi-k3s/commit/e6059f5eb3128a6230eb502304ab67c19459febf))
* node-exporter version bump ([d8f45c9](https://github.com/szpaczyna/rpi-k3s/commit/d8f45c91c270571c93bc380e2875b551ee017af9))
* npd added, bitwarden, kanboard, longhorn versions bump ([787af2a](https://github.com/szpaczyna/rpi-k3s/commit/787af2a68b2ef200f3b7df6e18428f0d306debd9))
* npd and deploys script template ([9137a24](https://github.com/szpaczyna/rpi-k3s/commit/9137a24129b3909301ed0c4d04b0edf5c4f561d0))
* openweather ([0805c7c](https://github.com/szpaczyna/rpi-k3s/commit/0805c7cf3dcf680263c022dd83815647c432b0c0))
* optimized values ([4008aaf](https://github.com/szpaczyna/rpi-k3s/commit/4008aaf4b82fc965960d32252febb1d4b27038cf))
* package-lock recreate ([34d92cc](https://github.com/szpaczyna/rpi-k3s/commit/34d92cc3902ed76be075d2ca0914f50fcbe98092))
* package-lock recreate ([b2a0dec](https://github.com/szpaczyna/rpi-k3s/commit/b2a0decd518a0f0bf735370fabf7f5144eaef752))
* plan for 1.33.1 vbump ([2952509](https://github.com/szpaczyna/rpi-k3s/commit/2952509582ce9fb4d74af5a422c5313059338832))
* postgres pgpass and backup jobs updated with new service name ([c9efe70](https://github.com/szpaczyna/rpi-k3s/commit/c9efe70602c1afe4cace4703d9649589b075922b))
* postgres vbump ([7d1409e](https://github.com/szpaczyna/rpi-k3s/commit/7d1409eb63cdf968da32962e73ecf2b5b63d56b6))
* postgres, calibre, cert-manger, cert-exporter, unifi-poller version bump ([e2f74fd](https://github.com/szpaczyna/rpi-k3s/commit/e2f74fd0cfac4ad6fe492109c493c07ed6deffbd))
* postgresql version bump to 16.2 ([d905a4e](https://github.com/szpaczyna/rpi-k3s/commit/d905a4e14e84479d562d9c49c46d74001fb20754))
* prom and longhor vbump ([95a1294](https://github.com/szpaczyna/rpi-k3s/commit/95a12943b63f864a69dbe4500f20b2dc461c4731))
* prom disable nginx and move to LB ([900db0a](https://github.com/szpaczyna/rpi-k3s/commit/900db0a37b11463c5f1fc0691a09445c4cd97c1a))
* prom exporter for influxdb ([44946a5](https://github.com/szpaczyna/rpi-k3s/commit/44946a5cbd19fbb33e08ff8ca89000f4e1e9ba1d))
* prom stack vbump ([58ac5a5](https://github.com/szpaczyna/rpi-k3s/commit/58ac5a5857b9285a9b1b9a79625b79413cb5d5ea))
* prometheus stack update ([7d98bf7](https://github.com/szpaczyna/rpi-k3s/commit/7d98bf73a006a8b96c8bf0703cf6be57a8361034))
* prometheus upgrade to v3.0, system upgrade to 1.31.2 ([a9c8b46](https://github.com/szpaczyna/rpi-k3s/commit/a9c8b4622d1815076de2f010731f01f55b31f017))
* prometheus version bump ([0afb86f](https://github.com/szpaczyna/rpi-k3s/commit/0afb86fcc4633235c16df06c046b6b6ba3d4c575))
* prometheus version bump ([10f6b39](https://github.com/szpaczyna/rpi-k3s/commit/10f6b39962aa066c789d4744b11e5ab9395dd47b))
* promtail eol, migration to fluentbit ([0cf151f](https://github.com/szpaczyna/rpi-k3s/commit/0cf151f019001169c88aaf03df6c1d8500b238be))
* python version of moving pvc to different ns ([761bed4](https://github.com/szpaczyna/rpi-k3s/commit/761bed49ec3ccffb0e003388afff9bb4396c7eab))
* radarr/sonarr exporters and grafana dasbhoard ([b28ff16](https://github.com/szpaczyna/rpi-k3s/commit/b28ff16232d5dc4678983e01af8fd542c11b1ca0))
* readme update ([3076a48](https://github.com/szpaczyna/rpi-k3s/commit/3076a48aaa0001f06263c291d6541c724a252f13))
* reformatted values ([231a3da](https://github.com/szpaczyna/rpi-k3s/commit/231a3da1f3844acd48a2d55aa49c313ad8fb5392))
* release action test ([42f9389](https://github.com/szpaczyna/rpi-k3s/commit/42f9389e13986d4dc653c021a3bfc6bd46b75bd2))
* release workflows work ([92300bc](https://github.com/szpaczyna/rpi-k3s/commit/92300bc28a5497173d521fe17fb7764940d5d450))
* release workflows work v2 ([a067f37](https://github.com/szpaczyna/rpi-k3s/commit/a067f37a39d376b90ab14738b262c6d5238aedc3))
* release workflows work v3 ([4eecc09](https://github.com/szpaczyna/rpi-k3s/commit/4eecc09412da4c18eeb65e29071b0231ec5fb966))
* release workflows work v3 ([2a0778c](https://github.com/szpaczyna/rpi-k3s/commit/2a0778c17bea14faef126ec62e6a22bd2119f413))
* release workflows work v3 ([fa2a04a](https://github.com/szpaczyna/rpi-k3s/commit/fa2a04a02986a6262fb9c47694e2c44ee4a0c8c1))
* release workflows work v4 ([873d7c7](https://github.com/szpaczyna/rpi-k3s/commit/873d7c76cbbe3d49d78e3f0025d6ff08f8e7baa6))
* release workflows work v5 ([415b362](https://github.com/szpaczyna/rpi-k3s/commit/415b36291ab33845cbf8b6c2d694d6982481c68f))
* release workflows work v6 ([948c859](https://github.com/szpaczyna/rpi-k3s/commit/948c85962b08b15a40d908b999a8df7864aa77c0))
* remove photoprism ([ef0335b](https://github.com/szpaczyna/rpi-k3s/commit/ef0335bb8a2c4b368429603040799fc48b8eee93))
* remove PR grouping from renovate ([673c6ad](https://github.com/szpaczyna/rpi-k3s/commit/673c6adfa572b76ec6135cfcd8571231307103c8))
* removed cwa ([3624ef4](https://github.com/szpaczyna/rpi-k3s/commit/3624ef4f4d6f868fc254d9111fb7be2e21edd3db))
* removed replica ([6b0fe2c](https://github.com/szpaczyna/rpi-k3s/commit/6b0fe2c9842f547d7d202272ab42748ffb2f432e))
* removed some old traefik stuff ([5ea5708](https://github.com/szpaczyna/rpi-k3s/commit/5ea5708766318a2d43abff6faafbab66d8233c3b))
* removed unifi controller ([e5d5e1e](https://github.com/szpaczyna/rpi-k3s/commit/e5d5e1e8b9307a92f0158b0b6fb8d0ddff80c4e7))
* renovate tuning ([dae8e8e](https://github.com/szpaczyna/rpi-k3s/commit/dae8e8e2d3f5c4e7efa9166c0256fcfd571f1af2))
* renovate tuning ([3f48be3](https://github.com/szpaczyna/rpi-k3s/commit/3f48be3c81f7e73055d9a16ff6ea6785fba51492))
* restructurized values files and deploy scripts, added renovate ([5ebbd62](https://github.com/szpaczyna/rpi-k3s/commit/5ebbd62d116bbd76eead44a2d2c7baf5baee61b4))
* scaled down longhorn csi replicas, move unifi serice to ViP ([6fc444d](https://github.com/szpaczyna/rpi-k3s/commit/6fc444dba4dade5e1dd83cf5204bba77920952f2))
* script to mirror some public repos from github ([e48f193](https://github.com/szpaczyna/rpi-k3s/commit/e48f193b731adcef53b239d9c554fc6a031dd98a))
* secret for dockerhub, some version bumps ([f05316d](https://github.com/szpaczyna/rpi-k3s/commit/f05316d45e7e1c81efdaf742a8aebbdac83288be))
* simplified media helm stack ([e60e4db](https://github.com/szpaczyna/rpi-k3s/commit/e60e4db8da468bb61ab94e96a398f78de0360af2))
* small kanboard deployment change ([6e200e1](https://github.com/szpaczyna/rpi-k3s/commit/6e200e15178d85ede42dcce423d290186bd25fd0))
* smth ([e1e36bc](https://github.com/szpaczyna/rpi-k3s/commit/e1e36bc995b8f622ad91bc1e860ddcecee8a6506))
* some additional datasources ([00c17c2](https://github.com/szpaczyna/rpi-k3s/commit/00c17c20dab78724f543784ae7f1db02999ab0d2))
* some transmission deployment changes ([1da12ba](https://github.com/szpaczyna/rpi-k3s/commit/1da12ba89211f2912e7149d7a137e283b96edf42))
* svg logo, postgresql version bump to 16.1, nextcloud version bump ([e5a07ee](https://github.com/szpaczyna/rpi-k3s/commit/e5a07ee02ba966caa57d4780da44e7b7ff8cb6c4))
* system upgrade controller and version checker version bumps ([38ab40a](https://github.com/szpaczyna/rpi-k3s/commit/38ab40a311367b7f40278d1b5f80a459f10cd764))
* system_upgrade_controller vbump and cluster upgrade ([c5b7c26](https://github.com/szpaczyna/rpi-k3s/commit/c5b7c26362cbeb4caea3e067062c1a83cdc5f241))
* system-upgrade-controller upgrade ([d5135e7](https://github.com/szpaczyna/rpi-k3s/commit/d5135e78ac985d28dffce94d2805a5136a6a7f84))
* transmission/unifi/ingress-nginx/postgres exporter version bump ([8438593](https://github.com/szpaczyna/rpi-k3s/commit/84385931d3483fca97ed6f94eb62445a46d266af))
* tuned loki querier settings ([9d3869c](https://github.com/szpaczyna/rpi-k3s/commit/9d3869c4a90ee076027c2797bdba03633eb3492a))
* unifi controller version bump ([e0bbcfa](https://github.com/szpaczyna/rpi-k3s/commit/e0bbcfaa3ef1664dab216ab13059073ea1d3da16))
* unifi memory adjustements, calibre/metallb/jacket vbump ([bd54c9a](https://github.com/szpaczyna/rpi-k3s/commit/bd54c9a10b99b8ca48b536d8369773c4c7d74ec9))
* unifi version bump ([15e0d9c](https://github.com/szpaczyna/rpi-k3s/commit/15e0d9cd911f67c0fe1dd3e847441ad5fb17621b))
* unifi/grafana vbump ([be44db0](https://github.com/szpaczyna/rpi-k3s/commit/be44db0c1b8458ee21d7ae9bb628af8e6659b4d9))
* unifipoller ([99e2eca](https://github.com/szpaczyna/rpi-k3s/commit/99e2ecab5dd167d1f075f33af90c9a1e9ef731db))
* unifipoller version bump ([756a811](https://github.com/szpaczyna/rpi-k3s/commit/756a811846063f1505307d033c973038a13b9b8c))
* upated gitea logging configuration and redis chart update ([4a3dccf](https://github.com/szpaczyna/rpi-k3s/commit/4a3dccfc605157da1401a09398c488e6e10368d3))
* update prometheus version ([3f395b8](https://github.com/szpaczyna/rpi-k3s/commit/3f395b8a819100d2ad23d70cfe41e3152f7d2c94))
* updated deploy scripts with helm check and moved unused stuff ([ed11f5a](https://github.com/szpaczyna/rpi-k3s/commit/ed11f5ad3976bd1628e0ba2e11c454877e3cf62e))
* updated etcd secret, grafana labels/version, longhorn helpers images, influxdb nodeselector ([5ecacfa](https://github.com/szpaczyna/rpi-k3s/commit/5ecacfad725703cdb8deb4e35714528626f9a180))
* updated gitignore ([2a4d89a](https://github.com/szpaczyna/rpi-k3s/commit/2a4d89ab02341335ff1b07b6a1f7da4943563794))
* updated gitignore ([2e54d62](https://github.com/szpaczyna/rpi-k3s/commit/2e54d624f4489e01998caf1d9eb9152f3fc3a58d))
* updated gitignore ([3a56ecc](https://github.com/szpaczyna/rpi-k3s/commit/3a56eccba35f548b90577f6da14113c7acbd2200))
* updated longhord deploy script ([636a109](https://github.com/szpaczyna/rpi-k3s/commit/636a1096ed66cc78259d5d45d388e7705be324a0))
* updated longhorn, configured influx logging ([b2e3692](https://github.com/szpaczyna/rpi-k3s/commit/b2e36921e8e3bd802ac1e513254ae7732cf05f06))
* updated media chart ([bfe8228](https://github.com/szpaczyna/rpi-k3s/commit/bfe8228071131df24258c732b503131177b8fd96))
* updated media-secrets ([c5767b7](https://github.com/szpaczyna/rpi-k3s/commit/c5767b72266577f9fe2186160483d2384fc53884))
* updated npm packages ([84d533a](https://github.com/szpaczyna/rpi-k3s/commit/84d533a4e8481188a916b8447f82bda5eedd96c7))
* updated readme ([c5b5097](https://github.com/szpaczyna/rpi-k3s/commit/c5b50976dc06a5cfe857db871ab326f27dafdd6b))
* updated readme ([0b92b44](https://github.com/szpaczyna/rpi-k3s/commit/0b92b44a7609064e0d291f62155f57bfa74015e9))
* updated readme and removed pure yamls for www site ([2d04150](https://github.com/szpaczyna/rpi-k3s/commit/2d041508e76023ad50dd664c79e88414e73d5950))
* updated script for checking temperature ([15968e1](https://github.com/szpaczyna/rpi-k3s/commit/15968e1726ce844d93cc091e791cfad525811a57))
* updated values ([0661b2c](https://github.com/szpaczyna/rpi-k3s/commit/0661b2ca54fdd3401ac5791243abc96072f30fe7))
* upgarde nginx-ingress-controller to 1.10 ([c691eea](https://github.com/szpaczyna/rpi-k3s/commit/c691eea301d7c4b48b6c591a55c4f93939d803f1))
* upgrade plan to 1.29.2 ([9599f24](https://github.com/szpaczyna/rpi-k3s/commit/9599f241454be55c559eaba4e55cd86114b3f410))
* upgrade system upgrade controller, event exporter, ping exporter and longhorn ([dddeab4](https://github.com/szpaczyna/rpi-k3s/commit/dddeab4551f1f5ac8f52bbfc34bcf6a978f6c649))
* upscale coredns ([ff0bf05](https://github.com/szpaczyna/rpi-k3s/commit/ff0bf054efa2eba55256e4e527460e91981200da))
* use quay registry for node-exporter ([9447503](https://github.com/szpaczyna/rpi-k3s/commit/94475035d206b816a90c55d006e76906e6145c4e))
* value for busybox image ([50d202d](https://github.com/szpaczyna/rpi-k3s/commit/50d202dd959ab0c92ada4fb0cbb482db775a5f6a))
* values file for cert-manager ([68edbd9](https://github.com/szpaczyna/rpi-k3s/commit/68edbd9717b2824746a2ac2e8c25e3cfc1891d44))
* vaultwarden version bump ([ae2b16f](https://github.com/szpaczyna/rpi-k3s/commit/ae2b16f618b3dc57262dcb1f0563990df05b78ec))
* version bumps and removed pvc for bitwarden ([d3ba94f](https://github.com/szpaczyna/rpi-k3s/commit/d3ba94fa776cdced068e542e47bae2a284529362))
* version checker and kanbord version bump ([f286e63](https://github.com/szpaczyna/rpi-k3s/commit/f286e63a690769e1a79bbc2f1fabb113e11e0c69))
* version checker chart secret template update ([18927f7](https://github.com/szpaczyna/rpi-k3s/commit/18927f7d2a36d4747bc130145d73f052f7b8ac3a))
* version checker helm chart update, cert-manager vbump ([a90843e](https://github.com/szpaczyna/rpi-k3s/commit/a90843e6c96050cbf8aacd0b800828c9a2141a53))
* version checker helm chart update, gitea vbump, cert-manager vbump ([a968ffe](https://github.com/szpaczyna/rpi-k3s/commit/a968ffe5b951376eb879765bf5fde683ddef4fcc))
* version checker with ghcr support ([0bc6461](https://github.com/szpaczyna/rpi-k3s/commit/0bc6461080325a5ad3d1f8fe0c21fc1d292fddc2))
* version-checker chart version bump ([5d9fe4d](https://github.com/szpaczyna/rpi-k3s/commit/5d9fe4d3adbb7ae1934b8e1113eaef483eba9cf4))
* version-checker upgrade ([3f91a2d](https://github.com/szpaczyna/rpi-k3s/commit/3f91a2d7e7e51fe52021b946e1789a3d6932127d))
* version-checker values ([d4505e5](https://github.com/szpaczyna/rpi-k3s/commit/d4505e52732cebb95d7cdb62ac8f9783619f91d1))
* versions bump ([afac5cc](https://github.com/szpaczyna/rpi-k3s/commit/afac5cce6d8cff723ce52e6ec4ab6f8fbe0f434e))
* versions bump, moved to other image source ([7981c88](https://github.com/szpaczyna/rpi-k3s/commit/7981c88e6f531559fb08f6e1982b6f089509b077))
* whoop metrics helm chart and dashboards ([61866fe](https://github.com/szpaczyna/rpi-k3s/commit/61866fe380ce43b5df2d7f07b7688402fefe7a36))
* whoops database for testing ([89f5a0f](https://github.com/szpaczyna/rpi-k3s/commit/89f5a0fcdc608c1184ef075383fe0f3e4fc4b222))
* www site to helm chart ([f582429](https://github.com/szpaczyna/rpi-k3s/commit/f582429750c618559dfbdeb880bad0f98306fa0f))
* x509 certificate exporter helm chart ([de90848](https://github.com/szpaczyna/rpi-k3s/commit/de90848dfb89fe628e69891cfeaaa699ffa4c797))
* x509-certificate-exporter vbump ([de99a5a](https://github.com/szpaczyna/rpi-k3s/commit/de99a5a6a09f7e05e996b5e7bc8a6edd33c21b2d))


### Bug Fixes

* another attempt to fix gha ([c075a4a](https://github.com/szpaczyna/rpi-k3s/commit/c075a4aeb53b441d974b9b291d86be2eca7ff6f9))
* another attempt to fix gha ([a43c820](https://github.com/szpaczyna/rpi-k3s/commit/a43c8207baefbba43494f033c998b5336c1145ec))
* another attempt to fix gha ([bd83a63](https://github.com/szpaczyna/rpi-k3s/commit/bd83a63a0a66df1d9b6071fa43cd8b7dfb2065f1))
* another attempt to ghcr.io ([d87a1b8](https://github.com/szpaczyna/rpi-k3s/commit/d87a1b8c333d7df51f95153eebdb3960fe4d5037))
* booklore pvc annotation, gitea file ownership, transmission flood version ([6d15f46](https://github.com/szpaczyna/rpi-k3s/commit/6d15f460c9dc3c130372234024a77176a98ccbe8))
* followup tuning ([25be143](https://github.com/szpaczyna/rpi-k3s/commit/25be1439c5523b2a2bb27d6193f58e7709b4f39b))
* followup tuning ([1941f9f](https://github.com/szpaczyna/rpi-k3s/commit/1941f9fa101b3ef8342ce5522ba062681d18deb0))
* followup tuning ([80598b6](https://github.com/szpaczyna/rpi-k3s/commit/80598b6f9dca1ce0eedfdf5bc21a908c4dde9b6b))
* followup tuning ([fc9410c](https://github.com/szpaczyna/rpi-k3s/commit/fc9410caa16f506292c68e0bdf6f9449797d48f3))
* followup tuning ([ddf1817](https://github.com/szpaczyna/rpi-k3s/commit/ddf1817e252bc357a9901a2c9845f0da95b1a60f))
* increased helm chart test timeout ([bd5bb54](https://github.com/szpaczyna/rpi-k3s/commit/bd5bb54bcb5747375069bf48552f74552a5a3b1f))
* kube-linter ignore tuning ([d890c19](https://github.com/szpaczyna/rpi-k3s/commit/d890c19e530b762f1147954e0cdda54fb6b6f7c9))
* kube-linter tuning ([cf26846](https://github.com/szpaczyna/rpi-k3s/commit/cf26846761ad322effedea86f2b5996897bac6ac))
* make kubelinter happy ([674bc1d](https://github.com/szpaczyna/rpi-k3s/commit/674bc1df425f5c47059c7c6a50bf400b7098ad67))
* make shellcheck happy ([c3f174b](https://github.com/szpaczyna/rpi-k3s/commit/c3f174b6095fde79cc9852a5176363917a6d53c7))
* making linter work ([4686620](https://github.com/szpaczyna/rpi-k3s/commit/4686620d0ce6c1f9c96daa0cbc473371472e50d9))
* media stack exporters ([db4bc28](https://github.com/szpaczyna/rpi-k3s/commit/db4bc28936928242a9c7b0ceeac2806b201f5990))
* playing with releaser ([2968041](https://github.com/szpaczyna/rpi-k3s/commit/2968041a5932da4b688ef549cb0de3f1c4b1b416))
* playing with releaser ([dfb2f63](https://github.com/szpaczyna/rpi-k3s/commit/dfb2f63d2d8db4dcd6b7ebd68a9cf74008a4c978))
* playing with releaser ([00695ad](https://github.com/szpaczyna/rpi-k3s/commit/00695ad8040b337c49ed5d1262bf62529693f9dc))
* remove not needed ns files ([a59268f](https://github.com/szpaczyna/rpi-k3s/commit/a59268f6729dc22e4dcd2555ab2e4c7cf412d8be))
* remove sensitive data from pgadmin values ([49b2fdf](https://github.com/szpaczyna/rpi-k3s/commit/49b2fdf73842a9d1b023dae45460fbef5a4e992e))
* removed broken configuration ([f259682](https://github.com/szpaczyna/rpi-k3s/commit/f259682fe181541a53dae6985ff1f24fb2d1dae0))
* removed broken configuration ([56c1f66](https://github.com/szpaczyna/rpi-k3s/commit/56c1f66c9e591feb7fd271abd23b1542b5ba41d1))
* renovate setup to access ghcr.io ([7e8f4af](https://github.com/szpaczyna/rpi-k3s/commit/7e8f4af943ff9b187624367e9efe3c71aacf0cd9))
* revert 9447503 ([fc0b701](https://github.com/szpaczyna/rpi-k3s/commit/fc0b7017cdce8e85d27049f04b0ff2ce52556b3d))
* rotate dockerhub token ([910fb0c](https://github.com/szpaczyna/rpi-k3s/commit/910fb0c29c2a522904349dae60eb6f1bb6f85900))
* some chart/repo cleaning ([3651303](https://github.com/szpaczyna/rpi-k3s/commit/36513035b3f8a983abf47a40079088ee501a805f))
* tune markdownlint ([99d36d2](https://github.com/szpaczyna/rpi-k3s/commit/99d36d2731f27d6f76daf5cb7615c37dad7ba895))
* typo fix ([8fbae35](https://github.com/szpaczyna/rpi-k3s/commit/8fbae356e43e855f7760857b18cb8986fb3e94fd))
* workspace file to gititnore ([01b8d58](https://github.com/szpaczyna/rpi-k3s/commit/01b8d584086f443cbe72790916e5cc64bb23a3f1))

### [0.1.0](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.12...v0.1.0) (2025-08-05)

### Features

* a few version bumps ([4725881](https://github.com/szpaczyna/rpi-k3s/commit/47258812ac5c2002b9ab9cecf1cdc64e1051ba3a))
* add workflows perms ([5901859](https://github.com/szpaczyna/rpi-k3s/commit/5901859d681a93d423a794cb31d4524d957656f6))
* added version-checker annotation to grafana ([938036f](https://github.com/szpaczyna/rpi-k3s/commit/938036fbe82ac9583cb56fe513bd9dfb4616a33c))
* allowed ingress snippets ([83e621c](https://github.com/szpaczyna/rpi-k3s/commit/83e621cbada6a0da5acdbd3853bd7ab05f6c6733))
* bitwarden upgrade ([ece85b3](https://github.com/szpaczyna/rpi-k3s/commit/ece85b388c25e8fde0a6e6e107ab88d966a24854))
* bitwarden version bump ([914474a](https://github.com/szpaczyna/rpi-k3s/commit/914474a99217f5dd242e0eac89011e3a8065e170))
* bw version bump, updated ip for he-tunnel ([9892ca0](https://github.com/szpaczyna/rpi-k3s/commit/9892ca08c8bcf6894d205309ab94ef7eea7990b9))
* change DB url and version bumps ([c01725c](https://github.com/szpaczyna/rpi-k3s/commit/c01725c39c367b1d50f1cd12c0695e5097b1390d))
* changed lidarr image ([47fb353](https://github.com/szpaczyna/rpi-k3s/commit/47fb3534dd961fac3219208840f2c481a917fcb5))
* changed resources for unifi and gitea, bitwarden and version checker version bumps ([2a5fbaf](https://github.com/szpaczyna/rpi-k3s/commit/2a5fbaf6b4d1aec97eb3e7209464bd0a8234e343))
* changed transmission image ([a9967b1](https://github.com/szpaczyna/rpi-k3s/commit/a9967b11eb050ba784cccaccd70687d16ac5e3c6))
* cluster upgrade to 1.30, coredns upgrade, erx dhcpv6, version-checker bump ([0f6b1e2](https://github.com/szpaczyna/rpi-k3s/commit/0f6b1e2e1bbe9e9f76ff98ee2e28e379538c8e81))
* enable ingress snippets, nextcloud version bump ([d137dbb](https://github.com/szpaczyna/rpi-k3s/commit/d137dbb02491ba772c1518a4940623545425db57))
* extend prom disksize ([11c13e3](https://github.com/szpaczyna/rpi-k3s/commit/11c13e30890a9976d5de2796901b00c92925e937))
* few version bumps ([ec7b103](https://github.com/szpaczyna/rpi-k3s/commit/ec7b103462d38017c7cd79e7dc7085402f34c43e))
* few version bumps ([bfcb921](https://github.com/szpaczyna/rpi-k3s/commit/bfcb92110d8147be219999be1fbd586c7c17fe48))
* few version bumps ([4b98413](https://github.com/szpaczyna/rpi-k3s/commit/4b984135c63f7f08963bc8fdbcf45beb91b295a0))
* gitea upgrade, prometheus values upgrade ([6f07b3d](https://github.com/szpaczyna/rpi-k3s/commit/6f07b3d4f2701ef7668c02b1eba2299f25c0cbe5))
* gitea, cert-manager, grafana and cert exporter vbump ([17b0823](https://github.com/szpaczyna/rpi-k3s/commit/17b0823c9cd0724649552e47668d2e5ebab1f430))
* gitea, kanboard, local-path-provisioner, curl version bump ([83aaccc](https://github.com/szpaczyna/rpi-k3s/commit/83aacccb750433c752fcda837962aba6bf8b86ed))
* grafana version bump ([c1630f9](https://github.com/szpaczyna/rpi-k3s/commit/c1630f9fb56946519ee5981ef610fd38d9077447))
* grafana, nextcloud, local-path-provisioner, prometheus versions bump ([38dea7a](https://github.com/szpaczyna/rpi-k3s/commit/38dea7a7c75f70111efb9e15d1e28a0602e51f84))
* he.net tunnel script ([730b2be](https://github.com/szpaczyna/rpi-k3s/commit/730b2beb227d5ce1a6a2d2238eb2668236cfbda7))
* i have no clue ([1249eae](https://github.com/szpaczyna/rpi-k3s/commit/1249eae220c02fb243b53a2c3146542001ed83dc))
* ingress-nginx update, longhorn update, lpp update ([e5d13a6](https://github.com/szpaczyna/rpi-k3s/commit/e5d13a65ee35e3436629771c2601622a82ba6fcc))
* ingress-nginx, bitwarden, kanboard, longhorn csi vbumps ([2bd158f](https://github.com/szpaczyna/rpi-k3s/commit/2bd158f643a5a598db106fc3e4c5987f41138ddc))
* k3s upgrade to 1.31.5 ([7701db6](https://github.com/szpaczyna/rpi-k3s/commit/7701db620eaa4633ec1ff616a1fc3c9fff322601))
* kanboard update ([4de7142](https://github.com/szpaczyna/rpi-k3s/commit/4de7142c6316a47b84df1a9574f7f27531f8d5f2))
* kanboard/gitea version bump ([891fe72](https://github.com/szpaczyna/rpi-k3s/commit/891fe725c7abe2b1353748aefc0a78191914fdd9))
* local-path-provisioner and transmission version bumps ([592bafd](https://github.com/szpaczyna/rpi-k3s/commit/592bafdfc984b6f5fa1e2e1e9de65ce25a28f9f7))
* longhorn and version checker version bump ([e419eb4](https://github.com/szpaczyna/rpi-k3s/commit/e419eb40c1b617f293678e037d28668065a0e361))
* longhorn version bump to 1.6.1 ([639b165](https://github.com/szpaczyna/rpi-k3s/commit/639b165c0757809dad5f26908c98b5114ba5d3fa))
* media helm chart, some order ([9ac4290](https://github.com/szpaczyna/rpi-k3s/commit/9ac4290cc6c297913ca5458b05b9dfeb4cadbe25))
* media updates ([4881359](https://github.com/szpaczyna/rpi-k3s/commit/48813596aa55503a04594989e8a6d30ce1290976))
* media versions bump ([d80a562](https://github.com/szpaczyna/rpi-k3s/commit/d80a56243672f329c0347dafdd046264f147c8bb))
* metallb, bitwarden and version-checker versions bump ([8f89b0f](https://github.com/szpaczyna/rpi-k3s/commit/8f89b0f5d647f45d23d6cccdce6b6b93e4f9362e))
* metallb, ingress-nginx, version-checker vbump ([0d53ee2](https://github.com/szpaczyna/rpi-k3s/commit/0d53ee26d55732c15cc4121f62ffafe6fde745b0))
* metallb, nginx, x509-cert-exporter bumps ([7af0a07](https://github.com/szpaczyna/rpi-k3s/commit/7af0a07344e82c3a7ee639974288eda5d713fc08))
* moved from standard-version to release-please ([e713824](https://github.com/szpaczyna/rpi-k3s/commit/e7138242ce33892024ba226fbbbac2c3ca0a3786))
* nginx update ([227d9f9](https://github.com/szpaczyna/rpi-k3s/commit/227d9f9d3df3a1a264a4ff46fd0f1b54106073ba))
* nginx version bump ([95a2c0a](https://github.com/szpaczyna/rpi-k3s/commit/95a2c0a5b522d93f9693297e695c3001c22befd4))
* openweather ([0805c7c](https://github.com/szpaczyna/rpi-k3s/commit/0805c7cf3dcf680263c022dd83815647c432b0c0))
* plan for 1.33.1 vbump ([2952509](https://github.com/szpaczyna/rpi-k3s/commit/2952509582ce9fb4d74af5a422c5313059338832))
* postgres vbump ([7d1409e](https://github.com/szpaczyna/rpi-k3s/commit/7d1409eb63cdf968da32962e73ecf2b5b63d56b6))
* postgres, calibre, cert-manger, cert-exporter, unifi-poller version bump ([e2f74fd](https://github.com/szpaczyna/rpi-k3s/commit/e2f74fd0cfac4ad6fe492109c493c07ed6deffbd))
* prom and longhor vbump ([95a1294](https://github.com/szpaczyna/rpi-k3s/commit/95a12943b63f864a69dbe4500f20b2dc461c4731))
* prometheus stack update ([7d98bf7](https://github.com/szpaczyna/rpi-k3s/commit/7d98bf73a006a8b96c8bf0703cf6be57a8361034))
* prometheus upgrade to v3.0, system upgrade to 1.31.2 ([a9c8b46](https://github.com/szpaczyna/rpi-k3s/commit/a9c8b4622d1815076de2f010731f01f55b31f017))
* readme update ([3076a48](https://github.com/szpaczyna/rpi-k3s/commit/3076a48aaa0001f06263c291d6541c724a252f13))
* reformatted values ([231a3da](https://github.com/szpaczyna/rpi-k3s/commit/231a3da1f3844acd48a2d55aa49c313ad8fb5392))
* release workflows work ([92300bc](https://github.com/szpaczyna/rpi-k3s/commit/92300bc28a5497173d521fe17fb7764940d5d450))
* some transmission deployment changes ([1da12ba](https://github.com/szpaczyna/rpi-k3s/commit/1da12ba89211f2912e7149d7a137e283b96edf42))
* system_upgrade_controller vbump and cluster upgrade ([c5b7c26](https://github.com/szpaczyna/rpi-k3s/commit/c5b7c26362cbeb4caea3e067062c1a83cdc5f241))
* system-upgrade-controller upgrade ([d5135e7](https://github.com/szpaczyna/rpi-k3s/commit/d5135e78ac985d28dffce94d2805a5136a6a7f84))
* update prometheus version ([3f395b8](https://github.com/szpaczyna/rpi-k3s/commit/3f395b8a819100d2ad23d70cfe41e3152f7d2c94))
* updated deploy scripts with helm check and moved unused stuff ([ed11f5a](https://github.com/szpaczyna/rpi-k3s/commit/ed11f5ad3976bd1628e0ba2e11c454877e3cf62e))
* updated gitignore ([2a4d89a](https://github.com/szpaczyna/rpi-k3s/commit/2a4d89ab02341335ff1b07b6a1f7da4943563794))
* updated npm packages ([84d533a](https://github.com/szpaczyna/rpi-k3s/commit/84d533a4e8481188a916b8447f82bda5eedd96c7))
* updated readme ([c5b5097](https://github.com/szpaczyna/rpi-k3s/commit/c5b50976dc06a5cfe857db871ab326f27dafdd6b))
* updated readme and removed pure yamls for www site ([2d04150](https://github.com/szpaczyna/rpi-k3s/commit/2d041508e76023ad50dd664c79e88414e73d5950))
* upgarde nginx-ingress-controller to 1.10 ([c691eea](https://github.com/szpaczyna/rpi-k3s/commit/c691eea301d7c4b48b6c591a55c4f93939d803f1))
* vaultwarden version bump ([ae2b16f](https://github.com/szpaczyna/rpi-k3s/commit/ae2b16f618b3dc57262dcb1f0563990df05b78ec))
* version-checker upgrade ([3f91a2d](https://github.com/szpaczyna/rpi-k3s/commit/3f91a2d7e7e51fe52021b946e1789a3d6932127d))
* www site to helm chart ([f582429](https://github.com/szpaczyna/rpi-k3s/commit/f582429750c618559dfbdeb880bad0f98306fa0f))
* x509-certificate-exporter vbump ([de99a5a](https://github.com/szpaczyna/rpi-k3s/commit/de99a5a6a09f7e05e996b5e7bc8a6edd33c21b2d))


### Bug Fixes

* remove sensitive data from pgadmin values ([49b2fdf](https://github.com/szpaczyna/rpi-k3s/commit/49b2fdf73842a9d1b023dae45460fbef5a4e992e))
### [0.0.12](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.11...v0.0.12) (2024-04-26)


### Features

* another gitignore update ([b11d088](https://github.com/szpaczyna/rpi-k3s/commits/b11d0882141c3d6b090d75e3ef440335e405b33f))
* bitwarden version bump to 1.30.5 ([6c97043](https://github.com/szpaczyna/rpi-k3s/commits/6c97043b842c10986f7b0359e36b10c5b02107e5))
* bitwarden, gitea and cert-exporter version bump ([db87e36](https://github.com/szpaczyna/rpi-k3s/commits/db87e366bce03d98b12c9e2fe49d734d8af64216))
* change jackett image, bump exportarr version, bump metallb ([060cd43](https://github.com/szpaczyna/rpi-k3s/commits/060cd438c091a6ea5c383bf4afeda1873995a24a))
* exportarr update to v2.0.0 ([cd99508](https://github.com/szpaczyna/rpi-k3s/commits/cd99508c5432146effe5adf4b447b080fdc92f88))
* full backup postgres job ([3389464](https://github.com/szpaczyna/rpi-k3s/commits/338946425d9f618f02bb2efed987549213632a4c))
* gitea version bump ([0749697](https://github.com/szpaczyna/rpi-k3s/commits/0749697a2d22bd2f7df2a2f14b7569d6321314c8))
* grafana, nginx version bump ([06ad6a2](https://github.com/szpaczyna/rpi-k3s/commits/06ad6a24ebfc353870d6b1e494e0feecf10b4d9d))
* grafana/loki/unifi_poller version bump ([46257aa](https://github.com/szpaczyna/rpi-k3s/commits/46257aa814e24a05a9bb55d8a169db29b6437248))
* have no idea what ([1fe75a1](https://github.com/szpaczyna/rpi-k3s/commits/1fe75a199103efaf01e84e40891c68103377f5e9))
* i have no idea what changed ([371677b](https://github.com/szpaczyna/rpi-k3s/commits/371677bba93fad7129e38f0dcbadfc98e9442be3))
* ingress version bump, influxdb tune ([70c4f54](https://github.com/szpaczyna/rpi-k3s/commits/70c4f547e62612dd6342b77b8a9c6cf97e75caae))
* kanbord updated chart version ([bc0601e](https://github.com/szpaczyna/rpi-k3s/commits/bc0601ea917fa95b88ebbf6c97699134c9eb35b2))
* limit gitea api access && cleanup chart, unifi version bump, kanboard version bump, influxdb changed limits and fsync ([4fc9fa9](https://github.com/szpaczyna/rpi-k3s/commits/4fc9fa9c5ed42d8f8a42ef65d96f2e043289a374))
* longhorn bump to 1.5.3 ([25634a7](https://github.com/szpaczyna/rpi-k3s/commits/25634a76762682c8c3ddbf934d13436ec7d2e616))
* longhorn version bump to 1.6 and added killing pod feature ([1ece365](https://github.com/szpaczyna/rpi-k3s/commits/1ece3658b1acc7291b95e64b907ddd3869cab617))
* lots of stuff ([bf66364](https://github.com/szpaczyna/rpi-k3s/commits/bf66364811947e489d64272c5f5bc3ebed56176c))
* lower resources for gentoo deployment ([e4ef624](https://github.com/szpaczyna/rpi-k3s/commits/e4ef62478fda24b145f913ea3a257881cbcf27f6))
* lower resources for influxdb ([90b6c4f](https://github.com/szpaczyna/rpi-k3s/commits/90b6c4fed9d0a3a676aa864bfd0875661ca8b9e9))
* media vbumps ([1ac3e95](https://github.com/szpaczyna/rpi-k3s/commits/1ac3e95cfb02c945f57d31262817b017613b41a2))
* metallb vbump to 0.14.2 ([fd49aeb](https://github.com/szpaczyna/rpi-k3s/commits/fd49aeb8667c023d3d89631089dd6cfe5367fc1a))
* metallb verion bump ([bc83729](https://github.com/szpaczyna/rpi-k3s/commits/bc837296f8c8ea8e009f8f98be393ba1f1ab0192))
* metallb version bump ([a9fac14](https://github.com/szpaczyna/rpi-k3s/commits/a9fac14a0c13fe0ea9064ee5995a5728b44700ff))
* move gentoo to statefulset ([344c4d5](https://github.com/szpaczyna/rpi-k3s/commits/344c4d5105bdf70e4dc1cda11f213ad4317ce3b5))
* move gentoo to statefulset ([5c5d526](https://github.com/szpaczyna/rpi-k3s/commits/5c5d526f1e1b2038c852b1bef3faa256f8a2cfd3))
* nginx, grafana, readarr version bump; secrule removed from media ingress ([e6059f5](https://github.com/szpaczyna/rpi-k3s/commits/e6059f5eb3128a6230eb502304ab67c19459febf))
* node-exporter version bump ([d8f45c9](https://github.com/szpaczyna/rpi-k3s/commits/d8f45c91c270571c93bc380e2875b551ee017af9))
* package-lock recreate ([34d92cc](https://github.com/szpaczyna/rpi-k3s/commits/34d92cc3902ed76be075d2ca0914f50fcbe98092))
* package-lock recreate ([b2a0dec](https://github.com/szpaczyna/rpi-k3s/commits/b2a0decd518a0f0bf735370fabf7f5144eaef752))
* postgresql version bump to 16.2 ([d905a4e](https://github.com/szpaczyna/rpi-k3s/commits/d905a4e14e84479d562d9c49c46d74001fb20754))
* prometheus version bump ([10f6b39](https://github.com/szpaczyna/rpi-k3s/commits/10f6b39962aa066c789d4744b11e5ab9395dd47b))
* python version of moving pvc to different ns ([761bed4](https://github.com/szpaczyna/rpi-k3s/commits/761bed49ec3ccffb0e003388afff9bb4396c7eab))
* script to mirror some public repos from github ([e48f193](https://github.com/szpaczyna/rpi-k3s/commits/e48f193b731adcef53b239d9c554fc6a031dd98a))
* svg logo, postgresql version bump to 16.1, nextcloud version bump ([e5a07ee](https://github.com/szpaczyna/rpi-k3s/commits/e5a07ee02ba966caa57d4780da44e7b7ff8cb6c4))
* system upgrade controller and version checker version bumps ([38ab40a](https://github.com/szpaczyna/rpi-k3s/commits/38ab40a311367b7f40278d1b5f80a459f10cd764))
* transmission/unifi/ingress-nginx/postgres exporter version bump ([8438593](https://github.com/szpaczyna/rpi-k3s/commits/84385931d3483fca97ed6f94eb62445a46d266af))
* tuned loki querier settings ([9d3869c](https://github.com/szpaczyna/rpi-k3s/commits/9d3869c4a90ee076027c2797bdba03633eb3492a))
* unifi memory adjustements, calibre/metallb/jacket vbump ([bd54c9a](https://github.com/szpaczyna/rpi-k3s/commits/bd54c9a10b99b8ca48b536d8369773c4c7d74ec9))
* unifipoller version bump ([756a811](https://github.com/szpaczyna/rpi-k3s/commits/756a811846063f1505307d033c973038a13b9b8c))
* updated etcd secret, grafana labels/version, longhorn helpers images, influxdb nodeselector ([5ecacfa](https://github.com/szpaczyna/rpi-k3s/commits/5ecacfad725703cdb8deb4e35714528626f9a180))
* updated gitignore ([2e54d62](https://github.com/szpaczyna/rpi-k3s/commits/2e54d624f4489e01998caf1d9eb9152f3fc3a58d))
* updated gitignore ([3a56ecc](https://github.com/szpaczyna/rpi-k3s/commits/3a56eccba35f548b90577f6da14113c7acbd2200))
* updated readme ([0b92b44](https://github.com/szpaczyna/rpi-k3s/commits/0b92b44a7609064e0d291f62155f57bfa74015e9))
* upgrade plan to 1.29.2 ([9599f24](https://github.com/szpaczyna/rpi-k3s/commits/9599f241454be55c559eaba4e55cd86114b3f410))
* upgrade system upgrade controller, event exporter, ping exporter and longhorn ([dddeab4](https://github.com/szpaczyna/rpi-k3s/commits/dddeab4551f1f5ac8f52bbfc34bcf6a978f6c649))
* version bumps and removed pvc for bitwarden ([d3ba94f](https://github.com/szpaczyna/rpi-k3s/commits/d3ba94fa776cdced068e542e47bae2a284529362))
* version checker and kanbord version bump ([f286e63](https://github.com/szpaczyna/rpi-k3s/commits/f286e63a690769e1a79bbc2f1fabb113e11e0c69))
* version checker chart secret template update ([18927f7](https://github.com/szpaczyna/rpi-k3s/commits/18927f7d2a36d4747bc130145d73f052f7b8ac3a))
* version checker helm chart update, cert-manager vbump ([a90843e](https://github.com/szpaczyna/rpi-k3s/commits/a90843e6c96050cbf8aacd0b800828c9a2141a53))
* version checker helm chart update, gitea vbump, cert-manager vbump ([a968ffe](https://github.com/szpaczyna/rpi-k3s/commits/a968ffe5b951376eb879765bf5fde683ddef4fcc))
* version checker with ghcr support ([0bc6461](https://github.com/szpaczyna/rpi-k3s/commits/0bc6461080325a5ad3d1f8fe0c21fc1d292fddc2))
* version-checker chart version bump ([5d9fe4d](https://github.com/szpaczyna/rpi-k3s/commits/5d9fe4d3adbb7ae1934b8e1113eaef483eba9cf4))
* version-checker values ([d4505e5](https://github.com/szpaczyna/rpi-k3s/commits/d4505e52732cebb95d7cdb62ac8f9783619f91d1))
* x509 certificate exporter helm chart ([de90848](https://github.com/szpaczyna/rpi-k3s/commits/de90848dfb89fe628e69891cfeaaa699ffa4c797))

### [0.0.11](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.10...v0.0.11) (2023-07-12)


### Features

* a few version bumps ([294492c](https://github.com/szpaczyna/rpi-k3s/commits/294492cae8f848447231062cf3b0317a2aa35c4f))
* added default backend to nginx ([b2802b0](https://github.com/szpaczyna/rpi-k3s/commits/b2802b030a9293b974ce9da243a2fc896c845234))
* cert-manager version bump ([6093207](https://github.com/szpaczyna/rpi-k3s/commits/60932073280b4e2c6492bd84bb2dbd3291596557))
* change postgresql image to bitnami, bump gitea ([16d96b3](https://github.com/szpaczyna/rpi-k3s/commits/16d96b35299ebf6f82ee3955f3f26819f76ff2b3))
* changed piholeproxy name to short one, unifi version bump ([6da039d](https://github.com/szpaczyna/rpi-k3s/commits/6da039d6b6bd50571b9af24a5c9bb0ffb6b6a14c))
* changed succesful job limit ([066e888](https://github.com/szpaczyna/rpi-k3s/commits/066e8887347fa498a1685528603b43723cae1f2e))
* cluster upgrade to 1.26.4 ([b4c86d7](https://github.com/szpaczyna/rpi-k3s/commits/b4c86d75534d71268b16556a9a6abb41239e06ce))
* cluster upgrade to 1.26.4 ([9fb40c1](https://github.com/szpaczyna/rpi-k3s/commits/9fb40c1980cc88906678f2979db8573db2b936bb))
* event-exporter for loki ([526a421](https://github.com/szpaczyna/rpi-k3s/commits/526a42142b7e53648791398439badf9238aa9b6d))
* export apple health with workout routes into grafana ([92e349f](https://github.com/szpaczyna/rpi-k3s/commits/92e349f7f0660d35766063b98d8d02938d9b0789))
* exportarr and calibre-web version bump ([a8001fa](https://github.com/szpaczyna/rpi-k3s/commits/a8001fa02ec0bc6920a4292e9aa49886c155379d))
* exportarr vbump ([4d4aa64](https://github.com/szpaczyna/rpi-k3s/commits/4d4aa64c520e9cf38e8b19a1316c3dc266716272))
* gentoo distcc stuff ([7790485](https://github.com/szpaczyna/rpi-k3s/commits/779048584acff79184b7b8dc6d06e75b206f3164))
* gitea vbump, fix upgrade plan yaml ([9c45abb](https://github.com/szpaczyna/rpi-k3s/commits/9c45abbaec7fc290d63ad7d9fbbd6ac7cac86084))
* i have no idea ([8566de8](https://github.com/szpaczyna/rpi-k3s/commits/8566de8fabba752dd9a14bcaea551b4e5f7922b3))
* i have no idea what im commiting ([701d644](https://github.com/szpaczyna/rpi-k3s/commits/701d64411b119917e40b0da6e9a064cf7a4d64c6))
* ingress controller version bump ([c7a8d2b](https://github.com/szpaczyna/rpi-k3s/commits/c7a8d2bdcf1dd173111ec3a3340038f4b675839e))
* longhorn  version bump ([05e7754](https://github.com/szpaczyna/rpi-k3s/commits/05e77542070878c16d2614f3cdb9c9998dd82c88))
* longhorn csi vbumps ([b9d8b8c](https://github.com/szpaczyna/rpi-k3s/commits/b9d8b8c0d28ef69553b514bcf1a780135c24b363))
* media version bumps ([ed4b6da](https://github.com/szpaczyna/rpi-k3s/commits/ed4b6da4880fa2196588e7481b65c0432323908f))
* metallb version bump ([ca26538](https://github.com/szpaczyna/rpi-k3s/commits/ca265385e9607f81d139ee3f5077d040b828cd30))
* metallb version bump and backup ([f3d3931](https://github.com/szpaczyna/rpi-k3s/commits/f3d3931b39437e865dd561ce499a56e77f6e14b5))
* new helm values for prometheus ([8403bf0](https://github.com/szpaczyna/rpi-k3s/commits/8403bf0e5e07bf5732e783c419415b8809dace0f))
* nginx vbumps ([9416dd3](https://github.com/szpaczyna/rpi-k3s/commits/9416dd3aaf7f7bcd1ded5d114c62d69af1b2462b))
* nginx, bitwarden and nextcloud version bump ([c0c32f6](https://github.com/szpaczyna/rpi-k3s/commits/c0c32f6521b894b8db5812e7966d200fc8bde62f))
* npd and deploys script template ([9137a24](https://github.com/szpaczyna/rpi-k3s/commits/9137a24129b3909301ed0c4d04b0edf5c4f561d0))
* secret for dockerhub, some version bumps ([f05316d](https://github.com/szpaczyna/rpi-k3s/commits/f05316d45e7e1c81efdaf742a8aebbdac83288be))
* smth ([e1e36bc](https://github.com/szpaczyna/rpi-k3s/commits/e1e36bc995b8f622ad91bc1e860ddcecee8a6506))
* unifi version bump ([15e0d9c](https://github.com/szpaczyna/rpi-k3s/commits/15e0d9cd911f67c0fe1dd3e847441ad5fb17621b))
* upated gitea logging configuration and redis chart update ([4a3dccf](https://github.com/szpaczyna/rpi-k3s/commits/4a3dccfc605157da1401a09398c488e6e10368d3))
* upscale coredns ([ff0bf05](https://github.com/szpaczyna/rpi-k3s/commits/ff0bf054efa2eba55256e4e527460e91981200da))

### [0.0.10](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.9...v0.0.10) (2023-01-22)


### Features

* - ([2afeec6](https://github.com/szpaczyna/rpi-k3s/commits/2afeec611e63f8f108ebdf3c01b8076e0c11ab53))
* a few version bumps, script for erx node-exporter installation, updated dashboards ([dd111a4](https://github.com/szpaczyna/rpi-k3s/commits/dd111a470099c05e15981a084d9aab7061dbf1e6))
* added ansible role to update system via apt ([2fa644d](https://github.com/szpaczyna/rpi-k3s/commits/2fa644df4603ec00c0f03ec8dfd651ff0dd8bfc2))
* added lidarr, removed plex, prometheus configmap updated for keycloak ([df3cf04](https://github.com/szpaczyna/rpi-k3s/commits/df3cf040e56df678f2913895473c8fd4b9d60ddc))
* added resources and limits ([38b849f](https://github.com/szpaczyna/rpi-k3s/commits/38b849fcb44fe0e9afc18bbfc1cffaa26dcf46b5))
* annotations for metrics and grfana dasboard ([9e456fc](https://github.com/szpaczyna/rpi-k3s/commits/9e456fce260ffe28113e4449f9b5e96617e85099))
* another k8s dasbhoard ([8314e6f](https://github.com/szpaczyna/rpi-k3s/commits/8314e6f50bef0a4950aabe9ccdcf3a1308a76da0))
* another version bumps plus vpa for media pods ([dcee56c](https://github.com/szpaczyna/rpi-k3s/commits/dcee56c1b0a9d882521d9f63a89f2558b8d78553))
* bitwarden image change and bump, nc and nginx bump ([d9a4e0a](https://github.com/szpaczyna/rpi-k3s/commits/d9a4e0a3e050742afc0141fad7928372dce58a8d))
* bitwarden version bump ([d80ce20](https://github.com/szpaczyna/rpi-k3s/commits/d80ce208a74f498683179aa521bfe6fba1e9abde))
* bitwarden version bump ([0e5dffc](https://github.com/szpaczyna/rpi-k3s/commits/0e5dffc9e476d98821d6ef0e47adf1c9cebce50f))
* cert manager version bump, postgresql dashboard ([ae9a707](https://github.com/szpaczyna/rpi-k3s/commits/ae9a7077cbbd991d93e8867fa2478ec67a976ca0))
* cert-exporter version bump ([c041302](https://github.com/szpaczyna/rpi-k3s/commits/c0413024a47c4f616433858958a95b4865f12ac8))
* cert-manager version bump ([c49bc6d](https://github.com/szpaczyna/rpi-k3s/commits/c49bc6dd773b2b358d6bb085fdefc79eb44b6566))
* cert-manager version bump ([fd331af](https://github.com/szpaczyna/rpi-k3s/commits/fd331afec149c04158fee96ce531df5c341f1dc1))
* cert-manager version bump ([ac78b99](https://github.com/szpaczyna/rpi-k3s/commits/ac78b99a1241a52b3a45cac029a064e76471f481))
* certmanager version bump ([1d5c5e4](https://github.com/szpaczyna/rpi-k3s/commits/1d5c5e433d9301b0326bb91ea6b4ee348105e801))
* change particular version in SUC to stable k3s upgrade release channel ([2072f52](https://github.com/szpaczyna/rpi-k3s/commits/2072f5225831d488107d073eda6b9d96ebd74469))
* changed storage class, updated postgresql values to latest helm chart version ([c2986c2](https://github.com/szpaczyna/rpi-k3s/commits/c2986c2b5903c61d766c4b22fe3d3faa5af4d0c3))
* changes in postgres conf, unif/coredns vbump ([09a5c1b](https://github.com/szpaczyna/rpi-k3s/commits/09a5c1b6095a1eec739fe9fd49c101559ff4a2b2))
* curl version bump ([e8ad763](https://github.com/szpaczyna/rpi-k3s/commits/e8ad763c286b495bddd8189ba65bb7d5e779386c))
* dashboards update ([249f4cf](https://github.com/szpaczyna/rpi-k3s/commits/249f4cf48c98774dbf5bb3a8246a636ef05a52ae))
* disable ansible linter ([2d12d91](https://github.com/szpaczyna/rpi-k3s/commits/2d12d91adccdf6ce97961eb24055782f5ea6ad38))
* disabled not needed plex service, addedd prowlarr and readarr ([8d42d8f](https://github.com/szpaczyna/rpi-k3s/commits/8d42d8f5878c0d5cacc7594f715f326b137ac3a4))
* doing ansible, removed logstash, updated pgadmin config ([18cf684](https://github.com/szpaczyna/rpi-k3s/commits/18cf684e863e6d894f7dd63d76e1de8e290abb58))
* elasticsearch memory reconfiguration ([f480f32](https://github.com/szpaczyna/rpi-k3s/commits/f480f32f461cef71a90b68ae7f39e87def1c9ca5))
* elasticsearch version bump ([3788e92](https://github.com/szpaczyna/rpi-k3s/commits/3788e92aa0e2959186871da3b45547f05fd29aec))
* elk stack bump, change to official images: finally ([ddb0953](https://github.com/szpaczyna/rpi-k3s/commits/ddb095372099d58278932c2beb56083922626c08))
* elk stack version bump to 7.17; kube-state-metrics version bump ([1ce8b71](https://github.com/szpaczyna/rpi-k3s/commits/1ce8b718d3ecce23de03950e141e2fcfe33126d0))
* few version bumps ([2c58846](https://github.com/szpaczyna/rpi-k3s/commits/2c588462765418573f11fe1f426b6efd12156380))
* few version bumps ([c43fd32](https://github.com/szpaczyna/rpi-k3s/commits/c43fd32b90fd06c1677ccfad4bed4d6c446e2402))
* few version bumps ([e69dcd5](https://github.com/szpaczyna/rpi-k3s/commits/e69dcd5ce66822d7cb013afa7ad35e7009c5a2f4))
* few version bumps ([65224d6](https://github.com/szpaczyna/rpi-k3s/commits/65224d62620fb5f66e5f0d0c393ae62e65d47e3d))
* few version bumps ([383be74](https://github.com/szpaczyna/rpi-k3s/commits/383be7449f74fb62f718d34db67e8f2699e38735))
* few version bumps and add node selector for heimdall ([7eae91a](https://github.com/szpaczyna/rpi-k3s/commits/7eae91a45fccfe3ebb1f68a0d6493400da47e552))
* few version bumps; configurable probes for bitwarden ([d10b075](https://github.com/szpaczyna/rpi-k3s/commits/d10b075b0c8eece5b59ba492e2f1f51f369b8d11))
* gentoo distcc for compilation ([999cae7](https://github.com/szpaczyna/rpi-k3s/commits/999cae7419a3c1ffa25a38a5f717a97c63eb5ca9))
* grafana and nextcloud versions bump, prometheus config relabels to work with lens ([d6c62b6](https://github.com/szpaczyna/rpi-k3s/commits/d6c62b6519dcf927070f0ac723ce437d15c2c16d))
* grafana and prometheus version bump ([1738aa9](https://github.com/szpaczyna/rpi-k3s/commits/1738aa9f9c11f547d51e6cb5ad568bbdc0976eb4))
* grafana dashboards restored along with backup script; vericalpodautoscaler stuff ([b155646](https://github.com/szpaczyna/rpi-k3s/commits/b15564672aa9e8d8795403a684f47a59c0126551))
* grafana version bump ([90a87ad](https://github.com/szpaczyna/rpi-k3s/commits/90a87ad99700e5f85a79b472cd5690b30cc4e525))
* grafana version bump, some order in dasbhoards ([bd22141](https://github.com/szpaczyna/rpi-k3s/commits/bd2214149108dba5e8d68ae1d96893120a309145))
* grafana, calibre-web version bump ([b5c222c](https://github.com/szpaczyna/rpi-k3s/commits/b5c222c503cb09f50184a75d8c0fa3a8608cbac9))
* health data scripts and dashboard ([2aefbf3](https://github.com/szpaczyna/rpi-k3s/commits/2aefbf3b49e88540369fb0d84d5eb18826e961d2))
* heimdall dashboard ([9c993c1](https://github.com/szpaczyna/rpi-k3s/commits/9c993c1fd60d7dc5b3a5b36c79de3b5fc4a2770e))
* helm linter config updated ([2112b83](https://github.com/szpaczyna/rpi-k3s/commits/2112b8327103e2db9c2c0ca6e92c2dc128e237fa))
* helm linter config updated ([1982917](https://github.com/szpaczyna/rpi-k3s/commits/19829174e254f4ac036506f24b07cb4443a99ab7))
* i have no idea what's here ([5a6a9bc](https://github.com/szpaczyna/rpi-k3s/commits/5a6a9bc074ec10c0544990243175ceb35afc2032))
* influxdb for some internal metrics ([67ee589](https://github.com/szpaczyna/rpi-k3s/commits/67ee589ba1516927c024fbeb245d51df5965122c))
* k3s grafana status dashboard ([484acc1](https://github.com/szpaczyna/rpi-k3s/commits/484acc14db96cab2e0642ce09b0b826afa76ecb6))
* kanboard, grafana & metallb version bump ([a9e6ab5](https://github.com/szpaczyna/rpi-k3s/commits/a9e6ab5686aa9610c361613a0e2ec266fb21f2bb))
* kibana metrics ([f488325](https://github.com/szpaczyna/rpi-k3s/commits/f4883254c9d6e1ffa58a7d2e1e2a5e4f009f39e6))
* kube state metrics move to kube-system namespace, enable sharding ([3d799ed](https://github.com/szpaczyna/rpi-k3s/commits/3d799ed11f1d271f67e2c740f2f51d04c53d4f2b))
* kube-state-metrics version bump, removed broken symlink ([f49c6fc](https://github.com/szpaczyna/rpi-k3s/commits/f49c6fc97425b63ee2933b34e36eb4d7549cffa1))
* labels, nodeselector and node affinity updates ([06fc671](https://github.com/szpaczyna/rpi-k3s/commits/06fc671da48ec5ba66885cc8a83a341584340f7e))
* LE ingress class update, NC version bump ([1800559](https://github.com/szpaczyna/rpi-k3s/commits/18005594c223b6c62807c6fc2ec71da232f19bb6))
* longhorn cleanup script ([b90f483](https://github.com/szpaczyna/rpi-k3s/commits/b90f4831a6d6ab7c4ae610e9371ff4926c13cf5f))
* longhorn csi stuff version bump ([1e48794](https://github.com/szpaczyna/rpi-k3s/commits/1e487941dfae4553ebdb7dc299e2208a561c3b1e))
* longhorn csi stuff version bump ([36f31b2](https://github.com/szpaczyna/rpi-k3s/commits/36f31b2a2eb68d4e0d1b7e94bc660b91e9e064d7))
* longhorn upgrade to 1.4.0 ([e67e36f](https://github.com/szpaczyna/rpi-k3s/commits/e67e36f842444a541ca2c3bfbe7e2100bb801890))
* longhorn version bump ([f93d6b5](https://github.com/szpaczyna/rpi-k3s/commits/f93d6b5d9ba01650d014afb9abf8eb895fbab90b))
* longhorn version bump, changed images to public ones and fix labels ([74df9f9](https://github.com/szpaczyna/rpi-k3s/commits/74df9f992b0b676e66700ab423f5fe9dacd94515))
* longhorn-ui version bump and added ingress ([6a62ca5](https://github.com/szpaczyna/rpi-k3s/commits/6a62ca599cc918b05b757a1ac24fefe508421d63))
* longhorn/bitwarden/nextcloud version bump, apple health dashboard for influxdb ([c44b536](https://github.com/szpaczyna/rpi-k3s/commits/c44b536fd761fd4785076e0e3b2e3926a6f91b3e))
* making some order ([cb1aaa2](https://github.com/szpaczyna/rpi-k3s/commits/cb1aaa21587da3926fd9e5de8ce852840f95f5cd))
* merge elastic exporter to elasticsearch pod ([4de2be0](https://github.com/szpaczyna/rpi-k3s/commits/4de2be08dbc2ca1b10808fc6980a593e011346ee))
* metallb confgmap changed to crds ([18f5506](https://github.com/szpaczyna/rpi-k3s/commits/18f5506c44725d69519ad0eb3c297dc7eb3edcf4))
* metallb version bump ([d34a0af](https://github.com/szpaczyna/rpi-k3s/commits/d34a0af17e83e7b4ca1d36100600367a93522c86))
* metallb version bump ([372a3a9](https://github.com/szpaczyna/rpi-k3s/commits/372a3a9e69c7b5b21d72a797b3b5df204706c522))
* missing resources req/lim ([d585274](https://github.com/szpaczyna/rpi-k3s/commits/d585274a7d6954b91afa9e72c11d3a364bdec351))
* monitoring stack version bump ([8f5ba39](https://github.com/szpaczyna/rpi-k3s/commits/8f5ba398566143787e0b9d5b65ac1b32d0621b84))
* move images from k8s-at-home to onedr0p ([da06cb7](https://github.com/szpaczyna/rpi-k3s/commits/da06cb7a37fedc68dce7c51367f38c3c6ded4bf3))
* move prom to helm, move elk to unused ([c43e4d4](https://github.com/szpaczyna/rpi-k3s/commits/c43e4d4923251a709a009812bfbcac5a5b03822a))
* moved local-path-provisioner to helm, prom/grafana/ingress_nginx versions bump ([1093c35](https://github.com/szpaczyna/rpi-k3s/commits/1093c3586872fb7cf1d6cd1d6cd869c823cd1619))
* moved npd to proper directory ([f0b29c7](https://github.com/szpaczyna/rpi-k3s/commits/f0b29c7a8e5333dfebbb51f0b32838ed89d9abb5))
* mysql version bump to 10.5.11 ([cbeb1c8](https://github.com/szpaczyna/rpi-k3s/commits/cbeb1c867841455cfbf54f0da115e2e083f95992))
* netspeed exporter graph ([3b27c5f](https://github.com/szpaczyna/rpi-k3s/commits/3b27c5f891ce0735762d788656b5c0c5fa27827a))
* nginx controller verrsion bump ([5036d8a](https://github.com/szpaczyna/rpi-k3s/commits/5036d8a7a01e31ec422cccd51a69875c58df032f))
* nginx ingress version bump ([0bd700e](https://github.com/szpaczyna/rpi-k3s/commits/0bd700e2370b9b74885b00af8009b2e8dda73226))
* nginx logging stuff ([bc1df2d](https://github.com/szpaczyna/rpi-k3s/commits/bc1df2d35db5c1ca7c81456bb3cb97f4607e5671))
* nginx version bump ([9c5c98d](https://github.com/szpaczyna/rpi-k3s/commits/9c5c98d5c1a791c26ea941e8be1daaa84f0ddd43))
* nginx waf enabled and a few version bumps ([e744ce3](https://github.com/szpaczyna/rpi-k3s/commits/e744ce38b7c988d4d41c8f9093db36eddb19e92b))
* node exporter version bump ([3fda146](https://github.com/szpaczyna/rpi-k3s/commits/3fda146f7da097ad00c636c80b1f865ae778a0ab))
* node exporter, sonarr version bump | nextcloud fix for update ([7137281](https://github.com/szpaczyna/rpi-k3s/commits/713728178c0f6c8df8e2291c3385749df62b9dbb))
* npd added, bitwarden, kanboard, longhorn versions bump ([787af2a](https://github.com/szpaczyna/rpi-k3s/commits/787af2a68b2ef200f3b7df6e18428f0d306debd9))
* photprism ([0333fc1](https://github.com/szpaczyna/rpi-k3s/commits/0333fc1088fadfaa3308e9e81b2143f1dd007a1b))
* postgres and redis images update ([851d0ef](https://github.com/szpaczyna/rpi-k3s/commits/851d0efeb6f4920496e03742bf9826c5a9a8a196))
* postgres pgpass and backup jobs updated with new service name ([c9efe70](https://github.com/szpaczyna/rpi-k3s/commits/c9efe70602c1afe4cace4703d9649589b075922b))
* prom and nginx version bump ([f3d5197](https://github.com/szpaczyna/rpi-k3s/commits/f3d5197251700c28242566e120e3e3c455864449))
* prom exporter for influxdb ([44946a5](https://github.com/szpaczyna/rpi-k3s/commits/44946a5cbd19fbb33e08ff8ca89000f4e1e9ba1d))
* prometheus and grafana version bumps ([f63006b](https://github.com/szpaczyna/rpi-k3s/commits/f63006b74c7889f1011f8212109782dd4fbd7dfd))
* proxy for external pihole ([99f9f21](https://github.com/szpaczyna/rpi-k3s/commits/99f9f2109eb335771ce6295327f5f955efc2afe3))
* radarr/sonarr exporters and grafana dasbhoard ([b28ff16](https://github.com/szpaczyna/rpi-k3s/commits/b28ff16232d5dc4678983e01af8fd542c11b1ca0))
* removed replica ([6b0fe2c](https://github.com/szpaczyna/rpi-k3s/commits/6b0fe2c9842f547d7d202272ab42748ffb2f432e))
* reorder, reorder and reorder ([9a0701c](https://github.com/szpaczyna/rpi-k3s/commits/9a0701ccf31c566b1b529090daf7f6049bc61fcd))
* reorganization ([3676c68](https://github.com/szpaczyna/rpi-k3s/commits/3676c68a0d5c6e425d31e54eaaf4bfba7ede4dc5))
* repo reorganization and kustomize ([6e1f47f](https://github.com/szpaczyna/rpi-k3s/commits/6e1f47f15b858829de0ac410b83cbf9c2487d8c8))
* repo reorganization and kustomize ([e5fb0ad](https://github.com/szpaczyna/rpi-k3s/commits/e5fb0ad6540bcf1dbb6388d0f7f47c8003c074b3))
* resources requests and limits ([046d1b2](https://github.com/szpaczyna/rpi-k3s/commits/046d1b2a75ede6eef5acc7a9ea132be650236826))
* scaled down longhorn csi replicas, move unifi serice to ViP ([6fc444d](https://github.com/szpaczyna/rpi-k3s/commits/6fc444dba4dade5e1dd83cf5204bba77920952f2))
* script to mirror some interesting repos ([111a745](https://github.com/szpaczyna/rpi-k3s/commits/111a745601c8365d4312a8008874ed38f5b4b696))
* small ingress adjustement ([2bd1dc0](https://github.com/szpaczyna/rpi-k3s/commits/2bd1dc008d8ac1972b43b552e8093ae04ea41cc3))
* some additional datasources ([00c17c2](https://github.com/szpaczyna/rpi-k3s/commits/00c17c20dab78724f543784ae7f1db02999ab0d2))
* some scripts to load health data from iphone to influxdb ([5e93baa](https://github.com/szpaczyna/rpi-k3s/commits/5e93baac7266fec154a49a74321f30164ed8adb7))
* some useful kube usage scripts ([fb74f28](https://github.com/szpaczyna/rpi-k3s/commits/fb74f2803bbe06825de7123d43de15932e740923))
* temperature dashboard ([114e978](https://github.com/szpaczyna/rpi-k3s/commits/114e9781651484f1cd6bd52df1eff9e45981aebd))
* transmission curl version bump ([a249d8c](https://github.com/szpaczyna/rpi-k3s/commits/a249d8c759eb315105db87a95c1b38b27f4c537c))
* unifi controller version bump ([e0bbcfa](https://github.com/szpaczyna/rpi-k3s/commits/e0bbcfaa3ef1664dab216ab13059073ea1d3da16))
* unifi controller version bump ([4efb509](https://github.com/szpaczyna/rpi-k3s/commits/4efb5093a99eeaa1f78a3a58c2f0d9535e52ea60))
* unifi dashboards ([7af6ed4](https://github.com/szpaczyna/rpi-k3s/commits/7af6ed426ecc9e6156b2edebe18309b6eee377c9))
* unifi version bump, some changes in nextcloud values ([6c36db1](https://github.com/szpaczyna/rpi-k3s/commits/6c36db1bd2f8d3182933a71afbef15ae827ca94f))
* unifi/grafana vbump ([be44db0](https://github.com/szpaczyna/rpi-k3s/commits/be44db0c1b8458ee21d7ae9bb628af8e6659b4d9))
* updated deploy script with version ([d1964d2](https://github.com/szpaczyna/rpi-k3s/commits/d1964d2e934d257ac9ff687f16d69f998b1764aa))
* updated gitignore ([1177144](https://github.com/szpaczyna/rpi-k3s/commits/1177144106f59cfa3fbd5afb42cf1bb423c7c123))
* updated gitignore ([b0c605d](https://github.com/szpaczyna/rpi-k3s/commits/b0c605d23e9d014562d532f31b8265948929fb9e))
* updated gitignore ([304c666](https://github.com/szpaczyna/rpi-k3s/commits/304c66633af7cea1329160ad52527d5b6b9a28d6))
* updated readme ([7e80f20](https://github.com/szpaczyna/rpi-k3s/commits/7e80f200417b05445b0df4f464808d36f1b301fb))
* updated script for checking temperature ([15968e1](https://github.com/szpaczyna/rpi-k3s/commits/15968e1726ce844d93cc091e791cfad525811a57))
* versions bump ([afac5cc](https://github.com/szpaczyna/rpi-k3s/commits/afac5cce6d8cff723ce52e6ec4ab6f8fbe0f434e))
* versions bump, moved to other image source ([7981c88](https://github.com/szpaczyna/rpi-k3s/commits/7981c88e6f531559fb08f6e1982b6f089509b077))
* x509 cert exporter version bump ([fc5f0ec](https://github.com/szpaczyna/rpi-k3s/commits/fc5f0ec07dcf6c84ae58af995953e565ce9fa915))
* x509 cert exporter version bump ([8d23382](https://github.com/szpaczyna/rpi-k3s/commits/8d23382791dcea69b6034bc9a0edcf279fec9144))


### Bug Fixes

* ansible lint ([c80e2fc](https://github.com/szpaczyna/rpi-k3s/commits/c80e2fce25774ff3b45b28fa6db90d158165f73c))
* change curator confimpag filename according to standard ([f31f3ec](https://github.com/szpaczyna/rpi-k3s/commits/f31f3ec4d925f912d8957dba55264ea5e0c86fb5))
* change nodeselector label for cert-exporter ([c5a739e](https://github.com/szpaczyna/rpi-k3s/commits/c5a739eab5c862d7e27c9da9a7a7fc69e43f4e97))
* changed unifi controller to hostNetwork ([1f03100](https://github.com/szpaczyna/rpi-k3s/commits/1f03100be5d4ac7d8046eda1e7e88b8805346c8c))
* fix, fix, fix ([f182313](https://github.com/szpaczyna/rpi-k3s/commits/f182313037bb11733ce08a0b9082068b64e992e2))
* github actions reconfiguration ([07ae234](https://github.com/szpaczyna/rpi-k3s/commits/07ae234f260698082703195ca3617ce0b50a978a))
* gzipped node_full dashboard json ([f617127](https://github.com/szpaczyna/rpi-k3s/commits/f61712743b8f8a733c32e9b2d1bcce30d7a1933b))
* i don't even remember what ([8bfb9e0](https://github.com/szpaczyna/rpi-k3s/commits/8bfb9e0ab9d194a1367e769c88cdefbd1a74b45f))
* i have no idea what im commiting ([c6177fa](https://github.com/szpaczyna/rpi-k3s/commits/c6177fa1d82f0d4505a7df307150f36a178263ba))
* labels updated to new standard ([c4ec46b](https://github.com/szpaczyna/rpi-k3s/commits/c4ec46be9da2bc61a380d869766c34b726d89aad))
* linter, linter, linter, moved wip dir up ([5d8936c](https://github.com/szpaczyna/rpi-k3s/commits/5d8936c68ecc6d136f4bb99eed5979ba162b9ac2))
* linter, linter, linter, moved wip dir up ([fade009](https://github.com/szpaczyna/rpi-k3s/commits/fade009c521c6b74238eaf88cf6021506e9e95b3))
* move helm charts to helm directory ([6c1fcc3](https://github.com/szpaczyna/rpi-k3s/commits/6c1fcc39d7dff680b40737ced03ffda64d5e1cff))
* npm security stuff ([96ae0d7](https://github.com/szpaczyna/rpi-k3s/commits/96ae0d7c53066b5f0c0ea301810719e66d1a6148))
* removed empty line ([097f9de](https://github.com/szpaczyna/rpi-k3s/commits/097f9deeab9b96bb91e452b82eb347a3871babeb))
* removed kube usage scripts ([9f4da83](https://github.com/szpaczyna/rpi-k3s/commits/9f4da83ff22d67d9d9d590b7882373242bf84457))
* restore deleted values ([1d12604](https://github.com/szpaczyna/rpi-k3s/commits/1d1260443222c0b3da46dd1bb4682cc0322e0e8d))
* small adjustements ([40cf417](https://github.com/szpaczyna/rpi-k3s/commits/40cf417440fb9b65386688f261938e1328634602))
* yammlint typo in package.json ([bcc3732](https://github.com/szpaczyna/rpi-k3s/commits/bcc37324725d85ab3402c707849d830bc2ba1f27))

### [0.0.9](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.8...v0.0.9) (2021-06-19)


### Features

* jsonlint in makefile, labels in grafana and speedtest, services fix in elastic shards config ([7f6de4e](https://github.com/szpaczyna/rpi-k3s/commits/7f6de4edefd6ba9b4698bc8cbcc4180e205767f2))
* media center ([160442a](https://github.com/szpaczyna/rpi-k3s/commits/160442ae01e43da4fb06a802c5af67eda2ad525f))
* metallb version bump, www labels added ([4a8a680](https://github.com/szpaczyna/rpi-k3s/commits/4a8a680cb5dd2905f78c2c5232d0c3935f4d6a85))
* postgres backups ([328a3ff](https://github.com/szpaczyna/rpi-k3s/commits/328a3ff888264ab247e40f6f31b307ae5c5a2b42))
* samba changes with new pvc ([ebe592b](https://github.com/szpaczyna/rpi-k3s/commits/ebe592b52abba9d9f3b482407a59027910238845))
* some order with elk stack; divide single deployment to many; change elasticsearch to statefulset ([aaac403](https://github.com/szpaczyna/rpi-k3s/commits/aaac40341fc53b032b3b2ad8bee8c973dd292547))
* transmission with flood, fixed postgres backup jobs ([018ff5a](https://github.com/szpaczyna/rpi-k3s/commits/018ff5a7d1a95db7db791e4c2eaf4877af816f52))


### Bug Fixes

* calibre-web image tag ([370d451](https://github.com/szpaczyna/rpi-k3s/commits/370d451ad40368e19be424f5d723d962a70fb9c5))
* change pull policy ([7965161](https://github.com/szpaczyna/rpi-k3s/commits/7965161360624edc414990c751cfc657cb23462b))
* image typo ([b695577](https://github.com/szpaczyna/rpi-k3s/commits/b6955778ef26c512c2e00aaf60bdc064b72f4906))
* prometheus labels ([822ae42](https://github.com/szpaczyna/rpi-k3s/commits/822ae42ff06efafdecaaa9bb74a13aa2029b52b5))
* readme update ([2df43cd](https://github.com/szpaczyna/rpi-k3s/commits/2df43cd1b69d778211f46da20ba939cdc962b6a5))
* revert to local image ([26278d8](https://github.com/szpaczyna/rpi-k3s/commits/26278d8f8f5080538ff4a618f0abf98f04234045))
* syntax typo ([a9809f3](https://github.com/szpaczyna/rpi-k3s/commits/a9809f38d683ae8b20b8810260400bca35ccafa6))
* version-checker values polished; namespace file for nfs ([72bed9e](https://github.com/szpaczyna/rpi-k3s/commits/72bed9e9a802541d02545a0091a6c00e95155ff3))

### [0.0.8](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.7...v0.0.8) (2021-06-12)


### Features

* added another cluster to prometheus ([5f5c0aa](https://github.com/szpaczyna/rpi-k3s/commits/5f5c0aa6680fbfa2c2c86ea934a1cfad86f07177))
* ansbile stuff ([92acd4c](https://github.com/szpaczyna/rpi-k3s/commits/92acd4c6e7a3bf580c7e2d0cab1c5b26acdc94e9))
* calibre-web ([72e0e0b](https://github.com/szpaczyna/rpi-k3s/commits/72e0e0b4d6c92700141ac1f8df0c5032546756e9))
* change images to dockerhub / kanboard version dump ([29f347f](https://github.com/szpaczyna/rpi-k3s/commits/29f347f2347e22bba900200c20119c512bebdeac))
* curl version bump ([91e46c9](https://github.com/szpaczyna/rpi-k3s/commits/91e46c96b04b6943081e5fc7a2611c4d3559e32f))
* elastic configuration alter for es gui ([4b2a746](https://github.com/szpaczyna/rpi-k3s/commits/4b2a7466f725160dca3a752b3f1f1bcbac9f6cc1))
* elastic job to create default shards template ([47e1b3f](https://github.com/szpaczyna/rpi-k3s/commits/47e1b3f7757adea997c7c2d4b0ebaf05bd99a2b2))
* elk lower shards ([49ad4de](https://github.com/szpaczyna/rpi-k3s/commits/49ad4de3920037c20d4e84cfa55e90997734f880))
* fix speedtest labels and changed to own registry ([c9f4858](https://github.com/szpaczyna/rpi-k3s/commits/c9f4858bf9ffe0b5d100541db033270ae12a665a))
* grafana bump to v8.0 ([17baeca](https://github.com/szpaczyna/rpi-k3s/commits/17baeca0dc450cd6bc464ec3c722a4224c41bd97))
* grafana cleaned unused dashboard, grafana and prometheus version bump ([b603af9](https://github.com/szpaczyna/rpi-k3s/commits/b603af96faef2eedb1b4f42a0cbdd821f4d3e12e))
* grafana dashboard for mongo ([8d4f9fc](https://github.com/szpaczyna/rpi-k3s/commits/8d4f9fcaaf7288f918acc89fa5de8f5191818cd8))
* grafana, nginx version bump, added new cluster to prometheus endpoints ([f3ce655](https://github.com/szpaczyna/rpi-k3s/commits/f3ce655f209dc13545b210e220bca470b8e114cf))
* kanboard image version bump ([d7051ff](https://github.com/szpaczyna/rpi-k3s/commits/d7051ff66c3e071597a22afb7900cc6026f7e898))
* keycloak ([7ac80a6](https://github.com/szpaczyna/rpi-k3s/commits/7ac80a61afcbf831f8576d61157946bfeb237b0a))
* merge elastic exporter to elk container ([968a593](https://github.com/szpaczyna/rpi-k3s/commits/968a59349e0186f2cf863df6fa7a06ef518ce744))
* mongo pull policy updated ([3138f31](https://github.com/szpaczyna/rpi-k3s/commits/3138f31e6d86183632cbd2e6006268c5315e02d2))
* mongo with exporter for xbrowsersync, registry ui version bump ([f2081e1](https://github.com/szpaczyna/rpi-k3s/commits/f2081e11c2d35f7027346fc7cd44694901e27cc6))
* nextcloud ([793abd1](https://github.com/szpaczyna/rpi-k3s/commits/793abd1da9f2976f35a0f4f89d28af77759cff11))
* prometheus metrics for longhorn ([7c18321](https://github.com/szpaczyna/rpi-k3s/commits/7c18321f9936398e413afb408086f4fa1a438764))
* readme project name update ([5dd8580](https://github.com/szpaczyna/rpi-k3s/commits/5dd8580d5c226762bf081dbb9fba20811d72e3a3))
* removed classical LB from metallb ([b2fe57b](https://github.com/szpaczyna/rpi-k3s/commits/b2fe57b00813cbebbf6cbee5aedbf18b2a847117))
* some order with grafana dashboards ([bff9c71](https://github.com/szpaczyna/rpi-k3s/commits/bff9c716ac2034a3d116894859921dd2e2cd4ae8))
* unifi dashboards and updated config for postgre and ubooquity, grafana version bump plus some additional plugins added ([5c4139e](https://github.com/szpaczyna/rpi-k3s/commits/5c4139efef3e3f085a2992407c2d59519ea48a13))
* unifi version bump and move poller to the same container ([d4927d9](https://github.com/szpaczyna/rpi-k3s/commits/d4927d9977c3ec43fbcc8d62e8d8a77cae326100))
* xbrowsersync setup ([848cfea](https://github.com/szpaczyna/rpi-k3s/commits/848cfea09fcb4e1ac29946fb27caf666ac20499a))


### Bug Fixes

* adjust postgres replicas and prometheus retention ([d9af3e6](https://github.com/szpaczyna/rpi-k3s/commits/d9af3e6da42dd820be12793fe716c208781dd4b5))
* calibre-web image tag ([370d451](https://github.com/szpaczyna/rpi-k3s/commits/370d451ad40368e19be424f5d723d962a70fb9c5))
* dependabot alert ([d1a150c](https://github.com/szpaczyna/rpi-k3s/commits/d1a150ceeaf8d095b0efa687c1187355ea3585a3))
* dependabot alert v2 ([9fe60e8](https://github.com/szpaczyna/rpi-k3s/commits/9fe60e84709c73795481b2bdb492261e48c07873))
* github security advisor ([8363b73](https://github.com/szpaczyna/rpi-k3s/commits/8363b735e3c6bd74141982333c85d28bbb49248b))
* pre-commit-hooks and some additional encryption ([7ec70b7](https://github.com/szpaczyna/rpi-k3s/commits/7ec70b725808184a224ff184327b0ecd4d7d06fe))
* readme update ([e423945](https://github.com/szpaczyna/rpi-k3s/commits/e4239456a07688ab33ae122c909b40c945091263))
* removed nextcloud pure yamls, move gitlab values to different tree ([8419378](https://github.com/szpaczyna/rpi-k3s/commits/84193785a950d188ef0a9c163c34bdbe490c71c4))

### [0.0.7](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.6...v0.0.7) (2021-05-08)


### Features

* ansible usercfg.txt update, kanboard/bitwarden charts updated ([0d9a98f](https://github.com/szpaczyna/rpi-k3s/commits/0d9a98f67d3d137ff95ff546ba9c5619b77e8a18))
* bitwarden migrated to external postgres, readme updated with obfuscated values ([d053355](https://github.com/szpaczyna/rpi-k3s/commits/d0533552f9b850a2ce316a470cd05639df23c5ea))
* cockroach version bump and remove ingress in favour of service ([eb0462f](https://github.com/szpaczyna/rpi-k3s/commits/eb0462f8e681df8535da5662ae1cfcdb0b1ddb78))
* completly rewritten gitea uses now statefulset, configuration is also simpler ([8625830](https://github.com/szpaczyna/rpi-k3s/commits/8625830c6f95796e455d3a307fb70478e5e4b829))
* downscale csi-* replicas to 1 ([8da87f4](https://github.com/szpaczyna/rpi-k3s/commits/8da87f4286e7d7c2176b9134cea190cf81430a22))
* dsada ([97bb0cd](https://github.com/szpaczyna/rpi-k3s/commits/97bb0cdcd1aeee0cd32f27c71248705420755ded))
* filebeat version bump, changed storage provider ([bf44257](https://github.com/szpaczyna/rpi-k3s/commits/bf44257876c04c5f65ebafbea27f7bc41826983e))
* gitea cache changed to redis, changes in init containers (missing directories) ([03c113e](https://github.com/szpaczyna/rpi-k3s/commits/03c113edac412c450bb3f0a5c33935dc399668ee))
* grafana and bitwarden version bump ([dbd9942](https://github.com/szpaczyna/rpi-k3s/commits/dbd9942296813110f58a35e8e151191a75888eb0))
* grafana version bump ([22ae977](https://github.com/szpaczyna/rpi-k3s/commits/22ae977af016b2ce093f51e9ef37e8a6402fc0d2))
* grafana/prometheus versions bump, changed storage provider and small update on deploy/teardown scripts ([40c12ac](https://github.com/szpaczyna/rpi-k3s/commits/40c12acf9b16da75fc5086be8921847aaa96f832))
* kubernetes dashboard splitted ([8935ef1](https://github.com/szpaczyna/rpi-k3s/commits/8935ef1dc54d13ac96f6c9579a54a9bb5b6eda59))
* linter on scripts ([5ef8b04](https://github.com/szpaczyna/rpi-k3s/commits/5ef8b04d0b8f17fb14768c3c33c8d447ab810c4f))
* logstash polishing ([bd33316](https://github.com/szpaczyna/rpi-k3s/commits/bd33316f8236e6ee2ebb9add0f573c6e97506d1d))
* logstash polishing v2 ([933581b](https://github.com/szpaczyna/rpi-k3s/commits/933581b40a59daa6708bbe4f8abcc42379fbab53))
* longhorn version bump ([8ad2917](https://github.com/szpaczyna/rpi-k3s/commits/8ad2917345a12024774686aa433b81c85a3d31f2))
* memcached update… again ([56e9c0d](https://github.com/szpaczyna/rpi-k3s/commits/56e9c0ddcb1450449ec96357b9d70edf441fc6c9))
* migrated kanboard and bitwarden to external db provided by postgres-operator from zalando ([e874a8d](https://github.com/szpaczyna/rpi-k3s/commits/e874a8d4aa0a3cac62b0092e1aae5e7d1279a07e))
* migrated kanboard to postgresql ([c4395e0](https://github.com/szpaczyna/rpi-k3s/commits/c4395e0b7093d4abd14878c6fcb717d0d9cbff3d))
* move some stuff to longhorn storageclass ([053501d](https://github.com/szpaczyna/rpi-k3s/commits/053501dd6979e16431bb903259f7dae4cc8d4c48))
* nginx version bump and robots, linted yamls ([5baf997](https://github.com/szpaczyna/rpi-k3s/commits/5baf997a3e19069fae197754a29963a233b0d213))
* own samba image ([bebbeac](https://github.com/szpaczyna/rpi-k3s/commits/bebbeac395333f191db83c883b23f6a444e2a6b9))
* personal website version bump, added change namespace to deploy/teardown scripts ([7e45d21](https://github.com/szpaczyna/rpi-k3s/commits/7e45d217251554ada911b13ab3928345ec74ee5f))
* postgres instance ([acb076f](https://github.com/szpaczyna/rpi-k3s/commits/acb076f395adb1f0f82c07974c84f333aa08ea4d))
* remove docker as it was moved to different repo ([6b6633e](https://github.com/szpaczyna/rpi-k3s/commits/6b6633eb40dea54c8f9a93612fe010ca2933a31c))
* remove ipv6 from motd since i'm resigning from this ([ef3218f](https://github.com/szpaczyna/rpi-k3s/commits/ef3218f26d55807aade8ef49d8453ab440217832))
* remove kanboard hpa ([6818044](https://github.com/szpaczyna/rpi-k3s/commits/6818044a02ce97fdafb265b9ae636f7e3f2590e4))
* removed commitizen ([4a86b4c](https://github.com/szpaczyna/rpi-k3s/commits/4a86b4c557972b4929a61165d3e58fed0b5116c7))
* removed ubooquity hpa, changed storage provider and real books storage ([4d536e3](https://github.com/szpaczyna/rpi-k3s/commits/4d536e39f32c80864e8ca24664c79fd845978d09))
* second logstsh pipeline for sshd ([b58e86c](https://github.com/szpaczyna/rpi-k3s/commits/b58e86c45a7ba02a99609752fb08184de7e97862))
* some repo order and fix ansible system role ([268ab2b](https://github.com/szpaczyna/rpi-k3s/commits/268ab2b41a679c06beca927bfdfbd75a1c564276))
* split big yamls into multiple ([632635b](https://github.com/szpaczyna/rpi-k3s/commits/632635b68098cd0e60f2eb911123537f8adad375))
* system upgrade controller ([2319bcb](https://github.com/szpaczyna/rpi-k3s/commits/2319bcbe33d95839f5a017a01adfad4b6b075c93))
* system upgrade controller after linting ([83663a7](https://github.com/szpaczyna/rpi-k3s/commits/83663a7d577e10f81b228f57d5f24721a804e413))
* to many changes to describe, my bad ([4a5b14b](https://github.com/szpaczyna/rpi-k3s/commits/4a5b14b2b0a696640df1e9b427c0f9c6a70b9435))
* unifi poller version bump and encrypted secret ([d2a02c0](https://github.com/szpaczyna/rpi-k3s/commits/d2a02c007949294e11a0eab4fbcb0fc44ae79d71))
* updated npm packages ([aaad245](https://github.com/szpaczyna/rpi-k3s/commits/aaad245e7c77942ed7db509055726fea0cd0b0a1))
* updated readme and site, added thanks ([ef60efe](https://github.com/szpaczyna/rpi-k3s/commits/ef60efeccc0fdb17da54a3508378d08288b0dcab))
* velero, letsencrypt, nginx, unifi poller version bumps ([0e752d3](https://github.com/szpaczyna/rpi-k3s/commits/0e752d3e961891286ff24c466421ef1b067d2fff))
* velero, letsencrypt, nginx, unifi poller version bumps ([d3ecc23](https://github.com/szpaczyna/rpi-k3s/commits/d3ecc235e51cfc239f834dc0fe9076dfab455a5f))


### Bug Fixes

* bitwarden hpa and pvc ([5e56afa](https://github.com/szpaczyna/rpi-k3s/commits/5e56afaacaedfc8cccc4aa87fe9efffd408684e7))
* gitea init containers and kanboard configuration ([2ead9e7](https://github.com/szpaczyna/rpi-k3s/commits/2ead9e7cafb8701ae240c905e7bf61d09f809382))
* linter again, damn ([3bc549b](https://github.com/szpaczyna/rpi-k3s/commits/3bc549b4e69076f0e48cb3790f985059179126b9))
* linter again, damn ([0d6d8c5](https://github.com/szpaczyna/rpi-k3s/commits/0d6d8c57b8cd24344896cab470a0a23b52207947))
* linting (again…) ([06e1d14](https://github.com/szpaczyna/rpi-k3s/commits/06e1d1497c9ebde74e7140d008ea80ee64444241))
* playing with logstash, again… ([0a14607](https://github.com/szpaczyna/rpi-k3s/commits/0a14607d1a4705c6c348573dc7722d1cc32083a6))
* prometheus node affinity/topology ([90d23f6](https://github.com/szpaczyna/rpi-k3s/commits/90d23f6ac3c12b4660d1941a4da5e12ad2423898))
* reorder local-path path ([5d11566](https://github.com/szpaczyna/rpi-k3s/commits/5d11566e63359dcc56d314521ed56adc9ddd608c))
* some linting stuff and readmes ([eac44a2](https://github.com/szpaczyna/rpi-k3s/commits/eac44a2f1a2a5ecb370b503eeab3fd26b3a50d05))
* typo in logstash configmap ([95cb559](https://github.com/szpaczyna/rpi-k3s/commits/95cb559f07397d9638a6c5bc96af97a5287ea485))
* updated secrets ([95e0c7d](https://github.com/szpaczyna/rpi-k3s/commits/95e0c7d4bc7aeaa591efd8a84730e7ccc3a01a09))
* vpn adjustements ([afbce87](https://github.com/szpaczyna/rpi-k3s/commits/afbce87734588206a89ae67d29c0b4f4f9710f16))

### [0.0.6](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.5...v0.0.6) (2021-04-02)


### Features

* ansible base setup ([ac5c06c](https://github.com/szpaczyna/rpi-k3s/commits/ac5c06c87788b600d010761195d7d9bb6d8bb4a7))
* ansible base setup fix ([05b64ed](https://github.com/szpaczyna/rpi-k3s/commits/05b64edbe36d7fde50d4030324a0872ebe5da0e1))
* ansible for pihole, pihole related change in metallb and filebeat version bump ([272e081](https://github.com/szpaczyna/rpi-k3s/commits/272e0812737d6276299951892af5489eb4baf900))
* logstash for pihole, kibana ssl with basic auth ([f53ddee](https://github.com/szpaczyna/rpi-k3s/commits/f53ddeecad8142c5ac6c4ac4a4ae7cd28be5e879))
* logstash proper pihole configuration ([e9df77d](https://github.com/szpaczyna/rpi-k3s/commits/e9df77d86a48a1f3236a6efe582d92d1e78a2fcc))
* playing with github workflows ([05a3c33](https://github.com/szpaczyna/rpi-k3s/commits/05a3c334fff07c622f60e2bb565820010bab6168))
* playing with github workflows v3213213132.233425569370 ([e79efeb](https://github.com/szpaczyna/rpi-k3s/commits/e79efeb6417b1846b6861d91b1f69e84b875b1dc))
* remove some old monitring stuff ([825c0fc](https://github.com/szpaczyna/rpi-k3s/commits/825c0fc7a972c1fad04de566d1d853c24b4e2d1b))


### Bug Fixes

* added readme to remember things about filebeat ([f6b1ddd](https://github.com/szpaczyna/rpi-k3s/commits/f6b1ddd3bd72f385ea74ed457cba8ac8b0fa2e55))
* readme link added ([3b1ca34](https://github.com/szpaczyna/rpi-k3s/commits/3b1ca34f77d6eaaedefda554de20d588d2b02a7f))

### [0.0.5](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.4...v0.0.5) (2021-03-28)


### Features

* unifi controller version bump, changed ip addresses of workers for predictable ones, pictures moved to assets ([85fbeff](https://github.com/szpaczyna/rpi-k3s/commits/85fbeffa6a0c500a9d584556db6f2edafd4e9cf7))

### [0.0.4](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.3...v0.0.4) (2021-03-27)


### Features

* added velero annotations to charts and yamls, updated readmes ([b3588ef](https://github.com/szpaczyna/rpi-k3s/commits/b3588efc1352ba399f6eed556509af92da84e82f))
* ansible for basic setup ([3f0eaf8](https://github.com/szpaczyna/rpi-k3s/commits/3f0eaf89689ee7cfb9e641955b1feda94e146e0c))
* drone server and runners values, yeah, i know there is a password ([d26596a](https://github.com/szpaczyna/rpi-k3s/commits/d26596afa90ac1944292b92185d0795f94acbe04))
* gh-page ([4990104](https://github.com/szpaczyna/rpi-k3s/commits/499010415d9022a92a9e844964e07f9fe751e420))
* gh-page v2 ([107d4c4](https://github.com/szpaczyna/rpi-k3s/commits/107d4c4314f2c106b9eb7dc5ca3fa21a928650ec))
* gh-page v3 and updated readme ([c664735](https://github.com/szpaczyna/rpi-k3s/commits/c664735fbf8ff04daa587d419239fa7efc645370))
* gh-page v4 ([07f7ce0](https://github.com/szpaczyna/rpi-k3s/commits/07f7ce08db42d7d34e487dd4ae88e5cc39a82505))
* gitea dashboard ([6fb02a5](https://github.com/szpaczyna/rpi-k3s/commits/6fb02a59abe6c4592b92305f1b801090c17866fc))
* grafana, unifi-poller version bump ([00dea60](https://github.com/szpaczyna/rpi-k3s/commits/00dea60c6b6eb3a3c902a55d672b42ca0c47835b))
* helm charts repo ([33f1bef](https://github.com/szpaczyna/rpi-k3s/commits/33f1bef8a071ab32907c9e110b8911cd24ec2db1))
* migrate backups to free tier aws; local slave storage location, resources/limits defined for velero/restic ([251395f](https://github.com/szpaczyna/rpi-k3s/commits/251395f90258c3a026c583dd71367b380d078d2b))
* not working go exporter, segmentation fault ([f1f82c9](https://github.com/szpaczyna/rpi-k3s/commits/f1f82c9a4d3264f98f605f11ce7a107c586d67cb))
* updated vpn to use outside NIC device ([c4ed8e4](https://github.com/szpaczyna/rpi-k3s/commits/c4ed8e414f85900a6f66f1801be113d4e64a2212))


### Bug Fixes

* aws free tier is no go with its limits, added longhorn for testing proper storage ([fc45e7c](https://github.com/szpaczyna/rpi-k3s/commits/fc45e7ca50655b6401c8356271b13e7ec9ee1aed))
* charts repo url ([7f2dfd2](https://github.com/szpaczyna/rpi-k3s/commits/7f2dfd2499332cf34a8975d13dedcc93b2a1963c))
* charts repo url ([1093dca](https://github.com/szpaczyna/rpi-k3s/commits/1093dcad2f7587439a5d734084790e09ef0651f5))
* fixing, fixing and fixing minor stuff, i think i need to have some local tests before this ([6a5e355](https://github.com/szpaczyna/rpi-k3s/commits/6a5e355e1a440dce4559de29be688348da974b9a))
* gh-page v5 ([771b03a](https://github.com/szpaczyna/rpi-k3s/commits/771b03a43ce2b369f91654a5ebc5ca21042ddca0))
* gh-page v6 ([5284fcb](https://github.com/szpaczyna/rpi-k3s/commits/5284fcbe877792530b7e998b61a9b8fa84f6d2aa))
* linter is a bitch ([4152516](https://github.com/szpaczyna/rpi-k3s/commits/4152516ae9c2d5632fc6b1def2aeb5eff70836d9))
* linter is a bitch v2 ([e4c62fd](https://github.com/szpaczyna/rpi-k3s/commits/e4c62fd0d6276b8fe91b3713911121561b2d2476))
* linter is a bitch v3 ([3bb90e9](https://github.com/szpaczyna/rpi-k3s/commits/3bb90e9ebc831346a2fbf4bd08f2b985ea5ac8da))
* linter is a bitch v3.1 ([7ddd9f9](https://github.com/szpaczyna/rpi-k3s/commits/7ddd9f9d49449e2e6cd9f2fc6b4424746965b8fb))
* linter is a bitch v3.2 ([fdee28f](https://github.com/szpaczyna/rpi-k3s/commits/fdee28f9727906a5d98efb736b9108801e7aec41))
* linter is a bitch v3.3 ([82af4b6](https://github.com/szpaczyna/rpi-k3s/commits/82af4b6ffa9b88de659cde7114e0d6acbadbcd56))
* linter is a bitch v3.4 ([e87db96](https://github.com/szpaczyna/rpi-k3s/commits/e87db9652052bb10d08bc526ccb74776f713cbb2))
* linter is a bitch v3.5 ([154859b](https://github.com/szpaczyna/rpi-k3s/commits/154859bf08667451a9bb6dc2dea7ed885b4d53ec))
* linter is a bitch v3.6 ([24251d2](https://github.com/szpaczyna/rpi-k3s/commits/24251d2bbfbcbd12469c289c07084e5eac1618cd))
* linter is a bitch v3.7 ([abdcd13](https://github.com/szpaczyna/rpi-k3s/commits/abdcd13d0e82a3e4e0a9d2d695e0e58fcb177369))
* move charts repo ([6933f67](https://github.com/szpaczyna/rpi-k3s/commits/6933f67a1eee1c6bab38cdd95d4d786db0bf502e))

* [chore(release): 0.0.3](https://github.com/szpaczyna/rpi-k3s/commit/2d901dcc42d1c54a4316c42a8aff43ed6f3b368a)
* [feat: pihole exporter added to pihole plus some minor templating](https://github.com/szpaczyna/rpi-k3s/commit/e697214fac512e6e334f3745c94f6bd9361b4af6)


### [0.0.3](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.2...v0.0.3) (2021-03-20)


### Features

* pihole exporter added to pihole plus some minor templating ([e697214](https://github.com/szpaczyna/rpi-k3s/commits/e697214fac512e6e334f3745c94f6bd9361b4af6))

### [0.0.2](https://github.com/szpaczyna/rpi-k3s/compare/v0.0.1...v0.0.2) (2021-03-20)


### Bug Fixes

* some order with releases and changelog generation ([954be9f](https://github.com/szpaczyna/rpi-k3s/commits/954be9f5cf7f1de225c4109ca36345b9825c3858))

## 0.0.0 (2021-03-20)

* [test](https://github.com/szpaczyna/rpi-k3s/commit/9c60a30ddff6088f92bc7203f3f2b3aefb4cb9c5)
* [test](https://github.com/szpaczyna/rpi-k3s/commit/7a62d298602ce0f12af002cddc5b39a5ecfa5c49)
* [test: test](https://github.com/szpaczyna/rpi-k3s/commit/3e567d734baa77649491acfb87786ffe34c13a8d)
* [commitizen](https://github.com/szpaczyna/rpi-k3s/commit/475216f5afa715b80a61691d2e4214d298e28bcf)
* [Update blank.yml](https://github.com/szpaczyna/rpi-k3s/commit/f702686d6dd171f072dff371398a71cd3bc76f35)
* [Create blank.yml](https://github.com/szpaczyna/rpi-k3s/commit/c9114b4f6c8b84f10d4c7ad4365b05beaee9c897)
* [grafana version bump and zram scripts](https://github.com/szpaczyna/rpi-k3s/commit/618b2963b762eff98d7dfa2b8e70b2e62dd21c42)
* [Merge branch 'main' of github.com:szpaczyna/rpi-k3s into main](https://github.com/szpaczyna/rpi-k3s/commit/b7272f8c712e438795900029b74e9b9664a9f3ea)
* [Delete _config.yml](https://github.com/szpaczyna/rpi-k3s/commit/c66927c174a760d556ce67fe95ccffa448154b1b)
* [package.json addedd](https://github.com/szpaczyna/rpi-k3s/commit/58936384f41e839876b9fe11c1b24cda13376b36)
* [chore(release): 1.0.3](https://github.com/szpaczyna/rpi-k3s/commit/aa91018cf685f18704c0f30b12b6da569b1ee6fb)
* [chore(release): 1.0.1](https://github.com/szpaczyna/rpi-k3s/commit/54c37455e873e7eb12e6032dbe40392f9538d4fa)
* [Set theme jekyll-theme-minimal](https://github.com/szpaczyna/rpi-k3s/commit/bc64983ad68e5ff78b32ecb8dd016a80eee58e24)
* [changelog and .gitignore update](https://github.com/szpaczyna/rpi-k3s/commit/0a1b10402e20c55fc6244147f10d849fba9f671a)
* [chore(release): 1.0.1](https://github.com/szpaczyna/rpi-k3s/commit/300a2c88a7a65ba74127deacbc6aa25b7a56f8b2)
* [chore(release): 1.0.2](https://github.com/szpaczyna/rpi-k3s/commit/c3fb9a1903f9a2f978623fd80d6b2b658772530a)
* [chore(release): 1.0.1](https://github.com/szpaczyna/rpi-k3s/commit/4112901e6eca7abf8a7e510cb9a0d07400063b6b)
* [pull policy changed](https://github.com/szpaczyna/rpi-k3s/commit/5e8edb19746779e2ee7d625fe91f4d8292eb955a)
* [dsadsadsada](https://github.com/szpaczyna/rpi-k3s/commit/edc68ce8ba3ed4b722fe70b9e286556cb4697e38)
* [audit rules and modules](https://github.com/szpaczyna/rpi-k3s/commit/69c7cec7d5121be611deb65ae372342028ae025e)
* [readme updated](https://github.com/szpaczyna/rpi-k3s/commit/cb1995bc89ba4ae6598d8b5ec7cfb7dead9c67c9)
* [registry ui and some hardening stuff](https://github.com/szpaczyna/rpi-k3s/commit/241a86b581734d67ca03927061c6b4ea02239322)
* [pihole polishing](https://github.com/szpaczyna/rpi-k3s/commit/6ab4ba046f1e4e7d48c93af2071871f25f8dc526)
* [kanboard playing](https://github.com/szpaczyna/rpi-k3s/commit/62b818830a2880e3142ba6871e1c6a04139d6238)
* [kanboard playing](https://github.com/szpaczyna/rpi-k3s/commit/c645da7265e4c683f49d060b3d7b285ad8ec64fc)
* [updated requests and hpa](https://github.com/szpaczyna/rpi-k3s/commit/6ac5ff2145d0e561e2ec09401439d7d06edac2a2)
* [default storage class updated](https://github.com/szpaczyna/rpi-k3s/commit/c512b621e57fb4a90b3c722510a1d480e5835749)
* [remove ns from mongo, added locust](https://github.com/szpaczyna/rpi-k3s/commit/226f8949025727207c06ba5b6f46702237c051aa)
* [now its final](https://github.com/szpaczyna/rpi-k3s/commit/605012787e6cb1c14558a56db56c905177f87f1a)
* [final pihole chart](https://github.com/szpaczyna/rpi-k3s/commit/7c29e2ac3f676ea84ab22abbccb45c7ae5d76ba0)
* [pihole chart](https://github.com/szpaczyna/rpi-k3s/commit/58fdca6053bbf572b371935ec9dbc59d38711ffb)
* [readme updated](https://github.com/szpaczyna/rpi-k3s/commit/726d5237f5798351e9cf1d15bf73c3cc9385b98c)
* [pihole hpa and pdb](https://github.com/szpaczyna/rpi-k3s/commit/79da97b2481e0ddf3e2843a98d35dfad4951e0ea)
* [change namespace for logging and image for filebeat](https://github.com/szpaczyna/rpi-k3s/commit/04df00c819143a869fd03a9ab610353cc814b0cb)
* [version bump, exclude snap mounts from collecting data](https://github.com/szpaczyna/rpi-k3s/commit/2045893809469d475a9f08a52eb18d53dabc24c2)
* [another change of docker image](https://github.com/szpaczyna/rpi-k3s/commit/aea4842bc2408ebdac030f80d2c66860c707eb0c)
* [change docker images](https://github.com/szpaczyna/rpi-k3s/commit/757789e06f31d10111129732ff2c2607d853a4e7)
* [eshq split an new docker image; vbump to 3.5.12](https://github.com/szpaczyna/rpi-k3s/commit/925df89d8368fd3dcd463bb6b2c00b30748182ca)
* [elasticsearch dashboard](https://github.com/szpaczyna/rpi-k3s/commit/efaedca2ace1b5de1909dc351b7be84ee57d79e4)
* [stuff](https://github.com/szpaczyna/rpi-k3s/commit/78206e2cdc38afb15094df6e0f5a5ee0b781e696)
* [filebeat](https://github.com/szpaczyna/rpi-k3s/commit/28c9d3cc2ba912653f4e77acc894c91b246d5124)
* [fix pdb selector labels](https://github.com/szpaczyna/rpi-k3s/commit/9758b44912e1b0d898e152c71b618462cf7c7887)
* [elk stack](https://github.com/szpaczyna/rpi-k3s/commit/edd340348dd9622309479e222cd4f04a11fbac4c)
* [remove gogs](https://github.com/szpaczyna/rpi-k3s/commit/d09b4ebff34a357ecdf151a7b640218142491f76)
* [ubooquity labels, hpa and pdb](https://github.com/szpaczyna/rpi-k3s/commit/616bb10a59a0189be5fd93bf65e947ba760e5021)
* [ubooquity labels, hpa and pdb](https://github.com/szpaczyna/rpi-k3s/commit/358ca9039fee6645bd4279787667e50b7815ade9)
* [bw values](https://github.com/szpaczyna/rpi-k3s/commit/64fab6c26c99d62374a13bab2f767df37205a237)
* [347185523f9fcf8043976736bb371e5a](https://github.com/szpaczyna/rpi-k3s/commit/0319ac2394e344190cdb932009bade346b029e8e)
* [traefik](https://github.com/szpaczyna/rpi-k3s/commit/5602777a62621fe34f423a08588ce09e2c03070d)
* [own squid and some small fixes in ubooquity](https://github.com/szpaczyna/rpi-k3s/commit/ad7adc28d685e4089bcb04e612bb919afad4c6db)
* [gitea values update](https://github.com/szpaczyna/rpi-k3s/commit/ebe4c2c4082eaaac2b7419b27dc588abcc9aa153)
* [0e7babd79a02418b265ca0138a3322b6](https://github.com/szpaczyna/rpi-k3s/commit/c09c21310e33c87571a16980ba3595eaba6e3b7d)
* [ae10bfcf4ac11a32c9d0a75b8fb81fd4](https://github.com/szpaczyna/rpi-k3s/commit/2615d5e2877d88908b1ef0668d7c047a60c08bfb)
* [typo](https://github.com/szpaczyna/rpi-k3s/commit/8eb84472ef045bb0b070a37cf442c320e05c2930)
* [c691db8668e88dc29c061f95d461ed78](https://github.com/szpaczyna/rpi-k3s/commit/a233c38d1044801fb68ca4ee9573cd2b73695d13)
* [new build for squid_exporter after metallb changes](https://github.com/szpaczyna/rpi-k3s/commit/b9f79f030c16eef6e624a5d351fa61fc2f806145)
* [cleaning up](https://github.com/szpaczyna/rpi-k3s/commit/713ad51462efb53a361b94aa6908bed9d36c3327)
* [erx bgp and vpn conf](https://github.com/szpaczyna/rpi-k3s/commit/2d165b73391544315a764eac5055572ed9c6e4f9)
* [metallb bgp with erx](https://github.com/szpaczyna/rpi-k3s/commit/47f62933635d94bc4294fc88965cf32ee4fce0cb)
* [remove network-exporter](https://github.com/szpaczyna/rpi-k3s/commit/a0368dba7f0ddfe50ee620bb04fb0e8e0545336b)
* [playing with beautify](https://github.com/szpaczyna/rpi-k3s/commit/a34e39abac7ba5860f8ae0fde7d7e0beb9ac3290)
* [grafana version bump](https://github.com/szpaczyna/rpi-k3s/commit/0559d419f4e1e649f41b498fe6e4fce1535dffaf)
* [readme update](https://github.com/szpaczyna/rpi-k3s/commit/51409e2eca70e2e998def7c36e255e6d83df29dc)
* [version checker added](https://github.com/szpaczyna/rpi-k3s/commit/dcc9c821bbe6e73d686afd67e0aa274b02298359)
* [node exporter version bump](https://github.com/szpaczyna/rpi-k3s/commit/2239901cb3496ffea3a62e07ede85595398e496c)
* [letsencrypt version bump](https://github.com/szpaczyna/rpi-k3s/commit/738c3793c8fbf85f3b4bab7717a0403b91fd8084)
* [new configs](https://github.com/szpaczyna/rpi-k3s/commit/2703de05d21bbb3b880e436c116fabafb542129f)
* [metallb stuff](https://github.com/szpaczyna/rpi-k3s/commit/a5df2e31aa29fbe57f03afc42d316fd12e2a3d37)
* [metallb for traefik](https://github.com/szpaczyna/rpi-k3s/commit/be5755164bf0437d072509c7b46468c5903612af)
* [registry refactor](https://github.com/szpaczyna/rpi-k3s/commit/057c6282e0ac634d9796b64fd0b52f8a71bf9744)
* [remove registry ui](https://github.com/szpaczyna/rpi-k3s/commit/48d93ed012a9e28399776b5249f9166979998147)
* [ubooquity refactor](https://github.com/szpaczyna/rpi-k3s/commit/7851428b6db7116ff2efd74960fede28c4092e83)
* [metallb-secret](https://github.com/szpaczyna/rpi-k3s/commit/681a412786a3c44964f2663bab5ebd4d4a673130)
* [metallb](https://github.com/szpaczyna/rpi-k3s/commit/f8bbfd009305dd6c8b33ee664a93e028c1bb8261)
* [grafana dashboards reorder](https://github.com/szpaczyna/rpi-k3s/commit/e0f079caee8dc328222c023746d17d7f5ea8912e)
* [grafana dashoards](https://github.com/szpaczyna/rpi-k3s/commit/24b25d2c7e5b36849d6ad2c3e7ba9ab9da3d6523)
* [b94aea741d8d5a0f1f198cfc4381757e](https://github.com/szpaczyna/rpi-k3s/commit/7bd2c439e047d2fd112091aab47a3d72153af801)
* [b94aea741d8d5a0f1f198cfc4381757e](https://github.com/szpaczyna/rpi-k3s/commit/369c1ad898e9147c68d62f7918eca755ffc952f5)
* [version bump to 1.20](https://github.com/szpaczyna/rpi-k3s/commit/e26fc0632fe0f63175aba96a13aa7f8ab068c20b)
* [remove sample pics](https://github.com/szpaczyna/rpi-k3s/commit/1798c24c68a24b68f61072c6967ffe98edf99188)
* [proxy update](https://github.com/szpaczyna/rpi-k3s/commit/686b401c54a8e430cb39c4f327e6481cae636ade)
* [foo](https://github.com/szpaczyna/rpi-k3s/commit/6c089202734f24e773daeb392b2c82b4a95e779c)
* [squid exporter version bump](https://github.com/szpaczyna/rpi-k3s/commit/200318bc4d59b720b6330e30c6d26c09c573d986)
* [enable https for registry](https://github.com/szpaczyna/rpi-k3s/commit/6dc7a7a000ce8100bd5e492103db57c855ebab95)
* [squid and https for registry](https://github.com/szpaczyna/rpi-k3s/commit/50578bb7f79850f0b079ed5ed3b77fe2d4c25066)
* [pihole ingress api change](https://github.com/szpaczyna/rpi-k3s/commit/57179702a67c014e573f8fa49444ee6da684e498)
* [unifi version bump](https://github.com/szpaczyna/rpi-k3s/commit/4f1416d56a800b7c84422a10f89e986ebf3e9226)
* [removed photoprism](https://github.com/szpaczyna/rpi-k3s/commit/3f215e8f24f8f3ba7e5bcf8509a65f62f4902457)
* [foo](https://github.com/szpaczyna/rpi-k3s/commit/7f6eacab3238614df66b3add9ddb10d165a8f75a)
* [ignore file](https://github.com/szpaczyna/rpi-k3s/commit/f47ab6f40ade4ac9647cbd09492dfdee8e7e85c5)
* [787680c7b55be6154c199a99d4d48a75](https://github.com/szpaczyna/rpi-k3s/commit/7b516051d4d18443a37e0d928bd26fb14c0de091)
* [787680c7b55be6154c199a99d4d48a75](https://github.com/szpaczyna/rpi-k3s/commit/4f3bad161f1c7f1a8329e37599f2c6612a0fa015)
* [enable debug for kanboard](https://github.com/szpaczyna/rpi-k3s/commit/75b85adbe6d305dad829d73cdd135416f245a94f)
* [photoprism boilerplate](https://github.com/szpaczyna/rpi-k3s/commit/eb3338586573bc717f31eba9e8bc9de0800be67f)
* [6d1176fdfbce0dd86cc124c855cb7f4a](https://github.com/szpaczyna/rpi-k3s/commit/2b49aae0623fb95e56662af710e0a7375438e2f3)
* [limits for prometheus](https://github.com/szpaczyna/rpi-k3s/commit/59606fe56f18b398f9e7ec3ff2665970087cbe0d)
* [prometheus configmap updated and cert-exporter added](https://github.com/szpaczyna/rpi-k3s/commit/4d704acfc72488fb32493b74eec04595b0fef993)
* [restic cm updated](https://github.com/szpaczyna/rpi-k3s/commit/df3c8974c11a6d12aff89d56d0e8dddf9773580b)
* [velero grafana dashboard](https://github.com/szpaczyna/rpi-k3s/commit/e020b54702fc70c3268e9615e2f335b2c365dc0a)
* [b7e74eb1ecd371e6b344c74f10c1bff9](https://github.com/szpaczyna/rpi-k3s/commit/f0bf8bb672f2b41d5db1f54f73128191d0727d94)
* [minio](https://github.com/szpaczyna/rpi-k3s/commit/b44edf97a586e6175adb84a191197b83701f83cc)
* [velero stuff](https://github.com/szpaczyna/rpi-k3s/commit/928c56f936a41a2ba53493c2b3e97c63db839850)
* [lower unifi memory](https://github.com/szpaczyna/rpi-k3s/commit/a076b36a4231da90b2969ec23c79bbb3af75224e)
* [stolen makefile](https://github.com/szpaczyna/rpi-k3s/commit/6a9903d8951eaff3060b8e3cc8dd67f11fe60b41)
* [docker build env for own images](https://github.com/szpaczyna/rpi-k3s/commit/224850d77c69769b7460d6dae3115be4660ff5eb)
* [fixed typo](https://github.com/szpaczyna/rpi-k3s/commit/bdd129876d807847e3a17fb37136a5d5d8e072ce)
* [samba](https://github.com/szpaczyna/rpi-k3s/commit/b25158eac29b2ce6a92fef26aa5bbfb9356103bb)
* [readme update](https://github.com/szpaczyna/rpi-k3s/commit/46a409ca367d545cdc93fe5f2dba65e5fd83278d)
* [readme update](https://github.com/szpaczyna/rpi-k3s/commit/46203574480ffc430c13a2f7f5873bfda72914ee)
* [make some order with helm charts and pure yamls](https://github.com/szpaczyna/rpi-k3s/commit/847eb355967b585833d6e2947ee73e6842133f28)
* [make some order with helm charts and pure yamls](https://github.com/szpaczyna/rpi-k3s/commit/def90847579b0598efdfdc0f21f7b55eaf20f202)
* [unifi poller config](https://github.com/szpaczyna/rpi-k3s/commit/fa122ddbfdcdb5011bf76ec39ac208db4200f687)
* [grafana reorder and plugin add](https://github.com/szpaczyna/rpi-k3s/commit/4959fd44a05bbaf9e37e80e8beb7173f0ef1a554)
* [unifi stuff](https://github.com/szpaczyna/rpi-k3s/commit/9a5f324e456abfdd58d6196d9362fab497b9808f)
* [769531804ce451d633706f82c93e5775](https://github.com/szpaczyna/rpi-k3s/commit/47e22bd1d3c5a4dbf8f77b0e72041d99fd039a53)
* [4754397c011689c6fc7f8c2214c49797](https://github.com/szpaczyna/rpi-k3s/commit/d662e706c6362a769e94953aa34544a6e72c7797)
* [scripts](https://github.com/szpaczyna/rpi-k3s/commit/c06126e05e6a7ab74ab7a5734063713de9908cd1)
* [c2cb19e19e396759192803b8215c25b9](https://github.com/szpaczyna/rpi-k3s/commit/0eb3ed98bf4794d0f1592522610b1239719e9013)
* [0f7a3fa1d513bb046e4bdeb209344f98](https://github.com/szpaczyna/rpi-k3s/commit/850a9a490063026e7ca8187273490ffe24b91a0e)
* [gitea/gogs playground](https://github.com/szpaczyna/rpi-k3s/commit/097ba4a9737e36280a261dd7d827f3f952215462)
* [5083c80424c2e7a825ec5a50dbcae49b](https://github.com/szpaczyna/rpi-k3s/commit/63a622b154de544d40eab31c398abedfe95b56d0)
* [98b82bfdac58353ecc959461feeccc8c](https://github.com/szpaczyna/rpi-k3s/commit/6f4f16cac85f465e65eccecc0a3fc77547253665)
* [98b82bfdac58353ecc959461feeccc8c](https://github.com/szpaczyna/rpi-k3s/commit/4867c6ce30169f3fbb145e978759bfc90ba89e6c)
* [order and law](https://github.com/szpaczyna/rpi-k3s/commit/ba85c474c862b0b8f3acbf3b7caa2ca91248bff4)
* [kanboard adjustements](https://github.com/szpaczyna/rpi-k3s/commit/2155e861be4b92da0f4990de476ed1289091bb6a)
* [regex list for pihole](https://github.com/szpaczyna/rpi-k3s/commit/88611d5210a77192db666fdcf56f3b78148685da)
* [cockroach and kanboard fixes](https://github.com/szpaczyna/rpi-k3s/commit/e0f07a941eaaeec4052aa932cb10950589e9cc16)
* [$(genpwd|md5sum)](https://github.com/szpaczyna/rpi-k3s/commit/f5e398f660ea68bf59e9079c78b184c4d17a992e)
* [f15a368c908678ab7fc716451ab32af7](https://github.com/szpaczyna/rpi-k3s/commit/27e9bd347ccae42fa2e3b6faaaa8b36ecbbd8756)
* [cockroachdb](https://github.com/szpaczyna/rpi-k3s/commit/314003fbc69cdcf724bf13d6bda9f20a9064d0b0)
* [4c4712a4141d261ec0ca8f9037950685](https://github.com/szpaczyna/rpi-k3s/commit/950ca20cefaa8be5ad7cf543ee7bf55251562303)
* [ubooquity for niece](https://github.com/szpaczyna/rpi-k3s/commit/78112d4d52faecd65c4ad21cbbbcb688c0c153e7)
* [new monitoring approach](https://github.com/szpaczyna/rpi-k3s/commit/b36201f11bf924ba68d286b621b8f3aa651db042)
* [another secret](https://github.com/szpaczyna/rpi-k3s/commit/f4519679d521861d35f5b5c1c19bdc9569643ffe)
* [monitoring changes](https://github.com/szpaczyna/rpi-k3s/commit/4af6131a1d2ccf479e4e37d75021258a49f26cd0)
* [55439738bc2fb21eb856637c5e40807c](https://github.com/szpaczyna/rpi-k3s/commit/b1c5d509c8f1f0deccc01ea5a02b0b770a5ce8a2)
* [pihole changes](https://github.com/szpaczyna/rpi-k3s/commit/05f7135d99e19145a3934a76f5f53fc38d38690a)
* [reconsile monitoring, removed alertmaneger](https://github.com/szpaczyna/rpi-k3s/commit/b090260f4a509b5fc66b741aefda0655c5aa2a1c)
* [cert-manager bump](https://github.com/szpaczyna/rpi-k3s/commit/9302e0919571768df67d711bfb0c02f8c05110ed)
* [nfs storage change, change pvc in monitoring to local](https://github.com/szpaczyna/rpi-k3s/commit/66833d27b7f407d539fca064d4f6563ad6731929)
* [84277457258e53c6f5566c424f737534fdb77b40ddd7b7ee96e300a956a788fb](https://github.com/szpaczyna/rpi-k3s/commit/7f42fdd7374a013f2b8fc9ddafc78402497f10ef)
* [move secret](https://github.com/szpaczyna/rpi-k3s/commit/e0abcf9a9510710f1285455d012404d5eb0210cc)
* [pihole bumpversion, remove alertamnager ingress, storage class for nfs](https://github.com/szpaczyna/rpi-k3s/commit/dc56f21ec37038ac613e0a3412a6690304681de5)
* [traefik scale](https://github.com/szpaczyna/rpi-k3s/commit/0e6a28d712a895a07ff9d9a7cd1202e6c44f841d)
* [Making some order and remove not used stuff](https://github.com/szpaczyna/rpi-k3s/commit/e44240f85f432c857a60f8f816355d4db1c21ab0)
* [mongodb](https://github.com/szpaczyna/rpi-k3s/commit/5d1718308f4e94fb6fd999a0fd6d2111851ba63f)
* [foo](https://github.com/szpaczyna/rpi-k3s/commit/cf5923f92d305c53a75157457a4623e693f46e02)
* [registry adjustements](https://github.com/szpaczyna/rpi-k3s/commit/962c37f6692fbe8674bf346f269634337943cdda)
* [pihole adjustements](https://github.com/szpaczyna/rpi-k3s/commit/12d9a1932e84c9aedb941cdc6321ac2b5e65ef27)
* [added kannboard](https://github.com/szpaczyna/rpi-k3s/commit/5a75a51448b7add8b7d94b75510741dc75c3a0c3)
* [remove squid ingress and LB](https://github.com/szpaczyna/rpi-k3s/commit/a9c9e4f31520eb5d42ccaf42bb6d72ee5af6998c)
* [remove testfile](https://github.com/szpaczyna/rpi-k3s/commit/a5f7171b042ff4ed28d415dd37775a70661cb7a5)
* [gpg test v5](https://github.com/szpaczyna/rpi-k3s/commit/5ec04a813d4adc793e3a08872e443412ec3a41a4)
* [gpg test v4](https://github.com/szpaczyna/rpi-k3s/commit/3fbb1dc695b40b366b2d3b7986223c6f0ccbdb8d)
* [gpg test v3](https://github.com/szpaczyna/rpi-k3s/commit/7109b006f5a7bb093dcfd47cbc6987cd2101ee60)
* [gpg test v2](https://github.com/szpaczyna/rpi-k3s/commit/8bee5f66f755254e4b6f934dbd56b7162725df44)
* [gpg test](https://github.com/szpaczyna/rpi-k3s/commit/0154069e9e551d01129faa2b04197f4a81f0aa85)
* [pihole cronjob](https://github.com/szpaczyna/rpi-k3s/commit/d4249b414bcdbe1460a3075a0f7843dabdedc114)
* [registry, vpn and gpg signing test](https://github.com/szpaczyna/rpi-k3s/commit/91248a398109ba9a4c012ac7b988362108da9f07)
* [almost full setup of personal cluster](https://github.com/szpaczyna/rpi-k3s/commit/6ac144b9df14fc8a7e0a338d5c9a704ec36050eb)
* [Initial commit](https://github.com/szpaczyna/rpi-k3s/commit/46fb9208d8c21327e9c55e40d29e115062a23974)
