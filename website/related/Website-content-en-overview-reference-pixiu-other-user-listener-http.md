# Introduction to Http Listener

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/reference/pixiu/other/user/listener/http.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

Http Listener is a listener specifically designed to receive HTTP requests. It can set the address and port for HTTP listening. It can be introduced through the following configuration.

```
static_resources:
  listeners:
    - name: "net/http"
      protocol_type: "HTTP" # Indicates the HTTP Listener is being introduced
      address:
        socket_address:
          address: "0.0.0.0" # Address
          port: 8883 # Port
```

The specific implementation of the Http Listener can be referred to in `pkg/listener/http`.

For cases related to HTTP Listener, you can refer to:
- Conversion of HTTP to Dubbo requests, [Case](https://dubbo.apache.org/en/overview/mannual/dubbo-go-pixiu/user/samples/http_to_dubbo/)
- HTTP request proxy, [Case](https://dubbo.apache.org/en/overview/mannual/dubbo-go-pixiu/user/samples/http_proxy/)

Currently, the HTTPS protocol is also supported. You can change `protocol_type` to `HTTPS` and add `domains` and `certs_dir` to specify the domain and certificate file directory.

```
  listeners:
    - name: "net/http"
      protocol_type: "HTTPS"
      address:
        socket_address:
          domains:
            - "sample.domain.com"
            - "sample.domain-1.com"
            - "sample.domain-2.com"
          certs_dir: $PROJECT_DIR/cert
```

For specific cases, you can check [Case](https://dubbo.apache.org/en/overview/mannual/dubbo-go-pixiu/user/samples/https/)
