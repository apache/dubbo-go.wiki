# mock 案例介绍

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/reference/pixiu/other/user/samples/mock.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

> 阅读页排版修订：为原文 API Config 补齐 YAML 代码围栏；原始快照未改。

# Mock request

## Simple Demo

### Api Config
[https.md](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-reference-pixiu-other-user-samples-https)

```yaml
name: pixiu
description: pixiu sample
resources:
  - path: '/api/v1/test-dubbo/mock'
    type: restful
    description: mock
    methods:
      - httpVerb: GET
        enable: true
        mock: true
        timeout: 1000ms
        inboundRequest:
          requestType: http
```

### Request

```bash
curl localhost:8888/api/v1/test-dubbo/mock -X GET 
```

### Response

```json
{
    "message": "mock success"
}
```

## TODO

我们计划在未来能够配置自定义结果。不仅通过API配置的方式，还会创建匹配规则。

[Previous](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-reference-pixiu-other-user-samples-_index)
