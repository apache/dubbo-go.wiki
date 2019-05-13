# 测试结果

## 环境

* OS: windows10子系统 Ubuntu 18.04.1 LTS
* GOLANG: 1.12.4 linux/amd64
* RAM: 16G
* CPU: Intel® Core™ i5-6500 CPU @ 3.20GHz 3.19GHz

## 版本

> commit f273fd4b9d124acbf17eb9f286d4949008ba41ac

## log level

* consumer: warm

* provider: warm

## dubbo配置

* client

```
reconnect_interval: 0
    connection_number: 2
    heartbeat_period: "5s"
    session_timeout: "20s"
    fail_fast_timeout: "5s"
    pool_size: 64
    pool_ttl: 600
    getty_session_param:
      compress_encoding: false
      tcp_no_delay: true
      tcp_keep_alive: true
      keep_alive_period: "120s"
      tcp_r_buf_size: 262144
      tcp_w_buf_size: 65536
      pkg_rq_size: 1024
      pkg_wq_size: 512
      tcp_read_timeout: "1s"
      tcp_write_timeout: "5s"
      wait_timeout: "1s"
      max_msg_len: 1024
      session_name: "client"
```

* server

```
session_number: 700
    fail_fast_timeout: "5s"
    session_timeout: "20s"
    getty_session_param:
      compress_encoding: false
      tcp_no_delay: true
      tcp_keep_alive: true
      keep_alive_period: "120s"
      tcp_r_buf_size: 262144
      tcp_w_buf_size: 65536
      pkg_rq_size: 1024
      pkg_wq_size: 512
      tcp_read_timeout: "1s"
      tcp_write_timeout: "5s"
      wait_timeout: "1s"
      max_msg_len: 1024
      session_name: "server"
```

## 参数

```
[]interface{}{"A003"}
```

## 结果

|concurrency|total  |succ  |mean/ms|median|max/ms|min/ms|p99/ms|tps |reson|
|-----------|-------|------|-------|------|------|------|------|----|-----|
|10         |100    |100   |10     |3     |66    |0     |61    |915 |——   |
|10         |1000   |1000  |6      |2     |63    |0     |56    |1459|——   |
|10         |1w     |1w    |5      |2     |62    |0     |46    |1717|——   |
|10         |10w    |10w   |6      |2     |185   |0     |69    |1537|——   |
|100        |1w     |9997  |87     |58    |1147  |0     |793   |1018|timeout|