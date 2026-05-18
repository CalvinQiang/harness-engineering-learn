# Part 7: Harness 系统集成

## 这一节你会学到什么

- 整合前面所有模块
- 构建一个完整的 Agent 产品
- CLI 交互界面
- 配置管理与热重载

---

## 什么是 Harness？

**Agent = Model + Harness**

Harness 是包裹在 LLM 外面的"工程系统"：
- 工具调用
- 记忆管理
- 技能加载
- 多 Agent 协作
- 上下文压缩

同一个模型，不同的 Harness，表现天差地别。

---

## 实践内容

1. **full_agent.py** — 完整 Agent 实现
2. **cli_interface.py** — 命令行交互界面
3. **config_hotreload.py** — 配置热重载

---

## 回顾

| Part | 学到了什么 |
|------|-----------|
| 0 | LLM API 调用基础 |
| 1 | Prompt Engineering |
| 2 | Context Engineering 四大模块 |
| 3 | Agent 核心循环（ReAct） |
| 4 | 记忆系统 |
| 5 | Skills 技能系统 |
| 6 | SubAgent 多智能体 |
| 7 | 完整 Harness 系统 |

🎉 恭喜完成所有课程！

---

## 继续深入

- 阅读《Harness工程》书籍获取更多细节
- 研究 Claude Code / OpenClaw 的源码
- 尝试用这些知识构建自己的 Agent 产品
