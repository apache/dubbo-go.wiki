# 架构

> 历史官网教程（1.5 / 3.0）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/docs/languages/golang/dubbo-go-3.0/preface/architecture.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

 此文档已经不再维护。您当前查看的是快照版本。如果想要查看最新版本的文档，请参阅[最新版本](https://dubbo.apache.org/zh-cn/overview/mannual/golang-sdk/preface/design/architecture/)。


# 架构
![architecture](https://dubbo.apache.org/imgs/golang/dubbo-go-architecture.png)

#### 节点说明

* `Registry` : dubbo-go中负责服务注册与发现的注册中心
* `Consumer` : 调用远程服务的服务消费方
* `Provider` : 暴露服务的服务提供方

#### 过程说明
* `0. register` : 当服务提供方在启动的时候，会自动将自己的服务注册到注册中心
* `1. subscribe` : 服务消费方会在启动的时候，向注册中心订阅自己所需要的服务
* `2. notify` : 注册中心返回服务注册的信息给到服务消费方，当订阅的服务发生变更，会推送变更的数据给到消费方
* `3. invoke` : 服务消费者根据从注册中心获得的服务地址，经过负载均衡算法选出一个合适的服务地址发起请求
