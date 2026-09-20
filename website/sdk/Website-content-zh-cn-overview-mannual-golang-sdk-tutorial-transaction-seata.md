# Seata分布式事务

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/tutorial/transaction/seata.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

1. 先执行以下命令，启动 seata-server。

   ```shell
   cd ../dockercompose
   docker-compose -f docker-compose.yml up -d seata-server
   ```

2. 再执行 triple/client/cmd 和 triple/server/cmd 目录下的 main()方法。


完整示例源码[地址](https://github.com/apache/dubbo-go-samples/tree/main/transcation/)
