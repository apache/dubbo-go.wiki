# v1.1.0

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v1.1.0)

- 类型：框架正式版
- 发布日期：2019-09-06T17:33:21Z
- Release 标题：v1.1.0: the first release after transferred to apache

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

### New Features

- Support Java bigdecimal<https://github.com/apache/dubbo-go/pull/126>；
- Support all JDK exceptions<https://github.com/apache/dubbo-go/pull/120>；
- Support multi-version of service<https://github.com/apache/dubbo-go/pull/119>；
- Allow user set custom params for registry<https://github.com/apache/dubbo-go/pull/117>；
- Support zookeeper config center<https://github.com/apache/dubbo-go/pull/99>；
- Failsafe/Failback  Cluster Strategy<https://github.com/apache/dubbo-go/pull/136>;

### Enhancement

- Use time wheel instead of time.After to defeat timer object memory leakage<https://github.com/apache/dubbo-go/pull/130> ；

### Bugfixes

- Preventing dead loop when got zookeeper unregister event<https://github.com/apache/dubbo-go/pull/129>；
- Delete ineffassign<https://github.com/apache/dubbo-go/pull/127>；
- Add wg.Done() for mockDataListener<https://github.com/apache/dubbo-go/pull/118>；
- Delete wrong spelling words<https://github.com/apache/dubbo-go/pull/107>；
- Use sync.Map to defeat from gettyClientPool deadlock<https://github.com/apache/dubbo-go/pull/106>；
- Handle panic when function args list is empty<https://github.com/apache/dubbo-go/pull/98>；
- url.Values is not safe map<https://github.com/apache/dubbo-go/pull/172>;
