# Part 2: Context Engineering（上下文工程）

## 这一节你会学到什么

- 上下文工程 vs 提示词工程的区别
- 四大核心模块：感知、规划、执行、反思
- 上下文窗口的管理策略
- 如何构建高质量的输入上下文

---

## 从 Prompt 到 Context

### 核心区别

| | Prompt Engineering | Context Engineering |
|--|-------------------|---------------------|
| 关注点 | 单条输入文本 | 整体输入上下文 |
| 范围 | 一句话/一段话 | 系统提示 + 工具描述 + 历史 + 外部数据 |
| 目标 | 写好提示 | 构建完整的决策环境 |

**比喻：**
- Prompt Engineering = 写好一张纸条
- Context Engineering = 整理好整个办公桌，让 AI 有所有需要的信息

---

## 四大核心模块

### 1. 感知模块（Perception）— 意图识别

LLM 需要先"理解"用户要什么：

```python
def detect_intent(user_input: str) -> str:
    """让 LLM 判断用户意图"""
    response = llm.chat([{
        "role": "system",
        "content": """判断用户意图，只返回类别：
        - question（提问）
        - task（任务）
        - chat（闲聊）
        - complaint（投诉）"""
    }, {
        "role": "user",
        "content": user_input
    }])
    return response.content
```

### 2. 规划模块（Planning）— 任务拆解

复杂任务需要先制定计划：

```python
def create_plan(task: str) -> list[str]:
    """让 LLM 制定执行计划"""
    response = llm.chat([{
        "role": "system",
        "content": "将任务拆解为3-5个步骤，每步一行。"
    }, {
        "role": "user",
        "content": task
    }])
    return response.content.split("\n")
```

### 3. 执行模块（Execution）— CodeAct

让 LLM 通过"写代码"来执行操作：

```python
# LLM 生成的代码
code = """
import requests
weather = requests.get("https://api.weather.com/city=beijing")
print(weather.json())
"""

# 安全执行代码
result = safe_execute(code)
```

### 4. 反思模块（Reflection）— 自我纠错

让 LLM 检查自己的输出：

```python
def reflect(task: str, output: str) -> str:
    """让 LLM 反思并改进输出"""
    response = llm.chat([{
        "role": "system",
        "content": "检查以下输出是否正确完成任务。如果有问题，指出并修正。"
    }, {
        "role": "user",
        "content": f"任务：{task}\n输出：{output}"
    }])
    return response.content
```

---

## 实践内容

本节实践包含：

1. **context_perception.py** — 意图识别模块
2. **context_planning.py** — 任务规划模块
3. **context_execution.py** — CodeAct 执行模块
4. **context_reflection.py** — 反思纠错模块
5. **context_pipeline.py** — 四大模块串联

---

## 下一节预告

**Part 3: Agent 核心循环** — 把四大模块组装成一个完整的 ReAct Agent。

→ 准备好了告诉我，开始 Part 3！
