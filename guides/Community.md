# 社区与贡献

[首页](https://github.com/apache/dubbo-go/wiki/Home) · [全部 Discussions](https://github.com/apache/dubbo-go/wiki/Discussions) · [发布说明](https://github.com/apache/dubbo-go/wiki/Releases) · [历史路线图](https://github.com/apache/dubbo-go/wiki/Roadmap)

这里区分使用问答、设计讨论、周会记录和正式发布信息。当前采集包含 56 个 Discussion，其中 47 个已关闭；关闭的会议记录和已关闭问答同样可查。

## 重点讨论导读

| 主题 | 资料 | 如何使用 |
| --- | --- | --- |
| 双向流与连接复用 | [#2756](https://github.com/apache/dubbo-go/wiki/Discussion-2756) | 已采纳问答；记录特定版本环境和复现实验 |
| common.URL 内存分析 | [#2764](https://github.com/apache/dubbo-go/wiki/Discussion-2764) | 排查方法与关联问题；本次快照仍打开 |
| Metadata 设计 | [#3300](https://github.com/apache/dubbo-go/wiki/Discussion-3300)、[审查 #3342](https://github.com/apache/dubbo-go/wiki/Discussion-3342) | 设计背景与审查意见；不视为最终规范 |
| Nacos v3 | [升级方案 #3318](https://github.com/apache/dubbo-go/wiki/Discussion-3318) | 兼容性与验证计划；需要结合实际版本实施 |
| Triple 性能 | [OSPP 2026 #3673](https://github.com/apache/dubbo-go/wiki/Discussion-3673) | 基线、profile、实验修订、优化计划与评论 |
| 3.3.1 发版介绍 | [#3138](https://github.com/apache/dubbo-go/wiki/Discussion-3138) | 与 [GitHub Release](https://github.com/apache/dubbo-go/wiki/Release-v3.3.1) 和 CHANGELOG 对照 |
| AI 方向 | [提案 #3454](https://github.com/apache/dubbo-go/wiki/Discussion-3454) | 架构方向提案，不能直接写进已发布功能列表 |
| 社区最近一轮收录周报 | [2026-09-05 #3719](https://github.com/apache/dubbo-go/wiki/Discussion-3719) | 查看任务记录，再从关联 issue／PR 核对后续状态 |

周会记录完整保留在 [讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions)，按分类和创建日期查阅。会议正文内引用的分支、负责人、TODO 与进度属于当时的记录，不代表今天仍然有效。

## 如何贡献

主仓库的 [CONTRIBUTING](https://github.com/apache/dubbo-go/wiki/Repository-CONTRIBUTING) 是本次收录的贡献入口。它说明默认分支为 `main`、release 分支用于 backport、PR 标题格式、issue 关联与 Signed-off-by 等要求。开始修改前应再次核对仓库当前规则，历史 [提交规范](https://github.com/apache/dubbo-go/wiki/notice-of-committing-codes) 仅用于追溯。

文档反馈应附上页面、适用版本、对应源代码／Release／Discussion，以及可复现的不一致。当前 Wiki 的来源快照和更新步骤见 [文档维护](https://github.com/apache/dubbo-go/wiki/Maintenance)。

## 发布流程的历史资料

[旧发版指南](https://github.com/apache/dubbo-go/wiki/How-to-release-a-new-version) 记录了当时 NOTICE、License、测试和发布文档检查项；它保留在历史档案中，不能替代当前 Apache 项目实际发布流程。[全部 Release](https://github.com/apache/dubbo-go/wiki/Releases) 用于追踪已公开发布的版本。
