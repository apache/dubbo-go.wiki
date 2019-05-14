# 测试结果

## 环境

* OS: CentOS Linux release 7.4.1708 (Core)
* GOLANG: 1.12.5 linux/amd64
* RAM: 24G
* CPU: Intel(R) Xeon(R) CPU E5-2609 0 @ 2.40GHz
* cpu cores: 4 * 8
* zk、server、client在同个机器上

## log level

* consumer: warm

* provider: warm

## 版本

> commit 73becbbabc2a513cea44555171aaf404550de16e

## 网络配置

* client

```
# client
request_timeout : "3s"
# connect timeout
connect_timeout : "3s"
```

## 结果

|pkg size|concurrency|total  |succ  |mean/ms|median|max/ms|min/ms|p99/ms|tps |
|--------|-----------|-------|------|-------|------|------|------|------|----|
|4096    |10         |100    |100   |1      |1     |4     |0     |4     |4809|
|4096    |10         |1000   |1000  |1      |1     |5     |0     |5     |5737|
|4096    |10         |1w     |1w    |1      |1     |11    |0     |9     |5903|
|4096    |100        |1w     |1w    |14     |7     |149   |0     |120   |6394|