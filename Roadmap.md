>- 1 compatible with [dubbo v2.5.x](https://github.com/apache/incubator-dubbo/tree/2.5.x) based on [hessian2](https://github.com/dubbogo/hessian2) and [getty](https://github.com/alexstocks/getty);
>- 2 release version 1.0 based on the design in [dubbo-go-V2.6.x design](https://github.com/dubbo/dubbo-go/wiki/dubbo-go-V1.0-%E8%AE%BE%E8%AE%A1); _**We are working on this now.**_
>- 3 compatible with [dubbo v2.7.x](https://github.com/apache/incubator-dubbo/tree/2.7.1-release)  and not finished function in dubbo v2.6.x.
  * routing rule (dubbo v2.6.x)
  * monitoring (dubbo v2.6.x)
  * metrics (dubbo v2.6.x)
  * system filters such as tpsLimiting (dubbo v2.6.x)
  * dynamic configuration (dubbo v2.7.x)

>- 4 add support in dubbo ecos system based on extention module in dubbo-go, may be we can import some third party solution.
 
  * service degraded (dubbo ecos system)
  * tracing (dubbo ecos system)

>- 5 dubbo-go mesh based on k8s and istio
>- 6 Some Java service features such as  
   
  * Delayed service exposure
  * Generalization of reference
  * connection postpone
