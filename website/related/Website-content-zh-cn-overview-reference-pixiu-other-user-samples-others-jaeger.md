# 使用 Jaeger 进行追踪

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/reference/pixiu/other/user/samples/others/jaeger.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

#### 使用 Jaeger 进行追踪


有一个tracing filter，通过它我们可以为 pixiu 添加追踪功能


```go
http_filters:
- name: dgp.filters.tracing
  config:
    url: http://127.0.0.1:14268/api/traces
    type: jaeger
```

您可以在 samples/dubbogo/simple/jaeger 中快速启动演示来体验
