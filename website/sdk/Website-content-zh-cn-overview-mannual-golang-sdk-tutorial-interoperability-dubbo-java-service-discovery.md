# 基于应用级服务发现实现地址互通

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/tutorial/interoperability/dubbo-java/service-discovery.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

前面两篇示例我们演示了 dubbo java 和 dubbo go 在协议层面的互通能力，涵盖 triple 和 dubbo 两种协议，
* [非 protoubf 模式协议互通（triple 和 dubbo 协议）](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/tutorial/interoperability/call_java_protocol_dubbo_non_protobuf)
* [protobuf+triple 协议互通（triple 协议）](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/tutorial/interoperability/call_java_protocol_triple_protobuf)

在本篇文档中，我们将演示 dubbo java 和 dubbo go 的服务发现互通能力，这样结合协议兼容性，我们就能实现完整的打通 dubbo java 和 dubbo go 微服务体系。


本文档使用 Nacos 注册中心作为演示，可在此查看本文档 [示例完整源码](https://github.com/apache/dubbo-go-samples/tree/main/java_interop/service_discovery)。


> before run the code , you should Follow this instruction to install and start Nacos server.

## 应用级别服务发现

```shell
cd service
```
**start java server**
```shell
cd java-server
sh run.sh
```

**start go client**
```shell
cd go-client
go run client.go

```

#### go server <-> java client
**start go server**
```shell
cd go-server
go run server.go
```
**start java client**
```shell
cd java-client
sh run.sh
```

## 接口级别服务发现（仅dubbo2用户关注）
### how to run
#### java server <-> go client
```shell
cd interface
```
**start java server**
```shell
cd java-server
sh run.sh
```

**start go client**
```shell
cd go-client
go run client.go

```

#### go server <-> java client
**start go server**
```shell
cd go-server
go run server.go
```
**start java client**
```shell
cd java-client
sh run.sh
```
