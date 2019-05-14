# 测试结果

## 环境

* OS: CentOS Linux release 7.4.1708 (Core)
* GOLANG: 1.12.5 linux/amd64
* RAM: 24G
* CPU: Intel(R) Xeon(R) CPU E5-2609 0 @ 2.40GHz
* cpu cores: 4 * 8
* zk、server、client在同个机器上

## 版本

> commit 73becbbabc2a513cea44555171aaf404550de16e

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
      max_msg_len: 10240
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
      max_msg_len: 10240
      session_name: "server"
```

## 结果

|pkg size|concurrency|total  |succ  |mean/ms|median|max/ms|min/ms|p99/ms|tps |
|--------|-----------|-------|------|-------|------|------|------|------|----|
|4096    |10         |100    |100   |1      |1     |6     |0     |6     |4910|
|4096    |10         |1000   |1000  |1      |1     |31    |0     |31    |5262|
|4096    |10         |1w     |1w    |1      |1     |33    |0     |15    |6454|
|4096    |10         |10w    |10w   |1      |1     |46    |0     |21    |6508|
|4096    |10         |100w   |100w  |1      |1     |260   |0     |21    |6554|
|4096    |100        |1w     |1w    |16     |14    |143   |0     |107   |5748|
|4096    |100        |10w    |10w   |15     |13    |131   |0     |98    |6514|
|4096    |100        |100w   |100w  |14     |13    |240   |0     |105   |6679|