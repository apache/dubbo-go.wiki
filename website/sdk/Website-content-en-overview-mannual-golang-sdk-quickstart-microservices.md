# Developing Microservices

> Go SDK 手册（版本需核对）。原文按来源版本保留；使用前请读 [版本与升级](https://github.com/apache/dubbo-go/wiki/Versions-and-Migration)。
> 来源：[原文](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/microservices.md) · 提交 `84b35ebdab20` · [返回目录](https://github.com/apache/dubbo-go/wiki/Website-Index)

This example demonstrates how to develop microservice applications using dubbo-go, adding core microservice capabilities such as service discovery, load balancing, and traffic control to the application.

Sample source: <a href="https://github.com/apache/dubbo-go-samples/tree/main/registry/nacos" target="_blank">dubbo-go-samples/registry/nacos</a>.

## Prerequisites
In this example, we will continue to use Protobuf to develop the microservice application. Please refer to [Develop RPC Server and RPC Client](https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/rpc) to learn how to install necessary plugins like protoc and protoc-gen-go-triple.

## Quick Run Example
### Download Example Source Code
We maintain a series of dubbo-go usage examples in the [apache/dubbo-go-samples](https://github.com/apache/dubbo-go-samples/) repository to help users quickly learn how to use dubbo-go.

```shell
$ git clone --depth 1 https://github.com/apache/dubbo-go-samples
```

Switch to the quick start example directory:

```shell
$ cd dubbo-go-samples/registry/nacos
```

### Start Nacos

Since the example application enables service discovery and uses Nacos as the registry, you need to start the registry before running the example. Please refer to [Nacos Local Installation](https://dubbo.apache.org/en/overview/reference/integrations/nacos/) for quick installation and startup instructions for Nacos.

### Run Server
In the `go-server/cmd` example directory:

Run the following command to start the server:

```shell
$ go run server.go
```

Verify that the server has started normally using `cURL`:

```shell
$ curl \
    --header "Content-Type: application/json" \
    --data '{"name": "Dubbo"}' \
    http://localhost:50051/greet.v1.GreetService/Greet

Greeting: Hello world
```

### Run Client

Open a new terminal and run the following command to start the client:

```shell
$ go run client.go

Greeting: Hello world
```

This is a complete flow of a dubbo-go microservice application.

## Source Code Explanation
Regarding the source code of the `dubbo-go-samples/registry/nacos` example, including service definitions, code generation, and server/client startup, it is similar to the previous [rpc server & rpc client](https://github.com/apache/dubbo-go/wiki/Website-content-en-overview-mannual-golang-sdk-quickstart-rpc) discussion. Please click the link above for specific interpretations.

**The biggest difference in developing microservices is that the application includes configuration for the registry, as shown below (taking server.go as an example):**

```go
func main() {
	ins, err := dubbo.NewInstance(
		dubbo.WithName("dubbo_registry_nacos_server"),
		dubbo.WithRegistry(
			registry.WithNacos(),
			registry.WithAddress("127.0.0.1:8848"),
		),
		dubbo.WithProtocol(
			protocol.WithTriple(),
			protocol.WithPort(20000),
		),
	)

	srv, _ := ins.NewServer()

	greet.RegisterGreetServiceHandler(srv, &GreetTripleServer{})

	if err := srv.Serve(); err != nil {
		logger.Error(err)
	}
}
```

Compared to when developing RPC services where we directly declare `server.NewServer(...)`, here we use `dubbo.NewInstance(...)` to initialize several globally shared microservice components, including application name, registry, protocol, etc.:

```go
ins, err := dubbo.NewInstance(
	dubbo.WithName("dubbo_registry_nacos_server"),
	dubbo.WithRegistry(
		registry.WithNacos(),
		registry.WithAddress("127.0.0.1:8848"),
	),
	dubbo.WithProtocol(
		protocol.WithTriple(),
		protocol.WithPort(20000),
	),
)
```

Then, we create `ins.NewServer()` and register services for the server instance `greet.RegisterGreetServiceHandler(srv, &GreetTripleServer{})`, and finally start the process with `srv.Serve()`.


* When developing dubbo microservice applications, we recommend using `dubbo.Instance` to set up some global service governance capabilities, such as registry, protocol, application name, tracing, configuration center, etc.
* `ins.NewServer()` can create multiple instances, typically needed when you want to publish multiple protocols on different ports.


If you want to add more service governance capabilities to the application, please refer to the following content:

## More Content

<div class="td-content list-page">
    <div class="lead"></div><header class="article-meta">
    </header><div class="row">
    <div class="col-sm col-md-6 mb-4">
        <div class="h-100 card shadow" href="#">
            <div class="card-body">
                <h4 class="card-title">
                     <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-service-discovery-_index'>Service Discovery and Load Balancing</a>
                </h4>
                <p>More about using service discovery with Nacos, Zookeeper, etc., and configuring load balancing strategies.</p>
            </div>
        </div>
    </div>
    <div class="col-sm col-md-6 mb-4">
        <div class="h-100 card shadow" href="#">
            <div class="card-body">
                <h4 class="card-title">
                     <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-traffic-_index'>Traffic Control</a>
                </h4>
                <p>Learn how to achieve proportional traffic distribution, canary releases, adjust timeout settings, traffic grayscale, and service degradation.</p>
            </div>
        </div>
    </div>
    <div class="col-sm col-md-6 mb-4">
		<div class="h-100 card shadow" href="#">
			<div class="card-body">
				<h4 class="card-title">
					 <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-observability-_index'>Monitoring Service Status</a>
				</h4>
				<p>Enable metrics collection and visualize application, service, and example statuses via Prometheus and Grafana.</p>
			</div>
		</div>
	</div>
    <div class="col-sm col-md-6 mb-4">
		<div class="h-100 card shadow" href="#">
			<div class="card-body">
				<h4 class="card-title">
					 <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-observability-_index'>Full Link Tracing</a>
				</h4>
				<p>Enable OpenTelemetry full link tracing.</p>
			</div>
		</div>
	</div>
    <div class="col-sm col-md-6 mb-4">
		<div class="h-100 card shadow" href="#">
			<div class="card-body">
				<h4 class="card-title">
					 <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-gateway-_index'>Gateway HTTP Access</a>
				</h4>
				<p>How to use gateway products like Higress, Nginx, etc., to connect front-end HTTP traffic (northbound traffic) to the back-end dubbo-go microservices cluster.</p>
			</div>
		</div>
	</div>
    <div class="col-sm col-md-6 mb-4">
		<div class="h-100 card shadow" href="#">
			<div class="card-body">
				<h4 class="card-title">
					 <a href='https://github.com/apache/dubbo-website/blob/84b35ebdab20a54da2c740aa8428a375ff43b481/content/en/overview/mannual/golang-sdk/quickstart/Website-content-en-overview-mannual-golang-sdk-tutorial-transaction-_index'>Distributed Transactions</a>
				</h4>
				<p>Use Apache Seata as a distributed transaction solution to address distributed data consistency issues.</p>
			</div>
		</div>
	</div>
</div>
<hr>
</div>
