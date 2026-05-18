# Part 1: Prompt Engineering（提示词工程）

## 这一节你会学到什么

- 系统提示词的设计模式
- Few-shot / Chain-of-Thought 等经典技术
- 提示词模板化与版本管理
- 评估和迭代提示词的方法

---

## 从"写提示"到"工程化"

### 什么是 Prompt Engineering？

2023 年，LLM 刚火的时候，大家都在研究"怎么写提示词能让 AI 回答得更好"。

这就是 **Prompt Engineering** — 通过精心设计输入文本，引导 LLM 产生期望的输出。

### 为什么需要工程化？

随便写一句提示和精心设计的提示，效果差距巨大：

```
❌ 随意写：  "帮我写个邮件"
✅ 工程化：  "你是一位专业的商务邮件撰写者。请用正式语气，
             为以下场景写一封不超过200字的邮件：..."
```

---

## 核心技术

### 1. System Prompt（系统提示）

定义 AI 的"角色"和"行为规则"：

```python
system_prompt = """
你是一位资深的技术文档翻译专家。

规则：
- 保持技术术语的准确性
- 中文表达要自然流畅
- 不要添加原文没有的内容
- 代码块保持原样不翻译
"""
```

### 2. Few-shot Learning（少样本学习）

给 LLM 几个示例，让它学会你要的格式：

```python
system_prompt = """
将用户描述转换为 JSON 格式。

示例：
用户：张三，男，28岁，工程师
输出：{"name": "张三", "gender": "男", "age": 28, "job": "工程师"}

用户：...
输出：...
"""
```

### 3. Chain-of-Thought（思维链）

让 LLM "一步步思考"，而不是直接给答案：

```python
system_prompt = """
请一步一步思考：
1. 首先分析问题...
2. 然后列出已知条件...
3. 接着推导过程...
4. 最后给出结论
"""
```

### 4. Output Formatting（输出格式控制）

强制 LLM 按特定格式输出：

```python
system_prompt = """
请用以下格式回复：

## 摘要
（一句话总结）

## 要点
- 要点1
- 要点2

## 行动建议
1. 建议1
2. 建议2
"""
```

---

## 实践内容

本节实践包含：

1. **prompt_basic.py** — 对比不同 system prompt 的效果
2. **prompt_fewshot.py** — Few-shot 示例
3. **prompt_cot.py** — Chain-of-Thought 实践
4. **prompt_template.py** — 提示词模板化管理

---

## 思考题

1. System prompt 太长会有什么影响？
2. Few-shot 示例选得不好，会对结果产生什么影响？
3. 什么时候用 CoT，什么时候不用？

---

## 下一节预告

**Part 2: Context Engineering** — Prompt 只是冰山一角，Context 才是完整的输入上下文管理。我们将学习四大模块：感知、规划、执行、反思。

→ 准备好了告诉我，开始 Part 2！
