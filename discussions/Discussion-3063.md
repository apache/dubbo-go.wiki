# 20251026 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/3063)

- 编号：#3063
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2025-10-26T13:33:44Z
- 更新：2026-02-13T02:15:53Z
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
| [提案] `server/server.go` 中 Serve 优化                | [#3033](https://github.com/apache/dubbo-go/issues/3033) | -                      | -                           |
| Package dependency optimization                   | [#2741](https://github.com/apache/dubbo-go/issues/2741) | 锦涛、泽亚                  | 09-30: zeya & sirui 需要继续推进</br>10-26: #3054 #3034 #3029 待审 |
| 项目配置文件动态修改增强                                      | [#2925](https://github.com/apache/dubbo-go/issues/2925) | 孝宇                     | 10-26: #2992 待合并            |
| Prompt [i/o timeout] after multiple service calls | [#1868](https://github.com/apache/dubbo-go/issues/1868) | wangyangzheng (yumosx) | 09-30: 转交给 yangzheng </br> 10-26: 未复现成功                 |

---

## 🧱 Registry

| 项目                                                       | Issue/PR                                                | 负责人     | 进展说明                                                                 |
| -------------------------------------------------------- | ------------------------------------------------------- | ------- | -------------------------------------------------------------------- |
| [BUG] dubbo-go3.3 client 调用 3.1 server 时兼容性问题            | [#3051](https://github.com/apache/dubbo-go/issues/3051) | tianhao | 10-26: 尝试复现                                                           |
| [BUG] dubbo-go 3.3.0 无法发现 Java Dubbo 2.5.7 注册服务          | [#3033](https://github.com/apache/dubbo-go/issues/3033) | yuchen  | 10-26: 尝试复现                                                           |
| Update dependency of go-zookeeper                        | [#2948](https://github.com/apache/dubbo-go/issues/2948) | 锦涛、天浩   | 10-26: PR [#11](https://github.com/dubbogo/go-zookeeper/pull/11) 才哥 review </br> 10-26: PR [#11](https://github.com/dubbogo/go-zookeeper/pull/11) 待合并 |
| Support offline gracefully without registry notification | [#1977](https://github.com/apache/dubbo-go/issues/1977) | -       | -                                                                    |

---

## ⚙️ Protocol

| 项目                                 | Issue/PR                                                | 负责人   | 进展说明    |
| ---------------------------------- | ------------------------------------------------------- | ----- | ------- |
| [Discuss] HTTP3 相关问题               | [#3030](https://github.com/apache/dubbo-go/issues/3030) | -     | -       |
| 删除 protocol/dubbo3 与 protocol/grpc | [#2894](https://github.com/apache/dubbo-go/issues/2894) | sirui | 暂缓处理    |
| backupCodec 导致服务端序列化协议设置无效                        | [#2875](https://github.com/apache/dubbo-go/issues/2875) | 清玉                     | 暂缓处理                        |
| Rest 协议支持                          | [#2513](https://github.com/apache/dubbo-go/issues/2513) | 孝宇    | -       |
| 应用级服务发现：分组订阅、泛化场景测试                | [#2077](https://github.com/apache/dubbo-go/issues/2077) | -     | -       |
| Support triple generic call        | -                                                       | 清玉    | -       |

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
| `protoc-gen-go-triple` 工具优化 | [#3052](https://github.com/apache/dubbo-go/issues/3052) | caicai | 10-26: caicai 正在 review |

---

## 🧪 Samples

| 项目                         | Issue/PR                                                                            | 负责人           | 进展说明                             |
| -------------------------- | ----------------------------------------------------------------------------------- | ------------- | -------------------------------- |
| 优化代码中的 `time.Sleep` 实现     | [#915](https://github.com/apache/dubbo-go-samples/issues/915)                       | -             | 暂缓处理 |
| 集成测试配置中心报错 | [#912](https://github.com/apache/dubbo-go-samples/issues/912)                       | zhenqiang     | -                                |
| 增强 cross-test 测试           | [#837](https://github.com/apache/dubbo-go-samples/issues/837)                       | -             | -                                |
| ChatClient & ChatModel 示例  | [#816](https://github.com/apache/dubbo-go-samples/issues/816)                       | -             | -                                |
| 应用级泛化调用（Go 调用 Java）报错      | [#772](https://github.com/apache/dubbo-go-samples/issues/772)                       | -             | 10-26: 属于 config 问题，等待 config 更新 |
| Failed to get app metadata | [#869](https://github.com/apache/dubbo-go-samples/issues/869)                       | 清玉、zhongjunfa | 09-30: zhongjunfa 没复现出来 </br> 10-26: sirui 复现后再判断是否关闭          |
| Compatibility 工作           | [compatibility](https://github.com/apache/dubbo-go-samples/tree/main/compatibility) | 锦涛            | -                                |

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
| Weekly 汇总 (2024.04.26)                                       | [#2667](https://github.com/apache/dubbo-go/issues/2667)                                                                                                                 | -      | -        |
| Dubbo-go 与 Dubbo-Java 兼容性                                    | [#2578](https://github.com/apache/dubbo-go/issues/2578)                                                                                                                 | -      | -        |
| Healthcheck 设计与未来版本讨论                                        | [#2490](https://github.com/apache/dubbo-go/issues/2490)                                                                                                                 | FinalT | -        |
| 功能规划与思考                                                      | [#2610](https://github.com/apache/dubbo-go/issues/2610)                                                                                                                 | -      | -        |
| Samples & Test-case 任务                                       | [#2608](https://github.com/apache/dubbo-go/issues/2608)                                                                                                                 | -      | -        |
| API 易用性改进                                                    | [#2326](https://github.com/apache/dubbo-go/issues/2326)、[#2265](https://github.com/apache/dubbo-go/issues/2265)                                                         | 方泽亚    | 新 API 设计 |
| 包依赖关系整理                                                      | [#2741](https://github.com/apache/dubbo-go/issues/2741)、[#2377](https://github.com/apache/dubbo-go/issues/2377)、[#2343](https://github.com/apache/dubbo-go/issues/2343) | -      | -        |
| [#2441](https://github.com/apache/dubbo-go/issues/2441) 任务总结 | [#2442](https://github.com/apache/dubbo-go/issues/2442)                                                                                                                 | 方泽亚    | -        |
| 2022 年长期规划                                                   | [#2136](https://github.com/apache/dubbo-go/issues/2136)                                                                                                                 | Alex   | -        |

## 评论与回复

本次采集时无评论。
