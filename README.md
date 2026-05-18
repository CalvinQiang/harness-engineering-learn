# Harness Engineering 学习项目

配套《Harness工程：从上下文管理到Agent系统构建》的实践代码库。

## 学习路线

| 阶段 | 主题 | 状态 | 目标 |
|------|------|------|------|
| **Part 0** | 环境搭建 & Hello Agent | ✅ 完成 | 跑通第一个 Agent 调用 |
| **Part 1** | Prompt Engineering | ⬜ 待学 | 理解提示词设计的工程化方法 |
| **Part 2** | Context Engineering | ⬜ 待学 | 上下文构建的四大模块 |
| **Part 3** | Agent 核心循环 | ⬜ 待学 | 实现 ReAct / CodeAct 模式 |
| **Part 4** | 记忆系统 | ⬜ 待学 | 短期 + 长期记忆（Mem0） |
| **Part 5** | Skills 上下文卸载 | ⬜ 待学 | 技能注册、发现、执行 |
| **Part 6** | SubAgent 多智能体 | ⬜ 待学 | 任务拆分、并行执行 |
| **Part 7** | Harness 系统集成 | ⬜ 待学 | 构建完整的 Agent 产品 |

## 项目结构

```
harness-engineering/
├── README.md               # 本文件
├── pyproject.toml          # 项目依赖
├── .env.example            # 环境变量模板
├── src/                    # 源代码
│   └── harness/            # 核心包
│       ├── __init__.py
│       ├── config.py       # 配置管理
│       ├── llm.py          # LLM 调用封装
│       └── tools/          # 工具系统（Part 3+）
├── lessons/                # 各阶段实践代码
│   ├── 00_setup/           # 环境搭建
│   ├── 01_prompt/          # Prompt Engineering
│   ├── 02_context/         # Context Engineering
│   ├── 03_agent_loop/      # Agent 核心循环
│   ├── 04_memory/          # 记忆系统
│   ├── 05_skills/          # Skills 技能系统
│   ├── 06_subagent/        # SubAgent 多智能体
│   └── 07_harness/         # Harness 系统集成
├── notebooks/              # Jupyter 交互式学习（可选）
└── tests/                  # 测试
```

## 快速开始

```bash
# 1. 进入项目
cd ~/code/project/harness-engineering

# 2. 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 3. 安装依赖
pip install -e .

# 4. 配置 API Key
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 5. 跑通第一个 Agent
python lessons/00_setup/hello_agent.py
```
