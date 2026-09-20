# v1.5.8

[发布总目录](https://github.com/apache/dubbo-go/wiki/Releases) · [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration) · [GitHub Release](https://github.com/apache/dubbo-go/releases/tag/v1.5.8)

- 类型：框架正式版
- 发布日期：2022-06-03T16:13:26Z
- Release 标题：v1.5.8

> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。

### New Features

- [support $invokeAsync](https://github.com/apache/dubbo-go/pull/1682)
- [support multi registry address](https://github.com/apache/dubbo-go/pull/1671)
- [1.5 support nacos ContextPath](https://github.com/apache/dubbo-go/pull/1655)
- [support custom registry group name on nacos for 1.5](https://github.com/apache/dubbo-go/commit/fbe3ed4fd93f1d07d81c2f88fc1bbbd7b8f99c21)

### Enhancement

- [remove black_list module](https://github.com/apache/dubbo-go/pull/1605)

### Bugfixes

- [upgrade getty from 1.4.5 to 1.4.7](https://github.com/apache/dubbo-go/pull/1719)
- [1.5.7 MetadataReportConfig lost the error](https://github.com/apache/dubbo-go/pull/1662)
- [url too many colons in address](https://github.com/apache/dubbo-go/pull/1306)
- [1.5 fix the nacos namespace from server/client.yml does not take effect](https://github.com/apache/dubbo-go/pull/1576)
- [url too many colons in address](https://github.com/apache/dubbo-go/pull/1662)
- [decode net stream bytes as getty rule](https://github.com/apache/dubbo-go/pull/1833)
- [remove consul](https://github.com/apache/dubbo-go/pull/1898)
- [fix etcd consume event listener](https://github.com/apache/dubbo-go/pull/1898)
