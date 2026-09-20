# 专题导读

[首页](https://github.com/apache/dubbo-go/wiki/Home) · [官网全部资料](https://github.com/apache/dubbo-go/wiki/Website-Index) · [仓库文档](https://github.com/apache/dubbo-go/wiki/Repository-Docs)

按工作顺序选读，避免把早期教程与新的生成代码混用。下面主要链接官网当前 Go SDK 路径下的中文资料；每页均保留来源提交。英文、1.5／3.0 旧教程、博客和关联文章可在 [完整目录](https://github.com/apache/dubbo-go/wiki/Website-Index) 查找。

## 学习路径

| 阶段 | 要完成的事 | 阅读入口 |
| --- | --- | --- |
| 入门 | 跑通本机 RPC 并理解 proto 与生成代码 | [快速开始](https://github.com/apache/dubbo-go/wiki/Getting-Started)、[介绍](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-introduction) |
| 接入 | 配置文件和服务注册发现 | [配置与发现](https://github.com/apache/dubbo-go/wiki/Configuration-and-Discovery)、[微服务](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-quickstart-microservices) |
| 业务开发 | 处理错误、上下文、流式与跨语言调用 | 下方 RPC 功能表 |
| 上线 | 路由、指标、探针与优雅退出 | [治理与运维](https://github.com/apache/dubbo-go/wiki/Governance-and-Operations) |
| 深入 | 架构、扩展点、metadata 与性能 | [架构与扩展](https://github.com/apache/dubbo-go/wiki/Architecture)、[社区讨论](https://github.com/apache/dubbo-go/wiki/Community) |
| 维护 | 版本迁移、故障复现与贡献 | [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)、[排障](https://github.com/apache/dubbo-go/wiki/Troubleshooting) |

## RPC 功能

| 功能 | 资料 |
| --- | --- |
| 协议选择 | [协议](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-protocol) |
| 流式调用 | [Streaming](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-streaming)、[双向流问答](https://github.com/apache/dubbo-go/wiki/Discussion-2756) |
| 超时／重试 | [Timeout](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-timeout)、[Retry](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-retry) |
| 错误处理 | [Error](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-error) |
| 上下文传递 | [Attachments](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-attachments) |
| Filter 扩展 | [官网教程](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-filter)、[仓库说明](https://github.com/apache/dubbo-go/wiki/Repository-filter-README) |
| 启动检查／健康检查 | [启动检查](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-start-check)、[健康检查](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-healthcheck) |
| OpenAPI | [教程](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-rpc-openapi)、[生成工具](https://github.com/apache/dubbo-go/wiki/Repository-tools-protoc-gen-triple-openapi-README_CN) |
| 泛化调用 | [参考手册](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-refer-generic)、[源码导读](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-sourcecode-generic) |
| Java Dubbo 互通 | [Triple + Protobuf](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-interoperability-dubbo-java-call_java_protocol_triple_protobuf)、[Dubbo 非 IDL](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-interoperability-dubbo-java-call_java_protocol_dubbo_non_protobuf)、[服务发现](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-interoperability-dubbo-java-service-discovery) |
| gRPC 互通 | [调用 gRPC](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-interoperability-grpc-call_grpc) |

## 系统集成

| 场景 | 资料 |
| --- | --- |
| Nacos／ZooKeeper／多注册中心 | [配置与发现](https://github.com/apache/dubbo-go/wiki/Configuration-and-Discovery) |
| 网关接入 | [HTTP → Triple](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-gateway-http_triple)、[Pixiu + Nacos + Triple](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-gateway-pixiu-nacos-triple) |
| 分布式事务 | [Seata](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-tutorial-transaction-seata) |
| 路由、限流、监控、Mesh | [治理与运维](https://github.com/apache/dubbo-go/wiki/Governance-and-Operations) |
| 脚手架／Schema／代码生成 | [工具链](https://github.com/apache/dubbo-go/wiki/Tooling) |
| 源码与生态 | [架构](https://github.com/apache/dubbo-go/wiki/Architecture)、[生态参考](https://github.com/apache/dubbo-go/wiki/Website-content-zh-cn-overview-mannual-golang-sdk-refer-ecology) |

这些资料的存在不表示所有组件版本任意组合都兼容。涉及实际部署时，以应用所用版本、示例 go.mod 和组件配置为准。

## 历史与专题文章

[官网目录](https://github.com/apache/dubbo-go/wiki/Website-Index) 按“Go SDK 手册”“历史官网教程”“技术文章与发布介绍”“关联资料”分类，并区分语言。关联资料可能主要介绍 Java Dubbo 或 Pixiu，收录的原因是涉及 Dubbo-go，不将其整体当作 Go API 文档。

[旧 Wiki](https://github.com/apache/dubbo-go/wiki/Archive) 单独保留原页面与附件，并继续提供原有常规页面入口。
