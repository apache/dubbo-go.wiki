# 测试结果

## 环境

* OS: windows10子系统 Ubuntu 18.04.1 LTS
* GOLANG: 1.12.4 linux/amd64
* RAM: 16G
* CPU: Intel® Core™ i5-6500 CPU @ 3.20GHz 3.19GHz

## log level

* consumer: warm

* provider: warm

## 版本

> commit f273fd4b9d124acbf17eb9f286d4949008ba41ac

## 网络配置

* client

```
# client
request_timeout : "3s"
# connect timeout
connect_timeout : "3s"
```

## 参数

```
[]interface{}{"A003"}
```

## 结果

|concurrency|total  |succ  |mean/ms|median|max/ms|min/ms|p99/ms|tps |reson|
|-----------|-------|------|-------|------|------|------|------|----|-----|
|10         |100    |100   |10     |7     |44    |1     |44    |852 |——   |
|10         |1000   |1000  |7      |5     |38    |1     |38    |1197|——   |
|10         |1w     |1w    |8      |5     |85    |1     |51    |1228|——   |
|100        |1w     |1w    |85     |56    |781   |1     |527   |1107|——   |