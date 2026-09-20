# Dubbo Incomplete

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/reference/pixiu/other/user/samples/dubbo/dubbo-incomplete.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

# Dubbo incomplete

## Args will nil

> fix in dubbogo 1.5.4

When the response is `User`, see below code:

```go
type User struct {
	ID   string
	Name string
	Age  int32
	Time time.Time
}
```

Although User struct has Time value, generic invoke will return nil. [the simple response](https://github.com/apache/dubbo-go/wiki/Website-content-en-overview-reference-pixiu-other-user-samples-dubbo-dubbo-query#simple-demosimple) time field is disappear.

So I suggest you can use string to time type for a short time.
