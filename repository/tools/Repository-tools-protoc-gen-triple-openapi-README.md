# protoc-gen-triple-openapi

> 主仓库文档快照；main 的说明不自动适用于所有已发布版本。
> 来源：[原文](https://github.com/apache/dubbo-go/blob/832124aaacf0283445d379e935ff5d73695fa84d/tools/protoc-gen-triple-openapi/README.md) · 提交 `832124aaacf0` · [返回目录](https://github.com/apache/dubbo-go/wiki/Repository-Docs)

# protoc-gen-triple-openapi

English | [中文](https://github.com/apache/dubbo-go/wiki/Repository-tools-protoc-gen-triple-openapi-README_CN)

`protoc-gen-triple-openapi` is a `protoc` plugin that generates OpenAPI v3 documents from protobuf services used with the Dubbo Triple protocol.

## Requirements

- Go 1.23 or later
- `protoc`
- protobuf files that define Triple services

## Installation

```bash
go install dubbo.apache.org/dubbo-go/v3/tools/protoc-gen-triple-openapi@latest
```

Make sure `$(go env GOPATH)/bin` is in your `PATH`.

## Usage

Generate YAML, the default format:

```bash
protoc \
  --triple-openapi_out=. \
  --triple-openapi_opt=format=yaml \
  ./api/greet.proto
```

Generate JSON:

```bash
protoc \
  --triple-openapi_out=. \
  --triple-openapi_opt=format=json \
  ./api/greet.proto
```

Generated file names use the input proto base name:

- `greet.triple.openapi.yaml`
- `greet.triple.openapi.json`

## Proto Example

```proto
syntax = "proto3";

package org.apache.dubbo.samples.greet;

option go_package = "example.com/hello/api;api";

service GreetService {
  rpc Greet(GreetRequest) returns (GreetResponse) {}
}

message GreetRequest {
  string name = 1;
}

message GreetResponse {
  string greeting = 1;
}
```

## Options

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `format` | `yaml`, `json` | `yaml` | Output document format. |

## Version

```bash
protoc-gen-triple-openapi --version
```
