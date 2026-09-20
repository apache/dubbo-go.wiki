# 源码指南

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/sourcecode/_index.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)


## 本栏目资料

- [3.x 核心能力](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-3-0_feature)
- [AOP 与可扩展机制](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-aop_and_extension)
- [应用和接口](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-app_and_interface)
- [架构](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-architecture)
- [泛化调用兼容说明](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-generic-2)
- [泛化调用](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-generic)
- [网络协议](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-protocol)
- [注册中心](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-registry)

本节从源码入口解释当前 Dubbo Go 的运行时：整体架构、protocol、registry 与服务发现、泛化调用、应用/接口配置，以及扩展加载机制。

如果你想先理解端到端调用链，建议从[架构](https://dubbo.apache.org/zh-cn/overview/mannual/golang-sdk/sourcecode/architecture/)开始；之后再阅读 protocol、registry 和 extension 相关页面。
