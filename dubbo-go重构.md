# 重构思路：

借鉴dobbo-java分层设计，v1.0版本需要实现dubbo-java的主要功能以及实现dubbo可扩展点的易扩展性。尽量较少非必须的功能，以及现阶段难以拆分并对使用无感知（可以后续版本再来拆分而对使用者无感知）的分层。

以下借鉴自dubbo design：[dubbo框架设计](http://dubbo.apache.org/zh-cn/docs/dev/design.html)

***

## 1.框架设计：

遵循dubbo-java的分层框架设计，但具体每层的实现可能会不一致，可能是由于语言特性的差异，如proxy层；也有可能是由于历史版本已经实现功能而非重构必要，如registry层。但是每层的主要功能、开放给其他模块的方法不变。
     ![框架设计](https://raw.githubusercontent.com/wiki/dubbo/dubbo-go/dubbo-go%E9%87%8D%E6%9E%84-%E6%A1%86%E6%9E%B6%E8%AE%BE%E8%AE%A1.jpg)
## 2.各层说明：

config 配置层：对外配置接口，以 ServiceConfig, ReferenceConfig 为中心，在使用时可以显式初始化配置类，也可以放于init方法中隐式初始化。

proxy 服务代理层：服务接口透明代理，通过golang reflect.MakeFunc显式为用户自定义服务interface生成客户端代理服务（社区周子庆贡献）；通过golang reflect.MethodCall返回ServiceInvoker为用户自定义服务生成服务端代理服务，供protocol层Handler直接调用，以ServiceProxy 为中心，扩展接口为 ProxyFactory。

registry 注册中心层：封装服务地址的注册与发现，以服务 URL 为中心，扩展接口为Registry, RegistryListener,ServiceURL。

cluster 路由层：封装多个提供者的路由及负载均衡，并桥接注册中心，以 Invoker 为中心，扩展接口为 Cluster, Directory, Router, LoadBalance。

monitor 监控层：1.0版本暂不实现（需要讨论确认）

protocol 远程调用层：封装 RPC 调用，以 Invocation, Result 为中心，扩展接口为 Protocol, Invoker, Exporter
（待补充）

## 3.关系说明：

在 RPC 中，Protocol 是核心层，也就是只要有 Protocol + Invoker + Exporter 就可以完成非透明的 RPC 调用，然后在 Invoker 的主过程上 Filter 拦截点。

图中的 Consumer 和 Provider 是抽象概念，只是想让看图者更直观的了解哪些类分属于客户端与服务器端，不用 Client 和 Server 的原因是 Dubbo 在很多场景下都使用 Provider, Consumer, Registry 划分逻辑拓普节点，保持统一概念。

而 Cluster 是外围概念，所以 Cluster 的目的是将多个 Invoker 伪装成一个 Invoker，这样其它人只要关注 Protocol 层 Invoker 即可，加上 Cluster 或者去掉 Cluster 对其它层都不会造成影响，因为只有一个提供者时，是不需要 Cluster 的。

Proxy 层封装了所有接口的透明化代理，而在其它层都以 Invoker 为中心，只有到了暴露给用户使用时，才用 Proxy 将 Invoker 转成接口，或将接口实现转成 Invoker，也就是去掉 Proxy 层 RPC 是可以 Run 的，只是不那么透明，不那么看起来像调本地服务一样调远程服务。

Registry 和 Monitor 实际上不算一层，而是一个独立的节点，只是为了全局概览，用层的方式画在一起。

## 4.模块分包（待讨论）