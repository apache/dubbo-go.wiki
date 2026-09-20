# internal

> 主仓库文档快照；main 的说明不自动适用于所有已发布版本。
> 来源：[原文](https://github.com/apache/dubbo-go/blob/832124aaacf0283445d379e935ff5d73695fa84d/protocol/grpc/internal/README.md) · 提交 `832124aaacf0` · [返回目录](https://github.com/apache/dubbo-go/wiki/Repository-Docs)

# internal

This internal package is for test. So don't use internal in production.

## require

- protoc
- protoc-gen-go: github.com/golang/protobuf/protoc-gen-go@v1.3.0

## usage

- [helloworld](https://github.com/apache/dubbo-go/blob/832124aaacf0283445d379e935ff5d73695fa84d/protocol/grpc/internal/helloworld): test unary process
- [routeguide](https://github.com/apache/dubbo-go/blob/832124aaacf0283445d379e935ff5d73695fa84d/protocol/grpc/internal/routeguide): test stream process
- [multiprotos](https://github.com/apache/dubbo-go/blob/832124aaacf0283445d379e935ff5d73695fa84d/protocol/grpc/internal/multiprotos): use multi pb to generate multi pb.go
