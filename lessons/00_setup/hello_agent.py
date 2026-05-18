"""Part 0: 环境搭建 & Hello Agent

这是你的第一个 Agent！目标：
1. 理解 LLM API 的基本调用方式
2. 看到 Agent 的核心循环：接收输入 → 调用 LLM → 返回结果
3. 为后续学习打下基础

运行方式:
    cd ~/code/project/harness-engineering
    source .venv/bin/activate
    python lessons/00_setup/hello_agent.py
"""

import sys
from pathlib import Path

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from harness.config import HarnessConfig
from harness.llm import LLM


def simple_chat():
    """最简单的对话 — 没有工具，纯文本交互"""
    config = HarnessConfig.from_env()
    llm = LLM(config.llm)

    print("🤖 Hello Agent!")
    print("   输入 'quit' 退出\n")

    messages = [
        {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
    ]

    while True:
        user_input = input("你: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            print("👋 再见！")
            break

        messages.append({"role": "user", "content": user_input})

        response = llm.chat(messages)
        print(f"AI: {response.content}\n")

        messages.append({"role": "assistant", "content": response.content})


if __name__ == "__main__":
    simple_chat()
