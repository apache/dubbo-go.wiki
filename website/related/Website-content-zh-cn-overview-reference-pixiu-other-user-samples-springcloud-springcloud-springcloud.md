# SpringCloud

> 关联资料（可能以 Java / Pixiu 为主）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/reference/pixiu/other/user/samples/springcloud/springcloud-springcloud.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

# 快速开始

启动 Nacos [Docker 环境]：

```bash
cd samples/springcloud/docker
run docker-compose.yml/services
```

启动 SpringCloud [Java 环境]：

```bash
cd samples/springcloud/server

# the port is 8074
run auth-service

# the port is 8071
run user-service
```

启动 Pixiu:

```bash
go run cmd/pixiu/*.go gateway start -c samples/springcloud/pixiu/conf.yaml
```

通过 Pixiu 调用 SpringCloud 服务：

```bash
# the serviceId is `user-provider`
curl http://localhost:8888/user-service/echo/Pixiu

# the serviceId is `auth-provider`
curl http://localhost:8888/auth-service/echo/Pixiu
```
控制台输出结果：
```log
Hello Nacos Discovery Pixiu
```
