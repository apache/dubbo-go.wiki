# 2024-12-15 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2761)

- 编号：#2761
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2024-12-15T11:57:29Z
- 更新：2026-02-13T02:13:01Z
- 作者：AlexStocks

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

| Item  | Priority | Issue/Pr | Owner | Description  |
| ---- | ----- | ----- | ----- | ---- |
| 分支管理 | P0 |  | 张文峰&xinfan |  develop 分支为开发文职，master 分支保持稳定可运行，随时可用于发版  |
| triple 协议 | P0 | | 吴歆帆、方泽亚、史凤瑞、叶凯乐、孙浩然 | keepalive (xinfan+zeyang)，代码已经合并到 develop 分支；后续可以基于基于 dubbogo 自身的 triple 改进继续改进: dubbogo/triple grpc-h2 分支保存 grpc 版本的 triple，develop&main 分支保存基于 Go 标准库 http2 的 triple 实现； |
| 统一配置 | P1  |  |   | 无进展   |
| 包依赖关系 | P2 | 嘉嘉: issue：[[#2741](https://github.com/apache/dubbo-go/issues/2741)](https://github.com/apache/dubbo-go/issues/2741) | 张文锋、梁嘉嘉、罗颖韬           | 嘉嘉画一个依赖关系图 |
| java 转 go的proto工具 | P0 | | 何亮、梁嘉嘉、杨泽睿  | dubbo java 海星 已经实现，何亮带着相关筒子继续推进。何亮 反馈：海星的 PR 已经合并，嘉嘉和泽睿推进后续工作。 |
| dubbo-admin | P0  |  | 吴歆帆、罗颖韬、马超、郭暾、肖坡 | 军哥比较忙，还未进行交流，暂无进展 |
| common.URL 内存泄漏 |  P0 |  |  吴歆帆 |  doc：https://github.com/apache/dubbo-go/discussions/2750  |

## 评论与回复

本次采集时无评论。
