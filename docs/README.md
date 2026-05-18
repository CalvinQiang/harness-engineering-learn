# 《Harness 实战：从零构建 AI Agent》— 目录

> Harness 实战：从零构建 AI Agent

## 前言

本文档是《Harness 实战：从零构建 AI Agent》的学习手册，配套代码仓库使用。
涵盖从基础的 LLM API 调用到完整的 Agent 系统构建。

---

## 目录

### Part 0: 环境搭建 & Hello Agent
[→ 阅读](part-0-setup.md)
- LLM API 基本调用
- Agent 的核心概念
- 跑通第一个 Agent

### Part 1: Prompt Engineering（提示词工程）
[→ 阅读](part-1-prompt.md)
- 系统提示词设计
- Few-shot / Chain-of-Thought
- 输出格式控制
- 提示词模板化

### Part 2: Context Engineering（上下文工程）
[→ 阅读](part-2-context.md)
- 感知模块（意图识别）
- 规划模块（任务拆解）
- 执行模块（CodeAct）
- 反思模块（自我纠错）

### Part 3: Agent 核心循环
[→ 阅读](part-3-agent-loop.md)
- ReAct 模式（推理 + 行动）
- 工具注册与调度
- Agent Loop 终止条件
- 错误处理与重试

### Part 4: 记忆系统
[→ 阅读](part-4-memory.md)
- 短期记忆（对话历史）
- 长期记忆（Mem0）
- 记忆检索与整合
- 上下文压缩

### Part 5: Skills（上下文卸载）
[→ 阅读](part-5-skills.md)
- 为什么需要 Skills
- 技能注册与发现
- 动态加载与执行

### Part 6: SubAgent（多智能体协作）
[→ 阅读](part-6-subagent.md)
- Orchestrator-Worker 模式
- 并行任务执行
- 结果汇总

### Part 7: Harness 系统集成
[→ 阅读](part-7-harness.md)
- 完整 Agent 产品
- CLI 交互界面
- 配置管理

---

## 全书总结

| 阶段 | 关键概念 | 一句话总结 |
|------|---------|-----------|
| Part 0 | Hello Agent | LLM + 循环 = Agent |
| Part 1 | Prompt Engineering | 写好提示词 |
| Part 2 | Context Engineering | 构建完整输入上下文 |
| Part 3 | Agent Loop | 让 Agent 能调工具 |
| Part 4 | Memory | 让 Agent 有记忆 |
| Part 5 | Skills | 按需加载能力 |
| Part 6 | SubAgent | 多 Agent 协作 |
| Part 7 | Harness | 完整产品化 |
