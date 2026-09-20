# 2024-12-29 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2770)

- 编号：#2770
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2024-12-29T11:56:29Z
- 更新：2026-02-13T02:15:12Z
- 作者：AlexStocks

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

## core work

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| triple 协议 | P0 | https://github.com/apache/dubbo-go/issues/2263 | 吴歆帆、方泽亚、史凤瑞、叶凯乐 | keepalive (xinfan+zeyang)，代码已经合并到 develop 分支；后续可以基于基于 dubbogo 自身的 triple 改进继续改进: dubbogo/triple grpc-h2 分支保存 grpc 版本的 triple，develop&main 分支保存基于 Go 标准库 http2 的 triple 实现；<br/> 歆帆：后续基于 gRPC 作 triple 协议的连接池。【泽亚+凤瑞】 |
| 包依赖关系 | P2 |  https://github.com/apache/dubbo-go/issues/2377，https://github.com/apache/dubbo-go/issues/2343，嘉嘉: issue：[[#2741](https://github.com/apache/dubbo-go/issues/2741)](https://github.com/apache/dubbo-go/issues/2741) | 张文锋、梁嘉嘉、罗颖韬           | 嘉嘉画一个依赖关系图 |
| dubbo-admin | P0  |  | 吴歆帆、罗颖韬、马超、郭暾、肖坡 | 军哥比较忙，还未进行交流，暂无进展 |
| 易用性改进 |  P1 | https://github.com/apache/dubbo-go/issues/2265, https://github.com/apache/dubbo-go/issues/2326 |  |  |
|  dubbo-go路由接口的改进 |  P1 |  https://github.com/apache/dubbo-go/issues/2283 | |  |
| 服务调用时 schema 前缀改进 |  P1 | https://github.com/apache/dubbo-go/pull/2484，https://github.com/apache/dubbo-go/issues/2488 |  | |

## RPC Communication

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
|  client can't get attachments which is set from server  |  P1 | https://github.com/apache/dubbo-go/issues/2641  |   |   |
| attachment 丢失  | P0 | https://github.com/apache/dubbo-go/issues/2752, https://github.com/apache/dubbo-go/issues/2582 | zhangcunli&文锋&梁嘉嘉 |   |
| common.URL 内存泄漏 |  P0 |  |  吴歆帆 |  doc：https://github.com/apache/dubbo-go/discussions/2750，https://github.com/apache/dubbo-go/discussions/2764，https://github.com/apache/dubbo-go/discussions/2770 罗颖韬 跟 歆帆沟通后，推进相关工作。  |
| 内存&goroutine 泄漏 | P0 |  https://github.com/apache/dubbo-go/issues/2722，https://github.com/apache/dubbo-go/issues/2709，https://github.com/apache/dubbo-go/issues/2699, https://github.com/apache/dubbo-go/issues/2683, https://github.com/apache/dubbo-go/issues/2678 |  歆帆&罗颖韬 |  |
| v3.2 使用问题 |  P0 | https://github.com/apache/dubbo-go/issues/2707  https://github.com/apache/dubbo-go/issues/2703 |  文锋  |  |
| data race 问题 |  P1 |  https://github.com/apache/dubbo-go/issues/2277 |  |  |
| 超时问题改进 |  P1 |  https://github.com/apache/dubbo-go/issues/2302 |  |  |
| 直连问题 |  P1 |  https://github.com/apache/dubbo-go/issues/2342 |  |  |
|  接口级别注册时，泛化调用需要请求两次才能正常返回结果 |  P2 | https://github.com/apache/dubbo-go/issues/2591 |  |  |
| Provides group version support for the reflection service | P1 | https://github.com/apache/dubbo-go/issues/2567 |  |  |
| 服务治理能力优化 |  P1 |  https://github.com/apache/dubbo-go/issues/2318 |  Alex |  |

### Java & Go

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
|   调用java服务端高版本返回的数据过大时报错 |  P1 | https://github.com/apache/dubbo-go/issues/2544  |   |   |
|  Failed to invoke the method com.***.****.XxxxService .No provider is available because can't connect server |  P1 |  https://github.com/apache/dubbo-go/issues/2607 |   |   |
| dubbo-go 调用JAVA-DUBBO 时 moniter 的相关问题 | P1 | https://github.com/apache/dubbo-go/issues/2431 |  |  |

## Registry

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| Same address cannot distinguish different registry center  |  P1  |  https://github.com/apache/dubbo-go/issues/2524     |      |        |     
| dubbo-go@v3.1.0获取不到nacos配置 | P1 | https://github.com/apache/dubbo-go/issues/2580 |  |  |
|  dubbo go与java使用nacos作为注册中心，获取应用metadata的方式不一致导致获取不到provider |  P1  |  https://github.com/apache/dubbo-go/issues/2543 |   |   |

## Codec Protocol

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| Rest protocol  | P1 | https://github.com/apache/dubbo-go/issues/2513 |  |  |
| dubbo protocol and dubbo-go-hessian2 can not process (*int32)(nil) corner case | P0 |  https://github.com/apache/dubbo-go/issues/2517 |  |  |
|  the default maxMsgLength for getty param |  P1  | https://github.com/apache/dubbo-go/issues/2619  |   |   |
|  [Proposal] Unified IDL control for multiple protocols |  P1 | https://github.com/apache/dubbo-go/issues/2595  |  |  |

### Protocol(triple)

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
|  triple 使用 |  P0 |  https://github.com/apache/dubbo-go/issues/2755 |  zhangcunli&歆帆 |  related discussion，https://github.com/apache/dubbo-go/discussions/2756  |
| Triple header/trailer usage pattern proposal |  P1 |  https://github.com/apache/dubbo-go/issues/2422 |  |  这里说明了新 triple 实现的一些细节问题  |
| 在 Triple 协议下，配置最大消息长度无效 | P1 | https://github.com/apache/dubbo-go/issues/2487 | |  |
 | Reverse package dependency found: triple is replying on server |  P1 | https://github.com/apache/dubbo-go/issues/2482 |  |  |
|  protoc-gen-triple 插件与生成代码package路径的讨论 |  P1 | https://github.com/apache/dubbo-go/issues/2475 |  |  |
| [DISCUSS] should server package support configuring more RPC features? |  P1 |  https://github.com/apache/dubbo-go/issues/2462 |  |  |
| Triple non-proto mode support | P2 |  https://github.com/apache/dubbo-go/issues/2491 |  | |
| Move sample code in protocol.triple.internal package to apache/dubbo-go-samples | P1 | https://github.com/apache/dubbo-go/issues/2498 |  |  |
|  Triple needs to support register Non-IDL service for backward compatibility |  P1  |  https://github.com/apache/dubbo-go/issues/2542  |   |   |
| Multi Protocols doesn't work on Nacos |  P1 | https://github.com/apache/dubbo-go/issues/2581 |  |  |
| triple request missed http header like scheme, host etc.  | P1  |  https://github.com/apache/dubbo-go/issues/2642 |   |   |
| can't go build on protoc-gen-go-triple   |  P1 | https://github.com/apache/dubbo-go/issues/2649  |   |   |

## obersavability

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| [Triple] Add XXX filter automatically when XXX is enabled |  P1 |https://github.com/apache/dubbo-go/issues/2505 |  | |
| dubbo-go 3.2 grafana 大盘 | P1 | https://github.com/apache/dubbo-go/issues/2520 |  |  |
|  dubbo v3 版本已经没有这个api设置日志对象的支持 |  P1  | https://github.com/apache/dubbo-go/issues/2526  |  P1 |   |
| Triple OpenTelemetry support  |  P1 |  https://github.com/apache/dubbo-go/issues/2554 |   |   |
| 可观测性改进 |  P1 |  https://github.com/apache/dubbo-go/issues/2315 |  |  | 

## tools

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| java 转 go的proto工具 | P0 | | 何亮、梁嘉嘉、杨泽睿  | dubbo java 海星 已经实现，何亮带着相关筒子继续推进。嘉嘉反馈：等待何亮一些工作完成后继续推进。 |

## long-term work

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
|  Summarized todos for #2441  | P1 | https://github.com/apache/dubbo-go/issues/2442 |  |  |
| Dubbo3 api design |  P1 |    https://github.com/apache/dubbo-go/issues/2441   |  |  |
| dubb-go and dubbo-java compatiable | P1 |  https://github.com/apache/dubbo-go/issues/2578 |  |  |
| 2024.04.26 weekly |  P1 |  https://github.com/apache/dubbo-go/issues/2667 |  |  |
| 2022 年制定的一些长期规划 |  P0 |  https://github.com/apache/dubbo-go/issues/2136 |  Alex |  |
| healthcheck的设计和未来版本的讨论 | P1 |  https://github.com/apache/dubbo-go/issues/2490 | FinalIT |  |  |
|  Sample and test-case tasks |  P1  |  https://github.com/apache/dubbo-go/issues/2608 |   |   |
| Some feature plan and thoughts  |  P1 |  https://github.com/apache/dubbo-go/issues/2610 |   |   |

## 评论与回复

本次采集时无评论。
