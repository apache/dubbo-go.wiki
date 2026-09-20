# Generic Invocation Compatibility Notes

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/sourcecode/generic-2.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

Related sample:

* Generic invocation sample: <a href="https://github.com/apache/dubbo-go-samples/tree/main/generic" target="_blank">dubbo-go-samples/generic</a>

This page is kept mainly for compatibility with older links.

For current Dubbo Go, please read [Generic Call](https://dubbo.apache.org/en/overview/mannual/golang-sdk/sourcecode/generic/). The old examples that use:

* `config.NewReferenceConfigBuilder()`
* `GenericLoad()`
* `GetRPCService()`

describe the legacy configuration-centric API path. The recommended runtime entry today is:

* `client.NewGenericService(...)`
* `filter/generic.GenericService.Invoke(...)`
* `filter/generic.GenericService.InvokeWithType(...)`

If you need a working example, use the `dubbo-go-samples/generic` sample first.
