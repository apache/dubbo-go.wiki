# Achieving Address Interoperability Based on Application-Level Service Discovery

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/interoperability/dubbo-java/service-discovery.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

In the previous two examples, we demonstrated the interoperability capabilities of dubbo java and dubbo go at the protocol level, covering both the triple and dubbo protocols.
* [Non-protobuf mode protocol interoperability (triple and dubbo protocols)](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/interoperability/call_java_protocol_dubbo_non_protobuf)
* [protobuf+triple protocol interoperability (triple protocol)](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/interoperability/call_java_protocol_triple_protobuf)

In this document, we will demonstrate the service discovery interoperability between dubbo java and dubbo go. With the combination of protocol compatibility, we can achieve full interoperability between the dubbo java and dubbo go microservice systems.

This document uses the Nacos registry as a demonstration. You can view the [complete example source code](https://github.com/apache/dubbo-go-samples/tree/main/java_interop/service_discovery) here.

> Before running the code, you should follow this instruction to install and start the Nacos server.

## Application-Level Service Discovery

```shell
cd service
```
**Start Java Server**
```shell
cd java-server
sh run.sh
```

**Start Go Client**
```shell
cd go-client
go run client.go

```

#### Go Server <-> Java Client
**Start Go Server**
```shell
cd go-server
go run server.go
```
**Start Java Client**
```shell
cd java-client
sh run.sh
```

## Interface-Level Service Discovery (for dubbo2 users only)
### How to Run
#### Java Server <-> Go Client
```shell
cd interface
```
**Start Java Server**
```shell
cd java-server
sh run.sh
```

**Start Go Client**
```shell
cd go-client
go run client.go

```

#### Go Server <-> Java Client
**Start Go Server**
```shell
cd go-server
go run server.go
```
**Start Java Client**
```shell
cd java-client
sh run.sh
```
