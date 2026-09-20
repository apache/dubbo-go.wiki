# Startup check

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/rpc/start-check.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

The Dubbo framework, by default, checks the availability of dependent services at startup (whether the registry has available addresses). If not available, it throws an exception to prevent the application from completing initialization, allowing early detection of problems during deployment. The default is check="true" and waits for 3 seconds.

You can disable the check with check="false". For example, during testing, some services may not be of concern, or there may be circular dependencies, requiring one party to start first.

After disabling check, please note that when there are many providers, the consumer subscribing to the provider and generating service addresses may have some delay. If the consumer starts providing services immediately, it may cause a "cold start". Therefore, at this time, please preheat the services.

Example:

```yaml
dubbo:
  consumer:
    check : false
    reference: 
      myservice:
       check: true 
```

Or

```go
cli, err := client.NewClient(
	client.WithClientCheck(false),
)
```

Or

```go
svc, err := health.NewHealth(cli)
svc.Check(context.Background(), &health.HealthCheckRequest{Service: "greet.GreetService"}, client.WithCheck(false))
```
