#### 1. compatible with [dubbo v2.5.x](https://github.com/apache/incubator-dubbo/tree/2.5.x) based on [hessian2](https://github.com/dubbogo/hessian2) and [getty](https://github.com/alexstocks/getty);
### 2. release version v2.6.0 based on the design in [dubbo-go-V2.6.x design](https://github.com/dubbo/go-for-apache-dubbo/wiki/dubbo-go-V2.6-design); _**We are working on this now.**_
> Task list:

task|owner|status
-------------|-------------|-------------
v2.6.5.0 release task|hxm&fyc|down
k8s registry|zhb|doing
log4go improvement, hessian2 method/struct tag|zzq|down
getty:refactor designing to support epoll machanisim|wg|doing
hessian2 improvement|cch|down
cluster strategy: Failfast/Failsafe/Failback|匠尘|doing
loadbalance: RoundRobin/LeastActive/ConsistentHash|诣极|doing
filter : TokenFilter/AccessLogFilter/GenericFilter|舒铭|
p2p without registry|hxm|doing
getty network i/o performance optimization & dubbogo business gr pool|fyc|doing

#### 3. compatible with [dubbo v2.7.x](https://github.com/apache/incubator-dubbo/tree/2.7.1-release)  and not finished function in dubbo v2.6.x.

_**Waiting for start.**_

  * routing rule (dubbo v2.6.x)
  * monitoring (dubbo v2.6.x)
  * metrics (dubbo v2.6.x)
  * dynamic configuration (dubbo v2.7.x)

task|owner|status
-------------|-------------|-------------
routing rule||
default monitor||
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
  * Generalization of reference
  * connection postpone
