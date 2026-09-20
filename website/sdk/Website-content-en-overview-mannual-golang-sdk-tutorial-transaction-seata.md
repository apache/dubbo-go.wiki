# Seata Distributed Transactions

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/transaction/seata.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

1. First, execute the following command to start the seata-server.

   ```shell
   cd ../dockercompose
   docker-compose -f docker-compose.yml up -d seata-server
   ```

2. Then, execute the main() method in the triple/client/cmd and triple/server/cmd directories.


Complete example source code [address](https://github.com/apache/dubbo-go-samples/tree/main/transcation/)
