# 泛化调用兼容说明

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/sourcecode/generic-2.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

相关示例：

* 泛化调用示例：<a href="https://github.com/apache/dubbo-go-samples/tree/main/generic" target="_blank">dubbo-go-samples/generic</a>

这个页面主要保留给旧链接兼容使用。

当前 Dubbo Go 请优先阅读[泛化调用](https://dubbo.apache.org/zh-cn/overview/mannual/golang-sdk/sourcecode/generic/)。旧示例里使用的：

* `config.NewReferenceConfigBuilder()`
* `GenericLoad()`
* `GetRPCService()`

属于早期以配置对象为中心的 API 路径。现在更推荐的运行时入口是：

* `client.NewGenericService(...)`
* `filter/generic.GenericService.Invoke(...)`
* `filter/generic.GenericService.InvokeWithType(...)`

如果你要找一个可以直接参考的完整示例，优先看 `dubbo-go-samples/generic`。
