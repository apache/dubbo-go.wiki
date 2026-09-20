# 部署 Istio 环境

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/golang-sdk/tutorial/deployment/istio.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

相关示例：<a href="https://github.com/apache/dubbo-go-samples/tree/main/mesh" target="_blank">dubbo-go-samples/mesh</a>。

## 1. 准备工作

- docker、helm、kubectl 环境已安装。
- 已安装 `dubbogo-cli` 及相关依赖工具。`dubbogo-cli` 请从 dubbo-go 主仓库
  [`tools/dubbogo-cli`](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/zh-cn/overview/mannual/tools/dubbogo-cli) 安装。

## 2. 部署 Istio 环境

1. 使用helm 安装 istio 基础 CRD 和 istiod 组件。也可以参考 [Istio 文档](https://istio.io/) 使用 istioctl 安装。

```bash
$ helm repo add istio https://istio-release.storage.googleapis.com/charts
$ kubectl create namespace istio-system
$ helm install istio-base istio/base -n istio-system
$ helm install istiod istio/istiod --namespace istio-system
```

2. 删除istio 水平扩展资源

   *目前 dubbo-go 依赖单个 istiod 实例进行服务发现。

```bash
$ kubectl delete hpa istiod -n istio-system
```

安装完成后，可以在 istio-system 命名空间下看到一个 istiod pod 在正常运行。
