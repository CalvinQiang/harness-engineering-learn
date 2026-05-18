# Part 0: 环境搭建 & Hello Agent

## 为什么要学这个？

你可能听过"AI Agent"这个词到处都是，但到底什么是 Agent？

**一句话解释：Agent 就是一个能自己"动手干活"的 AI。**

普通 ChatGPT 你问它答，像个百科全书。但 Agent 不一样——它能自己查资料、写代码、调用各种系统，像个真正的员工一样帮你干活。

举个例子：
- **普通 AI：** 你问"今天北京天气怎么样？"，它可能瞎编一个答案
- **Agent：** 你会问同样的问题，它会自己去调天气 API，拿到真实数据再告诉你

这本书里的所有内容，都是在讲"怎么从零构建一个 Agent"。Part 0 是第一步：先让一个最简单的 Agent 跑起来。

---

## 从最简单的开始：跟 AI 对话

在构建复杂 Agent 之前，我们先看看最基础的操作：**调用 AI 的大脑（LLM）**。

### 什么是 LLM？

LLM = Large Language Model，大语言模型。

简单理解：ChatGPT、Claude、DeepSeek 这些产品的"大脑"就是 LLM。你跟它们聊天，本质上是在调用一个 LLM 的 API（接口）。

**类比：** LLM 就像一个超级厉害的翻译官，你给它一段话，它能理解并回复。不同的 LLM 就像不同语言能力的翻译官，有的厉害有的一般。

### API 是什么？

API = Application Programming Interface，应用程序接口。

你不需要打开网页去跟 ChatGPT 聊天，而是可以通过代码直接"调用"它。就像你不需要去银行柜台，可以直接用手机银行转账一样。

**类比：** API 就像一个自动售货机的投币口——你塞进去钱（输入问题），它吐出来东西（AI 的回答）。

---

## 代码逐行讲解

我们来看第一个 Agent 的代码。不要怕，我会逐行解释。

### 文件：`lessons/00_setup/hello_agent.py`

```python
# ---------- 第一部分：准备工作 ----------
import sys
from pathlib import Path

# 这两行的作用是告诉 Python："去找 src/harness 这个目录下的代码"
# 因为我们的代码组织在 src 目录里，需要让 Python 知道去哪找
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))
```

**解释：** 这就像你告诉厨师"食材在冰箱第二层"，这样他知道去哪拿东西。Python 也需要知道我们的代码在哪里。

```python
# ---------- 第二部分：加载配置 ----------
from harness.config import HarnessConfig
from harness.llm import LLM

# 从 .env 文件读取你的 API Key 等配置
config = HarnessConfig.from_env()

# 创建一个 LLM 客户端，就像创建一个"跟 AI 对话的窗口"
llm = LLM(config.llm)
```

**解释：**
- `.env` 文件里存着你的 API Key（就像银行卡密码），告诉程序"用谁的账号去调用 AI"
- `LLM` 类就是"跟 AI 对话的窗口"，你通过它发消息、收回复

```python
# ---------- 第三部分：定义对话历史 ----------
messages = [
    {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
]
```

**解释：** 这是告诉 AI"你是谁"。`system` 消息就像给员工的岗位说明书——定义了它的角色和行为方式。

| role | 含义 | 类比 |
|------|------|------|
| `system` | 系统提示 | 岗位说明书 |
| `user` | 用户说的话 | 你对员工说的话 |
| `assistant` | AI 的回复 | 员工的回复 |

```python
# ---------- 第四部分：对话循环 ----------
while True:
    # 1. 让用户输入
    user_input = input("你: ").strip()
    
    # 如果用户输入 quit 就退出
    if user_input.lower() in ("quit", "exit", "q"):
        print("👋 再见！")
        break
    
    # 2. 把用户的话加到对话历史里
    messages.append({"role": "user", "content": user_input})
    
    # 3. 调用 LLM，把整个对话历史发给它
    response = llm.chat(messages)
    
    # 4. 打印 AI 的回复
    print(f"AI: {response.content}\n")
    
    # 5. 把 AI 的回复也加到对话历史里（这样 AI 能记住之前说过什么）
    messages.append({"role": "assistant", "content": response.content})
```

**解释：** 这就是一个最简单的"对话循环"：

```
你说话 → 存起来 → 发给 AI → AI 回复 → 存起来 → 你再说...
```

**为什么要把每次对话都存起来？** 因为 LLM 是"没有记忆的"——它不记得上一轮说了什么。我们把整个对话历史发给它，它才能"假装"记得之前的对话。

---

## 试一试

### 1. 配置你的 API Key

```bash
cd ~/code/project/harness-engineering

# 复制配置模板
cp .env.example .env

# 用你喜欢的编辑器打开 .env 文件，填入你的 API Key
# 例如用 nano 编辑器：
nano .env
```

在 `.env` 文件里，填入你已有的 API Key：

```
# 选一个填就行
OPENAI_API_KEY=sk-xxxx          # OpenAI 的
OPENROUTER_API_KEY=sk-or-xxx    # OpenRouter 的（推荐，便宜）
```

> **OpenRouter 是什么？** 它是一个"AI 中间商"，一个 Key 就能用 GPT、Claude、DeepSeek 等几十个模型，价格便宜。推荐新手用它。

### 2. 激活虚拟环境并安装依赖

```bash
# 激活虚拟环境（一个隔离的 Python 环境，不影响系统）
source .venv/bin/activate

# 安装项目依赖
pip install -e .
```

### 3. 运行！

```bash
python lessons/00_setup/hello_agent.py
```

你应该会看到：

```
🤖 Hello Agent!
   输入 'quit' 退出

你: 你好！
AI: 你好！有什么我可以帮你的吗？
```

🎉 **恭喜！你已经运行了人生中第一个 Agent！**

虽然它还很简单（只是一个聊天机器人），但这是后面所有复杂 Agent 的基础。

---

## 基础知识小课堂

### LLM 的工作原理（极简版）

LLM 本质上就是一个"超级自动补全"工具。

你在手机上打字，它会猜你下一个词是什么。LLM 做的也是同样的事，只是它读过整个互联网的文本，所以猜得特别准。

```
你输入："北京是中国的"
LLM 预测：首都
最终输出："北京是中国的首都"
```

### Token（标记）

LLM 不是一个字一个字处理的，而是按"Token"处理。

- 英文：一个单词可能是 1-2 个 Token
- 中文：一个汉字通常是 1 个 Token

**为什么要关心这个？** 因为 Token 数量决定了：
1. **速度** — Token 越多，回复越慢
2. **价格** — 按 Token 计费，用得越多越贵
3. **记忆** — 上下文窗口有 Token 上限，超过就"忘记"前面的内容

### Temperature（温度）

这个参数控制 AI 的"创造力"：

| 值 | 效果 | 适用场景 |
|----|------|---------|
| 0 | 确定性高，每次回答几乎一样 | 数据提取、代码生成 |
| 0.7 | 适中 | 日常对话（默认推荐） |
| 1 | 随机性高，每次回答都不一样 | 创意写作、头脑风暴 |

---

## 你学到了什么

1. **LLM 是什么** — AI 的"大脑"
2. **API 是什么** — 跟 AI 大脑通信的"投币口"
3. **Agent 是什么** — 能自己"动手干活"的 AI
4. **对话历史** — LLM 没有记忆，需要我们把历史消息发给它
5. **Token 和 Temperature** — 影响速度、价格和创造性的参数

---

## 思考题

1. 为什么 LLM 需要我们每次把对话历史都发给它？如果只发最新的那条消息会怎样？
2. 你觉得 Temperature=0 和 Temperature=1，哪个更适合用来做数据分析？
3. 这个最简单的 Agent 有什么局限？（提示：它只能聊天，不能"干活"）

---

## 下一节预告

**Part 1: Prompt Engineering** — 同样的 AI，不同的提示词，效果天差地别。我们将学习怎么"说人话"让 AI 更好地理解你。

→ 准备好了告诉我，开始 Part 1！
