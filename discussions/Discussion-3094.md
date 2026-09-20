# 20251130 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/3094)

- 编号：#3094
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2025-11-30T13:11:40Z
- 更新：2026-02-13T02:16:21Z
- 作者：Alanxtl

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

# 🧭 Dubbo-go 社区周报

| 项目              | 链接                                                                                                                                               |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| gost            | [https://github.com/dubbogo/gost](https://github.com/dubbogo/gost)                                                                               |
| hessian2        | [https://github.com/apache/dubbo-go-hessian2](https://github.com/apache/dubbo-go-hessian2)                                                       |
| pixiu           | [https://github.com/dubbo-go-pixiu/dubbo-go-pixiu.github.io/discussions](https://github.com/dubbo-go-pixiu/dubbo-go-pixiu.github.io/discussions) |
| pixiu-samples   | [https://github.com/apache/dubbo-go-pixiu-samples](https://github.com/apache/dubbo-go-pixiu-samples)                                             |
| dubbogo-samples | [https://github.com/apache/dubbo-go-samples/issues](https://github.com/apache/dubbo-go-samples/issues)                                           |

---

## 🧩 RPC Communication

| 项目                                                | Issue/PR                                                | 负责人                    | 进展说明                        |
| ------------------------------------------------- | ------------------------------------------------------- | ---------------------- | --------------------------- |
| [FEATURE] Expose the API of Router                | [#3045](https://github.com/apache/dubbo-go/issues/3045) | zhangqi, fengrui       | 10-26: zhangqi 已确定修改方案      |
|[提案] server/server.go中Serve优化        | [#3042](https://github.com/apache/dubbo-go/issues/3042) | junfa| -                           |
|[BUG] gost lint fail| [#3081](https://github.com/apache/dubbo-go/issues/3081) | yangzheng    |  |
| API 易用性改进                                                    | [#2326](https://github.com/apache/dubbo-go/issues/2326)|     | 新 API 设计 |

---

## 🧱 Registry

| 项目                                                       | Issue/PR                                                | 负责人     | 进展说明                                                                 |
| -------------------------------------------------------- | ------------------------------------------------------- | ------- | -------------------------------------------------------------------- |
| Support offline gracefully without registry notification | [#1977](https://github.com/apache/dubbo-go/issues/1977) | yingtao | 08-18: assign </br> 11-30: 继续推进 |

---

## ⚙️ Protocol

| 项目                                 | Issue/PR                                                | 负责人   | 进展说明    |
| ---------------------------------- | ------------------------------------------------------- | ----- | ------- |
|[FEATURE] Implement Triple Client Pool | [#3087](https://github.com/apache/dubbo-go/issues/3087) | Aetherance| -       |
|[FEATURE] support CORS for Triple | [#3089](https://github.com/apache/dubbo-go/issues/3089) | zecheng| -       |
| [Discuss] HTTP3 相关问题               | [#3030](https://github.com/apache/dubbo-go/issues/3030) | yuchen| -       |
| 删除 protocol/dubbo3 与 protocol/grpc | [#3093](https://github.com/apache/dubbo-go/issues/3093) | caicai |    |
| backupCodec 导致服务端序列化协议设置无效                        | [#2875](https://github.com/apache/dubbo-go/issues/2875) | zecheng | 11-16: assign|
| Rest 协议支持                          | [#2513](https://github.com/apache/dubbo-go/issues/2513) | caicai    | 11-16: assign  |
| 应用级服务发现：分组订阅、泛化场景测试                | [#2077](https://github.com/apache/dubbo-go/issues/2077) | tianhao |11-16: assign|
| Support triple generic call        | -                                                       | 清玉    | -       |
| dubbo-go-hessian 2 pr 处理 | [3078](https://github.com/apache/dubbo-go/issues/3078)    | yangzheng    | -       |

---

## ☸️ K8s

| 项目                          | Issue/PR                                                | 负责人 | 进展说明     |
| --------------------------- | ------------------------------------------------------- | --- | -------- |
| 暴露 readiness 与 liveness API | [#2039](https://github.com/apache/dubbo-go/issues/2039) | -   | -  |

---

## 🧠 Memory Leak

| 项目                            | Issue/PR                                                                                                        | 负责人     | 进展说明                                                                                                                                  |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `common.URL`、内存与 goroutine 泄漏 | [#2683](https://github.com/apache/dubbo-go/issues/2683)、[#2678](https://github.com/apache/dubbo-go/issues/2678) | 吴歆帆、罗颖韬 | 参考讨论：[2750](https://github.com/apache/dubbo-go/discussions/2750)、[2764](https://github.com/apache/dubbo-go/discussions/2764)，与歆帆沟通后推进 |

---

## 🔧 Tools

| 项目                          | Issue/PR                                                | 负责人    | 进展说明                    |
| --------------------------- | ------------------------------------------------------- | ------ | ----------------------- |

---

## 🧪 Samples

| 项目                         | Issue/PR                                                                            | 负责人           | 进展说明                             |
| -------------------------- | ----------------------------------------------------------------------------------- | ------------- | -------------------------------- |
| 优化代码中的 `time.Sleep` 实现     | [#915](https://github.com/apache/dubbo-go-samples/issues/915)                       | zecheng  |  |
| ChatClient & ChatModel 示例  | [#816](https://github.com/apache/dubbo-go-samples/issues/816)                       | -             | -                                |
| 应用级泛化调用（Go 调用 Java）报错      | [#772](https://github.com/apache/dubbo-go-samples/issues/772)                       | -             | 10-26: 属于 config 问题，等待 config 更新 |

---

## 📖 Documentation

| 项目                 | Issue/PR                                                | 负责人 | 进展说明 |
| ------------------ | ------------------------------------------------------- | --- | ---- |
| 文档结构优化设想           | [#2153](https://github.com/apache/dubbo-go/issues/2153) | -   | -    |
| dubbo-go 文档完善      | [#2137](https://github.com/apache/dubbo-go/issues/2137) | -   | -    |
| 是否需要 code style 指南 | [#1755](https://github.com/apache/dubbo-go/issues/1755) | -   | -    |

---

## 🚀 Long-term Work

| 项目                                                           | Issue/PR                                                                                                                                                                | 负责人    | 进展说明     |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 功能规划与思考                                                      | [#2610](https://github.com/apache/dubbo-go/issues/2610)                                                                                                                 | -      | -        |

## 评论与回复

本次采集时无评论。
