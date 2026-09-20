# 2024-09-27 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2735)

- 编号：#2735
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2024-09-27T14:02:51Z
- 更新：2026-02-13T02:12:19Z
- 作者：chickenlj

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

## 会议纪要

### 任务四：triple协议。吴歆帆、云兴、唐启文、徐战潮、如漫
1. triple协议的链接与可用性管理，参考grpc-go等keepalive机制。徐战潮、如漫
2. triple与dubbo3/grpc之间的关系，徐战潮

### 任务一：配置统一，解决配置不生效、位置分散、启动流程不清晰等问题。唐启文、王一博、徐战潮一起跟进
1. config与global.config配置整合，当初global.config从设计上是取代config，目前还未全部完成
2. config掏空，保留老用户兼容性
3. config包中的启动动作迁移，移到server/client等位置
4. 开放一些协议层配置

### 任务二：包依赖关系，需要重新明确任务范围和目标。张文锋，培养1-2新人来做
一些影响比较大的相关包如下：
● common/extension
● config/global
● server/client
● protocol
● registry/metadata

### 任务五： error分类，陶明宇

### 其他任务：
● 优雅停机
● 服务发现
● xds，王一博
● java转go的proto工具



## 评论与回复

本次采集时无评论。
