# 2025-08-03 weeklly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2965)

- 编号：#2965
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2025-08-03T13:36:26Z
- 更新：2026-02-13T02:14:54Z
- 作者：1kasa

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

| Item            | Link                                                         |
| --------------- | ------------------------------------------------------------ |
| gost            | https://github.com/dubbogo/gost                              |
| hessian2        | https://github.com/apache/dubbo-go-hessian2                  |
| pixiu           | https://github.com/dubbo-go-pixiu/dubbo-go-pixiu.github.io/discussions |
| pixiu-samples   | https://github.com/apache/dubbo-go-pixiu-samples             |
| dubbogo samples | https://github.com/apache/dubbo-go-samples/issues            |
| ospp 2025       | [#2801](https://github.com/apache/dubbo-go/issues/2801)      |

## RPC Communication

| Item                                                         | Priority | Issue/Pr                                                | Owner      | Description                                                  |
| ------------------------------------------------------------ | -------- | ------------------------------------------------------- | ---------- | ------------------------------------------------------------ |
| 应用级服务发现在分组订阅、泛化下测试                         | P1       | [#2077](https://github.com/apache/dubbo-go/issues/2077) |            |                                                              |
| Support offline gracefully without registry notification.    | P1       | [#1977](https://github.com/apache/dubbo-go/issues/1977) |        |                                                   |
| Prompt [i/0 timeout] after calling the service multiple times | P1       | [#1868](https://github.com/apache/dubbo-go/issues/1868) | 玉林       | 正在复现，08-03未到会                                        |
| Package dependency optimization                              | P1       | [#2741](https://github.com/apache/dubbo-go/issues/2741) | 泽亚，文峰 | 5-18 分配出去了， 稳步进行中                                 |
| backupCodec makes it meaningless to set serialization protocols on the server side | P1       | [#2875](https://github.com/apache/dubbo-go/issues/2875) | 清玉       | 先不急                                                       |
| Update the template of tools/dubbogo-cli and check the compatibility of tools/dubbogo-cli | P1       | [#2921](https://github.com/apache/dubbo-go/issues/2921) | 雪涛       | Ci没过，重命名tools|
| 项目配置文件，动态修改增强                                   | P1       | [#2925](https://github.com/apache/dubbo-go/issues/2925) | 清玉       |                                                              |
### Registry

| Item                                             | Priority | Issue/Pr                                                | Owner | Description |
| ------------------------------------------------ | -------- | ------------------------------------------------------- | ----- | ----------- |
| Update the dependency of go-zookeeper in dubbogo | P0       | [#2948](https://github.com/apache/dubbo-go/issues/2948) | 锦涛  |    跟进中         |

### Protocol

| Item                                     | Priority | Issue/Pr                                                | Owner  | Description |
| ---------------------------------------- | -------- | ------------------------------------------------------- | ------ | ----------- |
| Delete protocol/dubbo3 and protocol/grpc | P1       | [#2894](https://github.com/apache/dubbo-go/issues/2894) | sirui  | 先不急      |
| the default maxMsgLength for getty param | P1       | [#2619](https://github.com/apache/dubbo-go/issues/2619) | 吴歆帆 |             |
| Rest protocol                            | P1       | [#2513](https://github.com/apache/dubbo-go/issues/2513) | 孝宇   |             |

### triple protocol

| Item                                       | Priority | Issue/Pr                                               | Owner  | Description |
| ------------------------------------------ | -------- | ------------------------------------------------------ | ------ | ----------- |
| support triple generic call                | P0       |                                                        | 方泽亚，清玉 | 跟进中      |
| ut failure of TestUnavailableIfHostInvalid | P1       | [2851](https://github.com/apache/dubbo-go/issues/2851) | 泽亚   | 跟进中      |

### K8s

| Item                                                         | Priority | Issue/Pr                                                | Owner  | Description |
| ------------------------------------------------------------ | -------- | ------------------------------------------------------- | ------ | ----------- |
| feat: Introducing informer mechanism into the k8s registry   | P1       | [#2065](https://github.com/apache/dubbo-go/issues/2065) |  |             |
| Expose readiness and liveness apis so the process's status can be detected by the scheduling cluster like K8S. | P1       | [#2039](https://github.com/apache/dubbo-go/issues/2039) |  | k8s         |

### memory leak

| Item                              | Priority | Issue/Pr         | Owner          | Description                                                  |
| --------------------------------- | -------- | ---------------- | -------------- | ------------------------------------------------------------ |
| common.URL,、内存、goroutine 泄漏 | P0       | issue 2683, 2678 | 吴歆帆、罗颖韬 | doc：https://github.com/apache/dubbo-go/discussions/2750，https://github.com/apache/dubbo-go/discussions/2764 跟 歆帆沟通后，推进相关工作。 参考dubbo-go-samples的URL dubbo-go-pixiu-samples |

### Dubbo kubernetes

| Item                                                         | Priority | Issue/Pr | Owner | Description              |
| ------------------------------------------------------------ | -------- | -------- | ----- | ------------------------ |
| 1.dubbo-kubernetes项目改名 2.项目中的half等模式改名，未来版本去掉模式概念 3.讨论周会时间变更到与dubbogo时间一致4.存储使用数据库（内存不考虑）5.proxy mesh不是主要功能（不急），先完善dubbo admin本来的功能（制定roadmap）6.架构重构 |          |          | 陈才  | dubbo-kubernetes讨论结果 |

## obersavability

| Item                         | Priority | Issue/Pr                                | Owner  | Description |
| ---------------------------- | -------- | --------------------------------------- | ------ | ----------- |
| dubbo-go 3.2 grafana 大盘    | P1       | [#2520](https://github.com/apache/dubbo-go/issues/2520) |   雪涛     |             |
| Triple OpenTelemetry support | P1       | [#2554](https://github.com/apache/dubbo-go/issues/2554) | 方泽亚 |             |

# tools

| Item                             | Priority | Issue/Pr                                                | Owner | Description |
| -------------------------------- | -------- | ------------------------------------------------------- | ----- | ----------- |
# samples
| Item                             | Priority | Issue/Pr                                                | Owner | Description |
| -------------------------------- | -------- | ------------------------------------------------------- | ----- | ----------- |
| Failed to get app metadata | P1       | [#869](https://github.com/apache/dubbo-go-samples/issues/869) |  清玉 |          |
|  compatibility工作 | P1       | [#compatibility](https://github.com/apache/dubbo-go-samples/tree/main/compatibility) | 锦涛| 
# doc

| Item                      | Priority | Issue/Pr                                                | Owner | Description |
| ------------------------- | -------- | ------------------------------------------------------- | ----- | ----------- |
| If we need a code style?  | P2       | [1755 ](https://github.com/apache/dubbo-go/issues/1755) |       |             |
| dubbo-go文档              | P2       | [2137](https://github.com/apache/dubbo-go/issues/2137)  |       |             |
| Dubbo Go 文档结构优化设想 | P2       | [2153](https://github.com/apache/dubbo-go/issues/2153)  |       |             |


## long-term work

| Item                                                         | Priority | Issue/Pr                                                     | Owner  | Description    |
| ------------------------------------------------------------ | -------- | ------------------------------------------------------------ | ------ | -------------- |
| API易用性改进                                                | P1       | [#2265](https://github.com/apache/dubbo-go/issues/2265), [#2326](https://github.com/apache/dubbo-go/issues/2326) | 方泽亚 | New API design |
| Summarized todos for [#2441](https://github.com/apache/dubbo-go/issues/2441) | P1       | [#2442](https://github.com/apache/dubbo-go/issues/2442)      | 方泽亚 |                |
| dubb-go and dubbo-java compatiable                           | P1       | [#2578](https://github.com/apache/dubbo-go/issues/2578)      |        |                |
| 2024.04.26 weekly                                            | P1       | [#2667](https://github.com/apache/dubbo-go/issues/2667)      |        |                |
| 2022 年制定的一些长期规划                                    | P0       | [#2136](https://github.com/apache/dubbo-go/issues/2136)      | Alex   |                |
| healthcheck的设计和未来版本的讨论                            | P1       | [#2490](https://github.com/apache/dubbo-go/issues/2490)      | FinalT |                |
| Sample and test-case tasks                                   | P1       | [#2608](https://github.com/apache/dubbo-go/issues/2608)      |        |                |
| Some feature plan and thoughts                               | P1       | [#2610](https://github.com/apache/dubbo-go/issues/2610)      |        |                |
| 包依赖关系                                                   | P2       | [#2377](https://github.com/apache/dubbo-go/issues/2377)，[#2343](https://github.com/apache/dubbo-go/issues/2343)，[#2741](https://github.com/apache/dubbo-go/issues/2741) |        |                |



## 评论与回复

本次采集时无评论。
