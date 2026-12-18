# Qwen ToolCall Proxy

一个零依赖的 OpenAI 兼容代理层，用于让本地 llama.cpp / Qwen2.5-Coder 7B 更稳定地支持 `tools` / `tool_calls`。

它监听一个 HTTP 端口，接收 OpenAI 格式请求，对工具 schema 做瘦身和抗退化处理，再把模型原生输出改写成标准 `tool_calls` 返回。

> 公开版已移除产品名、内网地址、日志和个人信息。默认只监听本机。

## 背景

小模型面对大段工具 schema 时容易退化：重复输出 `type` / `false` / JSON 碎片，导致客户端无法解析工具调用。

本代理做三件事：

1. 限制工具数量和描述长度。
2. 注入抗退化采样参数与停止词。
3. 把模型原生工具输出改写成标准 OpenAI `tool_calls`。

## 启动

```bash
python qwen_tool_proxy.py --port 8081 --upstream http://127.0.0.1:8080 --max-tools 8
```

然后把 OpenAI 兼容客户端的 base URL 指向：

```text
http://127.0.0.1:8081/v1
```

## 参数

| 参数 | 默认 | 说明 |
|---|---|---|
| --host | 0.0.0.0 | 监听地址 |
| --port | 8081 | 监听端口 |
| --upstream | http://127.0.0.1:8080 | 上游 OpenAI 兼容服务 |
| --max-tools | 8 | 发给模型的最大工具数 |
| --repeat-penalty | 1.15 | 抗退化重复惩罚 |

## 测试

```bash
PYTHONPATH=. python -m unittest discover -s tests -v
```

## License

MIT

## Author

hongweigaocc - https://github.com/hongweigaocc
