# 2024-11-08 weekly

[讨论目录](https://github.com/apache/dubbo-go/wiki/Discussions) · [GitHub 原讨论](https://github.com/apache/dubbo-go/discussions/2742)

- 编号：#2742
- 分类：General
- 状态：已关闭 / 无已采纳答案
- 创建：2024-11-08T14:11:22Z
- 更新：2026-02-13T02:12:48Z
- 作者：AlexStocks

> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) 核对。快照日期：2026-09-20。

## 讨论正文

| Item                  | Priority | Issue/Pr | Owner                            | Description                                                  |
| --------------------- | -------- | -------- | -------------------------------- | ------------------------------------------------------------ |
| triple 协议           | P0       |          | 方泽亚、史凤瑞、叶凯乐、孙浩然     | 1. triple协议的链接与可用性管理，参考grpc-go等keepalive机制 2. triple与dubbo3/grpc之间的关系<br/>3 连接实现咨询文峰 |
| 统一配置              | P1       |          | 唐启文、王一博、徐战潮           | 配置统一，解决配置不生效、位置分散、启动流程不清晰等问题 1. config与global.config配置整合，当初global.config从设计上是取代config，目前还未全部完成 2. config掏空，保留老用户兼容性 3. config包中的启动动作迁移，移到server/client等位置 4. 开放一些协议层配置 |
| 包依赖关系            | P0       |     嘉嘉: issue：https://github.com/apache/dubbo-go/issues/2741  | 张文锋、梁嘉嘉、罗颖韬           | common/extension config/global server/client protocol registry/metadata |
| java 转 go的proto工具 | P0       |          | 何亮、梁嘉嘉、杨泽睿             | 把 Java 转成 proto 文件：<br/> 1 当前情况，支持 proto 文件生成 Java 文件；<br/> 2 反向实现 Java 转成 proto 文件<br/> |
| dubbo-admin           | P0       |          | 吴歆帆、罗颖韬、马超、郭暾、肖坡 | dubbo-admin 一半是 console 控制台，一半想做 dubbo 控制面，控制面借鉴 istio； 想推进新版本的编写，交叉编译 |
| error分类             | P0       |          |                                  |                                                              |
| 优雅停机              | P0       |          |                                  |                                                              |
| 服务发现              | P0       |          |                                  |                                                              |
| 优雅停机              | P0       |          |                                  |                                                              |
| xds                   | P0       |          | 王一博                           |                                                              |



## 评论与回复

本次采集时无评论。
