# Part 3: Agent 核心循环（ReAct / CodeAct）

## 这一节你会学到什么

- ReAct 模式（推理 + 行动）的完整实现
- 工具注册与调度系统
- Agent Loop 的终止条件
- 错误处理与重试机制

---

## ReAct 模式

ReAct = **Re**asoning + **Act**ing

```
Thought: 用户想查天气，我需要调用天气API
Action: call_tool("get_weather", {"city": "北京"})
Observation: 北京今天25°C，晴天
Thought: 已经拿到天气信息，可以回复用户了
Answer: 北京今天25°C，晴天，适合出行！
```

### 核心循环

```python
def agent_loop(user_input: str):
    messages = [{"role": "user", "content": user_input}]
    
    while True:
        # 1. 调用 LLM
        response = llm.chat(messages, tools=tool_schemas)
        
        # 2. 没有工具调用 → 返回结果
        if not response.tool_calls:
            return response.content
        
        # 3. 有工具调用 → 执行工具
        for tool_call in response.tool_calls:
            result = registry.call(tool_call.name, tool_call.arguments)
            # 把结果加入对话
            messages.append(tool_result_message(result))
```

---

## 实践内容

1. **tools_example.py** — 注册你的第一个工具
2. **react_agent.py** — 完整的 ReAct Agent
3. **agent_loop.py** — Agent Loop 的各种终止条件
4. **error_handling.py** — 错误处理与重试

---

## 下一节预告

**Part 4: 记忆系统** — 让 Agent 记住过去的对话和知识。

→ 准备好了告诉我，开始 Part 4！
