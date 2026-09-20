# v3.0.4-rc1

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v3.0.4-rc1)

- 类型：预发布
- 发布日期：2022-12-02T14:37:05Z
- Release 标题：v3.0.4-rc1

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

# Release Notes
---

## 3.0.4

### Features

- [CLI: Support getting metadata from metadataCenter](https://github.com/apache/dubbo-go/pull/2066)
- [Support TLS for gRPC protocols](https://github.com/apache/dubbo-go/pull/2073)
- [Support TLS for Dubbo/Triple protocols](https://github.com/apache/dubbo-go/pull/2117)
- [Support Polaris subscribe](https://github.com/apache/dubbo-go/pull/2100)
- [Support Polaris ratelimit](https://github.com/apache/dubbo-go/pull/2128)
- [Support polaris router ability](https://github.com/apache/dubbo-go/pull/2132)

### Bugfixes

- [Fix: leastactive choose wrong invoker](https://github.com/apache/dubbo-go/pull/2068)
- [Fix: add more setter of ReferenceConfigBuilder](https://github.com/apache/dubbo-go/pull/2098)
- [Fix: timeout don't support ms bug](https://github.com/apache/dubbo-go/pull/2105)
- [Fix: env DUBBO_IP_TO_REGISTRY doesn't work](https://github.com/apache/dubbo-go/pull/2138)

### Enhancements

- [Upgrade Triple to v1.1.9](https://github.com/apache/dubbo-go/pull/2072)
- [Docs: update style and out-of-date links in readme](https://github.com/apache/dubbo-go/pull/2079)
- [Upgrade Hessian to v1.11.3](https://github.com/apache/dubbo-go/pull/2087)
- [Upgrade gopkg.in/yaml.v3 to 3.0.0](https://github.com/apache/dubbo-go/pull/2112)
- [Refactor registry polaris project](https://github.com/apache/dubbo-go/pull/2125)
