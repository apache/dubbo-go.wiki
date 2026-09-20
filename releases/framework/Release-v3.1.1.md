# v3.1.1

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v3.1.1)

- 类型：框架正式版
- 发布日期：2024-03-05T08:28:10Z
- Release 标题：v3.1.1

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

## Bugfixes
* Fix metrics path set in config does not work, https://github.com/apache/dubbo-go/pull/2553
* Fix retry time calculation, https://github.com/apache/dubbo-go/issues/2550
* Fix nacos App Metadata not compatible with that in dubbo-java, https://github.com/apache/dubbo-go/pull/2563
* Fix router warn log, https://github.com/apache/dubbo-go/pull/2559
* Change timeout of DubboInvoker from Milliseconds to Nanoseconds, https://github.com/apache/dubbo-go/issues/2546
* Set default application name to `dubbo.io` if it's empty, https://github.com/apache/dubbo-go/pull/2572
* Service discovery always try to resue protocol port to avoid listening on too many ports, https://github.com/apache/dubbo-go/pull/2548
