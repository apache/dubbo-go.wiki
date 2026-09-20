# Deploying Istio Environment

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/tutorial/deployment/istio.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

## 1. Preparation

- Docker, Helm, and kubectl environments are installed.
- Dubbo-go CLI tools and dependencies are installed.

## 2. Deploy Istio Environment

1. Install the Istio base CRD and istiod components using Helm. You can also refer to the [Istio Documentation](https://istio.io/) for installation using istioctl.

```bash
$ helm repo add istio https://istio-release.storage.googleapis.com/charts
$ kubectl create namespace istio-system
$ helm install istio-base istio/base -n istio-system
$ helm install istiod istio/istiod --namespace istio-system
```

2. Delete the Istio horizontal pod autoscaler resources

   *Currently, Dubbo-go relies on a single istiod instance for service discovery.

```bash
$ kubectl delete hpa istiod -n istio-system
```

After installation, you can see an istiod pod running normally in the istio-system namespace.
