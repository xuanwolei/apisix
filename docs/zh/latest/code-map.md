# 代码结构地图

本文档由 utils/generate_code_docs.py 脚本自动生成。
用于概览模块及其导出字段/函数。

## 插件

### 模块 apisix.plugins.api-breaker

- Path: `apisix/plugins/api-breaker.lua`
- 类型: 插件
- 元信息:
  - name: api-breaker
  - priority: 1005
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.authz-keycloak

- Path: `apisix/plugins/authz-keycloak.lua`
- 类型: 插件
- 元信息:
  - name: authz-keycloak
  - priority: 2000
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.basic-auth

- Path: `apisix/plugins/basic-auth.lua`
- 类型: 插件
- 元信息:
  - name: basic-auth
  - priority: 2520
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `type`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.batch-requests

- Path: `apisix/plugins/batch-requests.lua`
- 类型: 插件
- 元信息:
  - name: batch-requests
  - priority: 4010
  - version: 0.1
- 导出字段（直接返回的表）:
  - `handler`
  - `metadata_schema`
  - `methods`
  - `name`
  - `priority`
  - `schema`
  - `uri`
  - `version`
- 函数:
  - `api()`
  - `check_schema()`

### 模块 apisix.plugins.consumer-restriction

- Path: `apisix/plugins/consumer-restriction.lua`
- 类型: 插件
- 元信息:
  - name: consumer-restriction
  - priority: 2400
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.cors

- Path: `apisix/plugins/cors.lua`
- 类型: 插件
- 元信息:
  - name: cors
  - priority: 4000
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `header_filter()`
  - `rewrite()`

### 模块 apisix.plugins.dubbo-proxy

- Path: `apisix/plugins/dubbo-proxy.lua`
- 类型: 插件
- 元信息:
  - name: dubbo-proxy
  - priority: 507
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.echo

- Path: `apisix/plugins/echo.lua`
- 类型: 插件
- 元信息:
  - name: echo
  - priority: 412
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `body_filter()`
  - `check_schema()`
  - `header_filter()`

### 模块 apisix.plugins.error-log-logger

- Path: `apisix/plugins/error-log-logger.lua`
- 类型: 插件
- 元信息:
  - name: error-log-logger
  - priority: 1091
  - version: 0.1
- 导出字段（直接返回的表）:
  - `metadata_schema`
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `destroy()`
  - `init()`

### 模块 apisix.plugins.example-plugin

- Path: `apisix/plugins/example-plugin.lua`
- 类型: 插件
- 元信息:
  - name: example-plugin
  - version: 0.1
- 导出字段（直接返回的表）:
  - `handler`
  - `metadata_schema`
  - `methods`
  - `name`
  - `schema`
  - `uris`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`
  - `control_api()`
  - `destroy()`
  - `init()`
  - `rewrite()`

### 模块 apisix.plugins.fault-injection

- Path: `apisix/plugins/fault-injection.lua`
- 类型: 插件
- 元信息:
  - name: fault-injection
  - priority: 11000
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.grpc-transcode

- Path: `apisix/plugins/grpc-transcode.lua`
- 类型: 插件
- 元信息:
  - name: grpc-transcode
  - priority: 506
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `body_filter()`
  - `check_schema()`
  - `header_filter()`
  - `init()`

### 模块 apisix.plugins.hmac-auth

- Path: `apisix/plugins/hmac-auth.lua`
- 类型: 插件
- 元信息:
  - name: hmac-auth
  - priority: 2530
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `type`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.http-logger

- Path: `apisix/plugins/http-logger.lua`
- 类型: 插件
- 元信息:
  - name: http-logger
  - priority: 410
  - version: 0.1
- 导出字段（直接返回的表）:
  - `metadata_schema`
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.ip-restriction

- Path: `apisix/plugins/ip-restriction.lua`
- 类型: 插件
- 元信息:
  - name: ip-restriction
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.jwt-auth

- Path: `apisix/plugins/jwt-auth.lua`
- 类型: 插件
- 元信息:
  - name: jwt-auth
  - priority: 2510
  - version: 0.1
- 导出字段（直接返回的表）:
  - `handler`
  - `methods`
  - `name`
  - `priority`
  - `schema`
  - `type`
  - `uri`
  - `version`
- 函数:
  - `api()`
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.kafka-logger

- Path: `apisix/plugins/kafka-logger.lua`
- 类型: 插件
- 元信息:
  - name: kafka-logger
  - priority: 403
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.key-auth

- Path: `apisix/plugins/key-auth.lua`
- 类型: 插件
- 元信息:
  - name: key-auth
  - priority: 2500
  - version: 0.1
- 导出字段（直接返回的表）:
  - `consumer_schema`
  - `name`
  - `priority`
  - `schema`
  - `type`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.limit-conn

- Path: `apisix/plugins/limit-conn.lua`
- 类型: 插件
- 元信息:
  - name: limit-conn
  - priority: 1003
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.limit-count

- Path: `apisix/plugins/limit-count.lua`
- 类型: 插件
- 元信息:
  - name: limit-count
  - priority: 1002
  - version: 0.4
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.limit-req

- Path: `apisix/plugins/limit-req.lua`
- 类型: 插件
- 元信息:
  - name: limit-req
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.log-rotate

- Path: `apisix/plugins/log-rotate.lua`
- 类型: 插件
- 元信息:
  - name: log-rotate
  - priority: 100
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `destroy()`
  - `init()`

### 模块 apisix.plugins.node-status

- Path: `apisix/plugins/node-status.lua`
- 类型: 插件
- 元信息:
  - name: node-status
  - priority: 1000
  - version: 0.1
- 导出字段（直接返回的表）:
  - `handler`
  - `methods`
  - `name`
  - `priority`
  - `schema`
  - `uri`
  - `version`
- 函数:
  - `api()`
  - `check_schema()`

### 模块 apisix.plugins.openid-connect

- Path: `apisix/plugins/openid-connect.lua`
- 类型: 插件
- 元信息:
  - name: openid-connect
  - priority: 2599
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.prometheus

- Path: `apisix/plugins/prometheus.lua`
- 类型: 插件
- 元信息:
  - name: prometheus
  - priority: 500
  - version: 0.2
- 导出字段（直接返回的表）:
  - `log`
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `api()`
  - `check_schema()`
  - `export_metrics()`

### 模块 apisix.plugins.proxy-cache

- Path: `apisix/plugins/proxy-cache.lua`
- 类型: 插件
- 元信息:
  - name: proxy-cache
  - priority: 1009
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `header_filter()`
  - `rewrite()`

### 模块 apisix.plugins.proxy-mirror

- Path: `apisix/plugins/proxy-mirror.lua`
- 类型: 插件
- 元信息:
  - name: proxy-mirror
  - priority: 1010
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.proxy-rewrite

- Path: `apisix/plugins/proxy-rewrite.lua`
- 类型: 插件
- 元信息:
  - name: proxy-rewrite
  - priority: 1008
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.redirect

- Path: `apisix/plugins/redirect.lua`
- 类型: 插件
- 元信息:
  - name: redirect
  - priority: 900
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.referer-restriction

- Path: `apisix/plugins/referer-restriction.lua`
- 类型: 插件
- 元信息:
  - name: referer-restriction
  - priority: 2990
  - version: 0.1
- 导出字段（直接返回的表）:
  - `map`
  - `name`
  - `priority`
  - `schema`
  - `suffixes`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.request-id

- Path: `apisix/plugins/request-id.lua`
- 类型: 插件
- 元信息:
  - name: request-id
  - priority: 11010
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `header_filter()`
  - `rewrite()`

### 模块 apisix.plugins.request-validation

- Path: `apisix/plugins/request-validation.lua`
- 类型: 插件
- 元信息:
  - name: request-validation
  - priority: 2800
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `type`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.response-rewrite

- Path: `apisix/plugins/response-rewrite.lua`
- 类型: 插件
- 元信息:
  - name: response-rewrite
  - priority: 899
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `body_filter()`
  - `check_schema()`
  - `header_filter()`

### 模块 apisix.plugins.server-info

- Path: `apisix/plugins/server-info.lua`
- 类型: 插件
- 元信息:
  - name: server-info
  - priority: 990
  - version: 0.1
- 导出字段（直接返回的表）:
  - `boot_time`
  - `etcd_version`
  - `handler`
  - `hostname`
  - `id`
  - `last_report_time`
  - `methods`
  - `name`
  - `priority`
  - `schema`
  - `up_time`
  - `uris`
  - `version`
- 函数:
  - `check_schema()`
  - `control_api()`
  - `destroy()`
  - `init()`

### 模块 apisix.plugins.serverless-post-function

- Path: `apisix/plugins/serverless-post-function.lua`
- 类型: 插件

### 模块 apisix.plugins.serverless-pre-function

- Path: `apisix/plugins/serverless-pre-function.lua`
- 类型: 插件

### 模块 apisix.plugins.skywalking

- Path: `apisix/plugins/skywalking.lua`
- 类型: 插件
- 元信息:
  - name: skywalking
  - version: 0.1
- 导出字段（直接返回的表）:
  - `metadata_schema`
  - `name`
  - `schema`
  - `version`
- 函数:
  - `body_filter()`
  - `check_schema()`
  - `destroy()`
  - `init()`
  - `log()`
  - `rewrite()`

### 模块 apisix.plugins.sls-logger

- Path: `apisix/plugins/sls-logger.lua`
- 类型: 插件
- 元信息:
  - name: sls-logger
  - priority: 406
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.syslog

- Path: `apisix/plugins/syslog.lua`
- 类型: 插件
- 元信息:
  - name: syslog
  - priority: 401
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `flush_syslog()`
  - `log()`

### 模块 apisix.plugins.tcp-logger

- Path: `apisix/plugins/tcp-logger.lua`
- 类型: 插件
- 元信息:
  - name: tcp-logger
  - priority: 405
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.traffic-split

- Path: `apisix/plugins/traffic-split.lua`
- 类型: 插件
- 元信息:
  - name: traffic-split
  - priority: 966
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`

### 模块 apisix.plugins.udp-logger

- Path: `apisix/plugins/udp-logger.lua`
- 类型: 插件
- 元信息:
  - name: udp-logger
  - priority: 400
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`

### 模块 apisix.plugins.uri-blocker

- Path: `apisix/plugins/uri-blocker.lua`
- 类型: 插件
- 元信息:
  - name: uri-blocker
  - priority: 2900
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.wolf-rbac

- Path: `apisix/plugins/wolf-rbac.lua`
- 类型: 插件
- 元信息:
  - name: wolf-rbac
  - priority: 2555
  - version: 0.1
- 导出字段（直接返回的表）:
  - `handler`
  - `methods`
  - `name`
  - `priority`
  - `schema`
  - `status`
  - `type`
  - `uri`
  - `version`
- 函数:
  - `api()`
  - `check_schema()`
  - `rewrite()`

### 模块 apisix.plugins.zipkin

- Path: `apisix/plugins/zipkin.lua`
- 类型: 插件
- 元信息:
  - name: zipkin
  - priority: 11011
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `check_schema()`
  - `header_filter()`
  - `log()`
  - `rewrite()`

### 模块 apisix.stream.plugins.mqtt-proxy

- Path: `apisix/stream/plugins/mqtt-proxy.lua`
- 类型: 插件
- 元信息:
  - name: mqtt-proxy
  - priority: 1000
  - version: 0.1
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `check_schema()`
  - `log()`
  - `preread()`

## 核心模块

### 模块 apisix.admin.consumers

- Path: `apisix/admin/consumers.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `post()`
  - `put()`

### 模块 apisix.admin.global_rules

- Path: `apisix/admin/global_rules.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `put()`

### 模块 apisix.admin.init

- Path: `apisix/admin/init.lua`
- 函数:
  - `get()`
  - `init_worker()`

### 模块 apisix.admin.plugin_config

- Path: `apisix/admin/plugin_config.lua`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `put()`

### 模块 apisix.admin.plugin_metadata

- Path: `apisix/admin/plugin_metadata.lua`
- 函数:
  - `delete()`
  - `get()`
  - `post()`
  - `put()`

### 模块 apisix.admin.plugins

- Path: `apisix/admin/plugins.lua`
- 函数:
  - `check_schema()`
  - `get()`
  - `get_plugins_list()`
  - `stream_check_schema()`

### 模块 apisix.admin.proto

- Path: `apisix/admin/proto.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `check_proto_used()`
  - `delete()`
  - `get()`
  - `post()`
  - `put()`

### 模块 apisix.admin.routes

- Path: `apisix/admin/routes.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `post()`
  - `put()`

### 模块 apisix.admin.schema

- Path: `apisix/admin/schema.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `get()`

### 模块 apisix.admin.services

- Path: `apisix/admin/services.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `post()`
  - `put()`

### 模块 apisix.admin.ssl

- Path: `apisix/admin/ssl.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `post()`
  - `put()`

### 模块 apisix.admin.stream_routes

- Path: `apisix/admin/stream_routes.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `post()`
  - `put()`

### 模块 apisix.admin.upstreams

- Path: `apisix/admin/upstreams.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `delete()`
  - `get()`
  - `patch()`
  - `post()`
  - `put()`

### 模块 apisix.admin.utils

- Path: `apisix/admin/utils.lua`
- 函数:
  - `inject_conf_with_prev_conf()`

### 模块 apisix.api_router

- Path: `apisix/api_router.lua`
- 函数:
  - `has_route_not_under_apisix()`
  - `match()`

### 模块 apisix.balancer

- Path: `apisix/balancer.lua`
- 导出字段（直接返回的表）:
  - `name`
  - `version`
- 函数:
  - `init_worker()`
  - `run()`

### 模块 apisix.balancer.chash

- Path: `apisix/balancer/chash.lua`
- 导出字段（直接返回的表）:
  - `upstream`
- 函数:
  - `new()`

### 模块 apisix.balancer.ewma

- Path: `apisix/balancer/ewma.lua`
- 导出字段（直接返回的表）:
  - `after_balance`
  - `upstream`
- 函数:
  - `new()`

### 模块 apisix.balancer.least_conn

- Path: `apisix/balancer/least_conn.lua`
- 导出字段（直接返回的表）:
  - `upstream`
- 函数:
  - `new()`

### 模块 apisix.balancer.priority

- Path: `apisix/balancer/priority.lua`
- 导出字段（直接返回的表）:
  - `upstream`
- 函数:
  - `new()`

### 模块 apisix.balancer.roundrobin

- Path: `apisix/balancer/roundrobin.lua`
- 导出字段（直接返回的表）:
  - `upstream`
- 函数:
  - `new()`

### 模块 apisix.cli.apisix

- Path: `apisix/cli/apisix.lua`

### 模块 apisix.cli.env

- Path: `apisix/cli/env.lua`
- 导出字段（直接返回的表）:
  - `apisix_home`
  - `is_root_path`
  - `min_etcd_version`
  - `openresty_args`
  - `pkg_cpath_org`
  - `pkg_path_org`

### 模块 apisix.cli.etcd

- Path: `apisix/cli/etcd.lua`
- 导出字段（直接返回的表）:
  - `major`
  - `minor`
  - `patch`
- 函数:
  - `init()`

### 模块 apisix.cli.file

- Path: `apisix/cli/file.lua`
- 函数:
  - `get_exported_vars()`
  - `read_yaml_conf()`

### 模块 apisix.cli.ngx_tpl

- Path: `apisix/cli/ngx_tpl.lua`

### 模块 apisix.cli.ops

- Path: `apisix/cli/ops.lua`
- 函数:
  - `execute()`

### 模块 apisix.cli.util

- Path: `apisix/cli/util.lua`
- 函数:
  - `die()`
  - `execute_cmd()`
  - `is_32bit_arch()`
  - `is_file_exist()`
  - `read_file()`
  - `split()`
  - `trim()`
  - `write_file()`

### 模块 apisix.constants

- Path: `apisix/constants.lua`

### 模块 apisix.consumer

- Path: `apisix/consumer.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `attach_consumer()`
  - `consumers()`
  - `init_worker()`
  - `plugin()`

### 模块 apisix.control.router

- Path: `apisix/control/router.lua`
- 函数:
  - `match()`

### 模块 apisix.control.v1

- Path: `apisix/control/v1.lua`
- 导出字段（直接返回的表）:
  - `handler`
  - `healthy_nodes`
  - `methods`
  - `name`
  - `nodes`
  - `src_id`
  - `src_type`
  - `uris`
- 函数:
  - `get_health_checker()`
  - `get_health_checkers()`
  - `schema()`

### 模块 apisix.core

- Path: `apisix/core.lua`
- 导出字段（直接返回的表）:
  - `config`
  - `config_util`
  - `ctx`
  - `dns_client`
  - `empty_tab`
  - `etcd`
  - `id`
  - `json`
  - `log`
  - `lrucache`
  - `request`
  - `response`
  - `schema`
  - `sleep`
  - `string`
  - `table`
  - `tablepool`
  - `timer`
  - `utils`
  - `version`

### 模块 apisix.core.config_etcd

- Path: `apisix/core/config_etcd.lua`
- 导出字段（直接返回的表）:
  - `clear_local_cache`
  - `local_conf`
  - `version`
- 函数:
  - `close()`
  - `fetch_created_obj()`
  - `get()`
  - `getkey()`
  - `init()`
  - `new()`
  - `server_version()`
  - `upgrade_version()`

### 模块 apisix.core.config_local

- Path: `apisix/core/config_local.lua`
- 函数:
  - `clear_cache()`
  - `local_conf()`

### 模块 apisix.core.config_util

- Path: `apisix/core/config_util.lua`
- 函数:
  - `add_clean_handler()`
  - `cancel_clean_handler()`
  - `iterate_values()`

### 模块 apisix.core.config_yaml

- Path: `apisix/core/config_yaml.lua`
- 导出字段（直接返回的表）:
  - `clear_local_cache`
  - `local_conf`
  - `version`
- 函数:
  - `close()`
  - `fetch_created_obj()`
  - `get()`
  - `init()`
  - `init_worker()`
  - `new()`
  - `server_version()`

### 模块 apisix.core.ctx

- Path: `apisix/core/ctx.lua`
- 函数:
  - `release_vars()`
  - `set_vars_meta()`

### 模块 apisix.core.dns.client

- Path: `apisix/core/dns/client.lua`
- 导出字段（直接返回的表）:
  - `RETURN_ALL`
  - `RETURN_RANDOM`
- 函数:
  - `new()`
  - `resolve()`

### 模块 apisix.core.etcd

- Path: `apisix/core/etcd.lua`
- 函数:
  - `atomic_set()`
  - `delete()`
  - `get()`
  - `get_format()`
  - `push()`
  - `server_version()`
  - `watch_format()`

### 模块 apisix.core.id

- Path: `apisix/core/id.lua`
- 函数:
  - `get()`
  - `init()`

### 模块 apisix.core.json

- Path: `apisix/core/json.lua`
- 导出字段（直接返回的表）:
  - `decode`
  - `version`
- 函数:
  - `delay_encode()`

### 模块 apisix.core.log

- Path: `apisix/core/log.lua`
- 函数:
  - `delay_exec()`
  - `new()`

### 模块 apisix.core.lrucache

- Path: `apisix/core/lrucache.lua`
- 导出字段（直接返回的表）:
  - `global`
  - `new`
  - `plugin_ctx`
  - `version`

### 模块 apisix.core.profile

- Path: `apisix/core/profile.lua`
- 导出字段（直接返回的表）:
  - `profile`
  - `version`
- 函数:
  - `yaml_path()`

### 模块 apisix.core.request

- Path: `apisix/core/request.lua`
- 函数:
  - `get_body()`
  - `get_host()`
  - `get_http_version()`
  - `get_ip()`
  - `get_port()`
  - `get_remote_client_ip()`
  - `get_remote_client_port()`
  - `get_scheme()`
  - `header()`
  - `set_header()`

### 模块 apisix.core.response

- Path: `apisix/core/response.lua`
- 函数:
  - `add_header()`
  - `clear_header_as_body_modified()`
  - `get_upstream_status()`
  - `say()`
  - `set_header()`

### 模块 apisix.core.schema

- Path: `apisix/core/schema.lua`
- 导出字段（直接返回的表）:
  - `TYPE_CONSUMER`
  - `version`
- 函数:
  - `check()`

### 模块 apisix.core.string

- Path: `apisix/core/string.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `find()`
  - `has_prefix()`
  - `has_suffix()`

### 模块 apisix.core.table

- Path: `apisix/core/table.lua`
- 导出字段（直接返回的表）:
  - `clear`
  - `clone`
  - `concat`
  - `insert`
  - `isarray`
  - `new`
  - `nkeys`
  - `sort`
  - `version`
- 函数:
  - `array_find()`
  - `insert_tail()`
  - `pick()`
  - `set()`
  - `set_eq()`
  - `setmt__gc()`
  - `try_read_attr()`

### 模块 apisix.core.timer

- Path: `apisix/core/timer.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `new()`

### 模块 apisix.core.utils

- Path: `apisix/core/utils.lua`
- 导出字段（直接返回的表）:
  - `parse_ipv4`
  - `parse_ipv6`
  - `version`
- 函数:
  - `get_resolver()`
  - `get_seed_from_urandom()`
  - `gethostname()`
  - `parse_addr()`
  - `set_resolver()`
  - `split_uri()`
  - `uri_safe_encode()`
  - `validate_header_field()`
  - `validate_header_value()`

### 模块 apisix.core.version

- Path: `apisix/core/version.lua`

### 模块 apisix.debug

- Path: `apisix/debug.lua`
- 函数:
  - `init_worker()`

### 模块 apisix.discovery.consul_kv

- Path: `apisix/discovery/consul_kv.lua`
- 导出字段（直接返回的表）:
  - `handler`
  - `methods`
  - `uris`
  - `version`
- 函数:
  - `all_nodes()`
  - `connect()`
  - `control_api()`
  - `dump_data()`
  - `init_worker()`
  - `nodes()`

### 模块 apisix.discovery.dns

- Path: `apisix/discovery/dns.lua`
- 函数:
  - `init_worker()`
  - `nodes()`

### 模块 apisix.discovery.eureka

- Path: `apisix/discovery/eureka.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `dump_data()`
  - `init_worker()`
  - `nodes()`

### 模块 apisix.discovery.init

- Path: `apisix/discovery/init.lua`
- 导出字段（直接返回的表）:
  - `version`

### 模块 apisix.discovery.nacos

- Path: `apisix/discovery/nacos.lua`
- 函数:
  - `dump_data()`
  - `init_worker()`
  - `nodes()`

### 模块 apisix.http.route

- Path: `apisix/http/route.lua`
- 函数:
  - `create_radixtree_uri_router()`
  - `init_worker()`
  - `match_uri()`

### 模块 apisix.http.router.radixtree_host_uri

- Path: `apisix/http/router/radixtree_host_uri.lua`
- 函数:
  - `match()`

### 模块 apisix.http.router.radixtree_uri

- Path: `apisix/http/router/radixtree_uri.lua`
- 函数:
  - `match()`

### 模块 apisix.http.router.radixtree_uri_with_parameter

- Path: `apisix/http/router/radixtree_uri_with_parameter.lua`
- 函数:
  - `match()`

### 模块 apisix.http.service

- Path: `apisix/http/service.lua`
- 导出字段（直接返回的表）:
  - `version`
- 函数:
  - `get()`
  - `init_worker()`
  - `services()`

### 模块 apisix.init

- Path: `apisix/init.lua`
- 函数:
  - `dubbo_access_phase()`
  - `grpc_access_phase()`
  - `http_access_phase()`
  - `http_admin()`
  - `http_balancer_phase()`
  - `http_body_filter_phase()`
  - `http_control()`
  - `http_header_filter_phase()`
  - `http_init()`
  - `http_init_worker()`
  - `http_log_phase()`
  - `http_ssl_phase()`
  - `stream_balancer_phase()`
  - `stream_init()`
  - `stream_init_worker()`
  - `stream_log_phase()`
  - `stream_preread_phase()`

### 模块 apisix.patch

- Path: `apisix/patch.lua`
- 函数:
  - `patch()`

### 模块 apisix.plugin

- Path: `apisix/plugin.lua`
- 导出字段（直接返回的表）:
  - `load_times`
  - `plugins`
  - `plugins_hash`
  - `stream_load_times`
  - `stream_plugins`
  - `stream_plugins_hash`
  - `version`
- 函数:
  - `filter()`
  - `get()`
  - `get_all()`
  - `init_worker()`
  - `load()`
  - `merge_consumer_route()`
  - `merge_service_route()`
  - `plugin_checker()`
  - `plugin_metadata()`
  - `run_global_rules()`
  - `run_plugin()`
  - `stream_filter()`
  - `stream_plugin_checker()`

### 模块 apisix.plugin_config

- Path: `apisix/plugin_config.lua`
- 函数:
  - `get()`
  - `init_worker()`
  - `merge()`

### 模块 apisix.plugins.ext-plugin.A6.DataEntry

- Path: `apisix/plugins/ext-plugin/A6/DataEntry.lua`

### 模块 apisix.plugins.ext-plugin.A6.Err.Code

- Path: `apisix/plugins/ext-plugin/A6/Err/Code.lua`

### 模块 apisix.plugins.ext-plugin.A6.Err.Resp

- Path: `apisix/plugins/ext-plugin/A6/Err/Resp.lua`

### 模块 apisix.plugins.ext-plugin.A6.HTTPReqCall.Action

- Path: `apisix/plugins/ext-plugin/A6/HTTPReqCall/Action.lua`

### 模块 apisix.plugins.ext-plugin.A6.HTTPReqCall.Req

- Path: `apisix/plugins/ext-plugin/A6/HTTPReqCall/Req.lua`

### 模块 apisix.plugins.ext-plugin.A6.HTTPReqCall.Resp

- Path: `apisix/plugins/ext-plugin/A6/HTTPReqCall/Resp.lua`

### 模块 apisix.plugins.ext-plugin.A6.HTTPReqCall.Rewrite

- Path: `apisix/plugins/ext-plugin/A6/HTTPReqCall/Rewrite.lua`

### 模块 apisix.plugins.ext-plugin.A6.HTTPReqCall.Stop

- Path: `apisix/plugins/ext-plugin/A6/HTTPReqCall/Stop.lua`

### 模块 apisix.plugins.ext-plugin.A6.Method

- Path: `apisix/plugins/ext-plugin/A6/Method.lua`

### 模块 apisix.plugins.ext-plugin.A6.PrepareConf.Req

- Path: `apisix/plugins/ext-plugin/A6/PrepareConf/Req.lua`

### 模块 apisix.plugins.ext-plugin.A6.PrepareConf.Resp

- Path: `apisix/plugins/ext-plugin/A6/PrepareConf/Resp.lua`

### 模块 apisix.plugins.ext-plugin.A6.TextEntry

- Path: `apisix/plugins/ext-plugin/A6/TextEntry.lua`

### 模块 apisix.plugins.grpc-transcode.proto

- Path: `apisix/plugins/grpc-transcode/proto.lua`
- 函数:
  - `fetch()`
  - `init()`
  - `protos()`

### 模块 apisix.plugins.grpc-transcode.request

- Path: `apisix/plugins/grpc-transcode/request.lua`

### 模块 apisix.plugins.grpc-transcode.response

- Path: `apisix/plugins/grpc-transcode/response.lua`

### 模块 apisix.plugins.grpc-transcode.util

- Path: `apisix/plugins/grpc-transcode/util.lua`
- 函数:
  - `find_method()`
  - `map_message()`

### 模块 apisix.plugins.limit-count.limit-count-redis

- Path: `apisix/plugins/limit-count/limit-count-redis.lua`
- 函数:
  - `incoming()`
  - `new()`

### 模块 apisix.plugins.limit-count.limit-count-redis-cluster

- Path: `apisix/plugins/limit-count/limit-count-redis-cluster.lua`
- 函数:
  - `incoming()`
  - `new()`

### 模块 apisix.plugins.prometheus.exporter

- Path: `apisix/plugins/prometheus/exporter.lua`
- 函数:
  - `collect()`
  - `get_prometheus()`
  - `init()`
  - `log()`
  - `metric_data()`

### 模块 apisix.plugins.serverless.init

- Path: `apisix/plugins/serverless/init.lua`
- 导出字段（直接返回的表）:
  - `name`
  - `priority`
  - `schema`
  - `version`
- 函数:
  - `access()`
  - `balancer()`
  - `body_filter()`
  - `check_schema()`
  - `header_filter()`
  - `log()`
  - `rewrite()`

### 模块 apisix.plugins.slslog.rfc5424

- Path: `apisix/plugins/slslog/rfc5424.lua`
- 函数:
  - `encode()`

### 模块 apisix.plugins.zipkin.codec

- Path: `apisix/plugins/zipkin/codec.lua`
- 导出字段（直接返回的表）:
  - `new_extractor`
  - `new_injector`

### 模块 apisix.plugins.zipkin.random_sampler

- Path: `apisix/plugins/zipkin/random_sampler.lua`
- 函数:
  - `new()`
  - `sample()`

### 模块 apisix.plugins.zipkin.reporter

- Path: `apisix/plugins/zipkin/reporter.lua`
- 函数:
  - `init_processor()`
  - `new()`
  - `report()`

### 模块 apisix.router

- Path: `apisix/router.lua`
- 函数:
  - `http_init_worker()`
  - `http_routes()`
  - `ssls()`
  - `stream_init_worker()`
  - `stream_routes()`

### 模块 apisix.schema_def

- Path: `apisix/schema_def.lua`

### 模块 apisix.script

- Path: `apisix/script.lua`
- 函数:
  - `load()`
  - `run()`

### 模块 apisix.ssl

- Path: `apisix/ssl.lua`
- 函数:
  - `aes_encrypt_pkey()`
  - `fetch_cert()`
  - `fetch_pkey()`
  - `support_client_verification()`
  - `validate()`

### 模块 apisix.ssl.router.radixtree_sni

- Path: `apisix/ssl/router/radixtree_sni.lua`
- 导出字段（直接返回的表）:
  - `server_name`
  - `version`
- 函数:
  - `init_worker()`
  - `match_and_set()`
  - `ssls()`

### 模块 apisix.stream.router.ip_port

- Path: `apisix/stream/router/ip_port.lua`
- 函数:
  - `match()`
  - `routes()`
  - `stream_init_worker()`

### 模块 apisix.timers

- Path: `apisix/timers.lua`
- 函数:
  - `check_interval()`
  - `init_worker()`
  - `register_timer()`
  - `unregister_timer()`

### 模块 apisix.upstream

- Path: `apisix/upstream.lua`
- 函数:
  - `check_schema()`
  - `check_upstream_conf()`
  - `init_worker()`
  - `set_by_route()`
  - `set_grpcs_upstream_param()`
  - `upstreams()`

### 模块 apisix.utils.batch-processor

- Path: `apisix/utils/batch-processor.lua`

### 模块 apisix.utils.log-util

- Path: `apisix/utils/log-util.lua`
- 函数:
  - `get_req_original()`

### 模块 apisix.utils.router

- Path: `apisix/utils/router.lua`
- 函数:
  - `new()`

### 模块 apisix.utils.upstream

- Path: `apisix/utils/upstream.lua`
- 函数:
  - `compare_upstream_node()`
