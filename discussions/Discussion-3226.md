# 20260301 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/3226)

- 编号：#3226
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2026-03-01T12:08:44Z
- 更新：2026-03-16T12:28:47Z
- 作者：AlexStocks

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

# 🧭 Dubbo-go 社区周报

| 项目            | 链接                                                         |
| --------------- | ------------------------------------------------------------ |
| gost            | https://github.com/dubbogo/gost                              |
| hessian2        | https://github.com/apache/dubbo-go-hessian2                  |
| pixiu           | https://github.com/apache/dubbo-go-pixiu/                    |
| pixiu-samples   | https://github.com/apache/dubbo-go-pixiu-samples             |
| dubbogo-samples | https://github.com/apache/dubbo-go-samples/issues            |

------

## 🧩 RPC Communication

| 项目                                                         | Issue/PR                                                | 负责人      | 进展说明        |
| ------------------------------------------------------------ | ------------------------------------------------------- | ----------- | --------------- |
| [BUG] Router has been added to new api, need to test the user case | [#3042](https://github.com/apache/dubbo-go/issues/3103) | jiale       | 01-18：跟进     |
| [提案] server/server.go中Serve优化                           | [#3042](https://github.com/apache/dubbo-go/issues/3042) | junfa       | 12-24: 待review |
| API 易用性改进                                               | [#2326](https://github.com/apache/dubbo-go/issues/2326) |  | 新 API 设计     |
| [讨论] Go 与 Java 互通时方法名大小写敏感性问题                                              | [#3162](https://github.com/apache/dubbo-go/issues/3162) |  |      |

------

## 🧱 Registry

| 项目         | Issue/PR             | 负责人         | 进展说明                            |
| ---------------- | ----------------------- | -------------- | ----------------------------------- |
| Support offline gracefully without registry notification | [#1977](https://github.com/apache/dubbo-go/issues/1977) | Yingtao,hanxin | 08-18: assign <br />11-30: 继续推进 <br />03-01: 已实现 [#3235](https://github.com/apache/dubbo-go/pull/3235) 需要review |

------

## ⚙️ Protocol

| 项目                                                         | Issue/PR                                                | 负责人                  | 进展说明                                   |
| ------------- | ------------------- | ----------------- | ----------------- |
| [Discuss] HTTP3 相关问题                                     | [#3030](https://github.com/apache/dubbo-go/issues/3030) | yuchen                  | 12-24: 已提pr，需要测试更多的场景          |
| 删除 protocol/dubbo3 与 protocol/grpc                        | [#3093](https://github.com/apache/dubbo-go/issues/3093) | caicai                  | 01-18: 暂时不能删除                        |
| dubbo-go-hessian 2 pr 处理                                   | [#3078](https://github.com/apache/dubbo-go/issues/3078) | yangzheng               | 12-24: 已经处理了，ci有问题                |
| [FEATURE] Enhanced HTTP/3 transport configuration options with support for core QUIC parameter settings | [#3102](https://github.com/apache/dubbo-go/issues/3102) | caicai                  | 12-24: 先出个提案<br />01-18: 继续推进     |
| [FEATURE] Introduce Router Cache to Enhance Routing Performance | [#3166](https://github.com/apache/dubbo-go/issues/3166) |                         |                                            |                                     |                                      |


------

## ☸️ K8s

| 项目                           | Issue/PR                                                | 负责人 | 进展说明 |
| ------------------------------ | ------------------------------------------------------- | ------ | -------- |
| 暴露 readiness 与 liveness API | [#2039](https://github.com/apache/dubbo-go/issues/2039) |xuetao    | 03-01: 已实现 [#3213](https://github.com/apache/dubbo-go/pull/3213) 需要review        |

------

## 🧠 Memory Leak

| 项目                                | Issue/PR                                                     | 负责人         | 进展说明                                                     |
| ----------------------------------- | ------------------------------------------------------------ | -------------- | ------------------------------------------------------------ |


------

## 🔧 Tools

| 项目 | Issue/PR | 负责人 | 进展说明 |
| ---- | -------- | ------ | -------- |
|      |          |        |          |

------

## 🔧 Gost

| 项目                | Issue/PR                                           | 负责人    | 进展说明 |
| ------------------- | -------------------------------------------------- | --------- | -------- |
|      |          |        |          |

------

## 🧪 Samples

| 项目                     | Issue/PR                                                | 负责人 | 进展说明 |
| ------------------------ | ------------------------------------------------------- | ------ | -------- |
| ChatClient & ChatModel 示例        | [#816](https://github.com/apache/dubbo-go-samples/issues/816) | -       | -                                         |
| 应用级泛化调用（Go 调用 Java）报错 | [#772](https://github.com/apache/dubbo-go-samples/issues/772) | -       | 10-26: 属于 config 问题，等待 config 更新 |

------

## 📖 Documentation

| 项目                     | Issue/PR                                                | 负责人 | 进展说明 |
| ------------------------ | ------------------------------------------------------- | ------ | -------- |
| 是否需要 code style 指南 | [#1755](https://github.com/apache/dubbo-go/issues/1755) | -      | -        |

------

## 🚀 Long-term Work

| 项目           | Issue/PR                                                | 负责人 | 进展说明 |
| -------------- | ------------------------------------------------------- | ------ | -------- |
| 功能规划与思考 | [#2610](https://github.com/apache/dubbo-go/issues/2610) | -      | -        |

## 评论与回复

本次采集时无评论。
