# v1.5.7

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v1.5.7)

- 类型：框架正式版
- 发布日期：2021-09-21T13:59:58Z
- Release 标题：v1.5.7

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

### New Features
- [Feature: Enable filter and cluster when client consumer provider directly](https://github.com/apache/dubbo-go/pull/1181)
- [Feature: Change client_pool](https://github.com/apache/dubbo-go/pull/1171)
- [Feature: Nacos for service_discovery support namespace](https://github.com/apache/dubbo-go/pull/1127)
- [Feature: Format use gofumpt](https://github.com/apache/dubbo-go/pull/1121)
- [Feature: Add some log when the router.Route return empty invokers](https://github.com/apache/dubbo-go/pull/1158)
- [Feature: Added more event distribution types and improved event distribution mechanism for 1.5](https://github.com/apache/dubbo-go/pull/1405)

### Enhancement
- [Enhancement: remove zk test in 1.5](https://github.com/apache/dubbo-go/pull/1363)
- [Enhancement: Change ServiceName like Java Style on Nacos for 1.5](https://github.com/apache/dubbo-go/pull/1377)
- [Enhancement: feat(getty): upgrade getty version to 1.4.5 for dubbo-go 1.5](https://github.com/apache/dubbo-go/pull/1378)

### Bugfixes
- [Fix: modify map use in nacos service_discovery; Fix issue-1165](https://github.com/apache/dubbo-go/pull/1169)
- [Fix: issue #1151 - router from CONF_ROUTER_FILE_PATH doesn't take affect](https://github.com/apache/dubbo-go/pull/1176)
- [Fix: delete a service provider when using k8s hpa](https://github.com/apache/dubbo-go/pull/1154)
- [Fix: panic: sync: negative WaitGroup counter](https://github.com/apache/dubbo-go/pull/1129)
- [Fix: the black list bug and make ConnCheckRouter work well](https://github.com/apache/dubbo-go/pull/1287)
- [Fix: deadlock](https://github.com/apache/dubbo-go/pull/1314)
- [Fix: struct2MapAll logics](https://github.com/apache/dubbo-go/pull/1356)
- [Fix: nacos unit test runs incorrectly in some cases](https://github.com/apache/dubbo-go/pull/1374)
- [Fix: ut, replace, hash problem](https://github.com/apache/dubbo-go/pull/1376)
- [Fix: the exception when tcp timeout is less than 1s for 1.5](https://github.com/apache/dubbo-go/pull/1388)

### Milestone:
- [https://github.com/apache/dubbo-go/milestone/15?closed=1](https://github.com/apache/dubbo-go/milestone/15?closed=1)
