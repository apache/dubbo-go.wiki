# Dubbo 数据不完整

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/reference/pixiu/other/user/samples/dubbo/dubbo-incomplete.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

# Dubbo 响应数据不完整


## 参数为空场景（Args will nil）

> 已在 dubbogo 1.5.4 版本中修复

当接口响应数据类型为 User 时，其结构体定义如下：

```go
type User struct {
	ID   string
	Name string
	Age  int32
	Time time.Time
}
```
尽管 User 结构体中包含 Time 字段，但通过通用调用（generic invoke）返回的该字段值会为空（nil）。[简单响应](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-reference-pixiu-other-user-samples-dubbo-dubbo-query#简单示例simple)中 ，time 字段会直接缺失。

因此建议你短期内可将 time 类型改为 string 类型，以规避该问题。
