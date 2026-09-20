# Log Overview

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/reference/pixiu/other/dev/log.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

# Log

How to view logs in dubbo-go-pixiu.

## DEBUG log

### Dubbo request log

```bash
2020-11-17T11:31:05.716+0800    DEBUG   dubbo/dubbo.go:150      [dubbo-go-pixiu] dubbo invoke, method:GetUserByName, types:[java.lang.String], reqData:[tiecheng]
```

### Dubbo response log

```bash
2020-11-17T11:31:05.718+0800    DEBUG   dubbo/dubbo.go:160      [dubbo-go-pixiu] dubbo client resp:map[age:88 iD:3213 name:tiecheng time:<nil>]
```
