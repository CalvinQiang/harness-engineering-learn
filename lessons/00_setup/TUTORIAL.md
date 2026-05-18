# Part 0: 环境搭建 & Hello Agent

## 这一节你会学到什么

- LLM API 的基本调用方式
- 一个最简单的 Agent 长什么样
- 为后续学习打下基础

---

## 核心概念：什么是 Agent？

**Agent = LLM + 循环**

最简单的理解：

```
用户输入 → LLM 思考 → 返回结果
```

但 Agent 的厉害之处在于它能**调用工具**，所以真正的循环是：

```
用户输入 → LLM 思考 → 要调工具？ 
                        ├─ 是 → 执行工具 → 结果反馈给 LLM → 继续思考
                        └─ 否 → 返回结果给用户
```

这个循环就是后面要深入学的 **Agent Loop**。

---

## LLM API 调用原理

所有 LLM（GPT、Claude、DeepSeek 等）都兼容 OpenAI 的 API 格式：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-xxx")

response = client.chat.completions.create(
    model="gpt-4o-mini",          # 模型名
    messages=[                     # 对话历史
        {"role": "system", "content": "你是一个助手"},
        {"role": "user", "content": "你好"},
    ],
)

print(response.choices[0].message.content)  # LLM 的回复
```

### 关键概念

| 概念 | 说明 |
|------|------|
| `messages` | 对话历史列表，每条是一个 dict |
| `role` | `system`=系统提示，`user`=用户消息，`assistant`=AI回复 |
| `model` | 模型名，不同 provider 用不同名字 |
| `temperature` | 创造力，0=确定性，1=随机性高 |

---

## 动手实践

### 1. 配置环境

```bash
cd ~/code/project/harness-engineering
cp .env.example .env
# 编辑 .env，填入你的 API Key
```

### 2. 运行第一个 Agent

```bash
source .venv/bin/activate
python lessons/00_setup/hello_agent.py
```

### 3. 观察代码

打开 `lessons/00_setup/hello_agent.py`，重点关注：

1. **配置加载** — 从 `.env` 读取 API Key
2. **消息列表** — `messages` 是一个 list，每轮对话都往里 append
3. **调用 LLM** — `llm.chat(messages)` 发送请求并获取回复
4. **对话循环** — `while True` 不断接收用户输入

---

## 思考题

1. 为什么对话历史要保存在 `messages` 列表里？（提示：LLM 没有记忆）
2. 如果不传 `system` 消息，LLM 会怎样？
3. `temperature=0` 和 `temperature=1` 的回答有什么区别？

---

## 下一节预告

**Part 1: Prompt Engineering** — 同样的 LLM，不同的提示词，效果天差地别。我们将学习如何设计高质量的系统提示词。

→ 准备好了告诉我，开始 Part 1！
