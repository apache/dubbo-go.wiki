# v1.5.7-rc1

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v1.5.7-rc1)

- 类型：预发布
- 发布日期：2021-05-17T01:29:09Z
- Release 标题：v1.5.7-rc1

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

### Enhancement
- [Ftr: enable filter and cluster when client consumer provider directly](https://github.com/apache/dubbo-go/pull/1181)
- [change client_pool](https://github.com/apache/dubbo-go/pull/1171)
- [nacos for service_discovery support namespace](https://github.com/apache/dubbo-go/pull/1127)
- [feat: format use gofumpt](https://github.com/apache/dubbo-go/pull/1121)
- [Feature: Add some log when the router.Route return empty invokers](https://github.com/apache/dubbo-go/pull/1158)

### Bugfixes
- [modify map use in nacos service_discovery; Fix issue-1165](https://github.com/apache/dubbo-go/pull/1169)
- [fix: issue #1151 - router from CONF_ROUTER_FILE_PATH doesn't take affect](https://github.com/apache/dubbo-go/pull/1176)
- [Fix: delete a service provider when using k8s hpa](https://github.com/apache/dubbo-go/pull/1154)
- [fix panic: sync: negative WaitGroup counter](https://github.com/apache/dubbo-go/pull/1129)

### Dependencies
- [upgrade nacos version](https://github.com/apache/dubbo-go/pull/1116)

Milestone:
- [https://github.com/apache/dubbo-go/milestone/11](https://github.com/apache/dubbo-go/milestone/11?closed=1)
