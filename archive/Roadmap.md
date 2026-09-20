# 1. compatible with dubbo v2.5.x based on hessian2 and getty;

> 历史档案：截至 2021-05-20 的旧 Wiki，命令、性能数据和路线图不代表当前版本。
> 来源：[原文](https://raw.githubusercontent.com/wiki/apache/dubbo-go/sources/dubbo-go.wiki/Roadmap.md.txt) · 提交 `ba45a827cde0` · [返回目录](https://github.com/apache/dubbo-go/wiki/Archive)

#### 1. compatible with [dubbo v2.5.x](https://github.com/apache/incubator-dubbo/tree/2.5.x) based on [hessian2](https://github.com/dubbogo/hessian2) and [getty](https://github.com/alexstocks/getty);
### 2. release version v1.0.x based on the design in [dubbo-go-V1.0 design](https://github.com/apache/dubbo-go/wiki/dubbo-go-V1.0-design), compatible with dubbo v2.6.x.  

_**We are working on this now.**_

> Task list:

task|owner|status
-------------|-------------|-------------
v1.0.0 release main mission|hxm&fyc|done
k8s registry|zhb|doing
log4go improvement, hessian2 method/struct tag|zzq|done
getty:refactor designing to support epoll machanisim|wg|doing
hessian2 improvement|cch|done
cluster strategy: Failfast/Failsafe/Failback|匠尘|doing
loadbalance: RoundRobin/LeastActive/ConsistentHash|诣极|doing
filter : TokenFilter/AccessLogFilter/GenericFilter|舒铭|
p2p without registry|hxm|done
getty network i/o performance optimization & dubbogo business gr pool|fyc|doing
tps limit|zzq|
routing rule||
monitor metrics(prometheus)|gxg|

#### 3. release version v1.1.x compatible with [dubbo v2.7.x](https://github.com/apache/incubator-dubbo/tree/2.7.1-release) 

_**Waiting for start.**_

  * dynamic configuration (dubbo v2.7.x)

task|owner|status
-------------|-------------|-------------
metrics||
dynamic configuration||

#### 4. add support in dubbo ecos system based on extention module in dubbo-go, may be we can import some third party solution.
 
  * service degraded (dubbo ecos system)
  * tracing (dubbo ecos system)

task|owner|status
-------------|-------------|-------------
service degraded||
trace(jeager impl)||


#### 5. dubbo-go mesh based on k8s and istio
#### 6. Some Java service features such as  
   
  * Delayed service exposure
  * connection postpone
