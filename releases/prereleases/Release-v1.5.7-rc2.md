# v1.5.7-rc2

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v1.5.7-rc2)

- 类型：预发布
- 发布日期：2021-07-27T01:13:07Z
- Release 标题：v1.5.7-rc2

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

## New Features

   - [Adding integration tests using dubbo-go-samples](https://github.com/apache/dubbo-go/pull/1278)

## Enhancement

- [Performance optimization: change time.After => time.NewTimer](https://github.com/apache/dubbo-go/pull/1293)
- [Doc: Update README]( https://github.com/apache/dubbo-go/pull/1282)
- [Support Key Func in ServiceEvent](https://github.com/apache/dubbo-go/pull/1285)
- [Support more parameter Settings](https://github.com/apache/dubbo-go/pull/1272)
- [Route call optimize](https://github.com/apache/dubbo-go/pull/1244)
- [Optimize conn check router](https://github.com/apache/dubbo-go/pull/1217)
- [Cluster interceptor support](https://github.com/apache/dubbo-go/pull/1206)

## Bugfixes

- [Fix registry dead lock in large scale condition](https://github.com/apache/dubbo-go/pull/1314)
- [Fix issue #1320: the client may panic in generic invocation when enable application service discovery](https://github.com/apache/dubbo-go/pull/1326)
- [Fix the inconsistent filepath key logic](https://github.com/apache/dubbo-go/pull/1289)
- [Fix: when zk remoting.EventTypeAdd event send fail, need delete the path from zk listener pathmap](https://github.com/apache/dubbo-go/pull/1273)
- [Fix: zkname](https://github.com/apache/dubbo-go/pull/1263)
- [Fix: Make config center metadata configuable](https://github.com/apache/dubbo-go/pull/1253)
- [Fix: add listen routerChain when NewBaseDirectory](https://github.com/apache/dubbo-go/pull/1250)
- [Fix: as a path for pr #1225](https://github.com/apache/dubbo-go/pull/1233)
- [Fix issue 1166: treat all zk child path url as new child](https://github.com/apache/dubbo-go/pull/1225)
- [Fix: #1214 - go race detect](https://github.com/apache/dubbo-go/pull/1220)
- [Fix: generic method timeout](https://github.com/apache/dubbo-go/pull/1338)
