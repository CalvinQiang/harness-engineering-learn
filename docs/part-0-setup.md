# Part 0: 环境搭建 & Hello Agent

## 为什么要学这个？

你可能听过"AI Agent"这个词到处都是，但到底什么是 Agent？

**一句话解释：Agent 就是一个能自己"动手干活"的 AI。**

普通 ChatGPT 你问它答，像个百科全书。但 Agent 不一样——它能自己查资料、写代码、调用各种系统，像个真正的员工帮你干活。

举个例子：
- **普通 AI：** 你问"今天北京天气怎么样？"，它可能瞎编一个答案
- **Agent：** 你问同样的问题，它会自己去调天气 API，拿到真实数据再告诉你

这本书里的所有内容，都是在讲"怎么从零构建一个 Agent"。Part 0 是第一步：先让一个最简单的 Agent 跑起来。

**学完这一章，你会：**
1. 理解什么是 LLM、API、Agent
2. 看懂一个最简单的 Agent 代码
3. 亲手运行第一个 Agent

---

## 背景知识：像聊天一样理解技术概念

### 什么是 LLM？

LLM = Large Language Model，大语言模型。

简单理解：ChatGPT、Claude、DeepSeek 这些产品的"大脑"就是 LLM。你跟它们聊天，本质上是在调用一个 LLM 的 API（接口）。

**类比：** LLM 就像一个超级厉害的翻译官，你给它一段话，它能理解并回复。不同的 LLM 就像不同语言能力的翻译官，有的厉害有的一般。

**LLM 的工作原理（极简版）：**
LLM 本质上就是一个"超级自动补全"工具。你在手机上打字，它会猜你下一个词是什么。LLM 做的也是同样的事，只是它读过整个互联网的文本，所以猜得特别准。

```
你输入："北京是中国的"
LLM 预测：首都
最终输出："北京是中国的首都"
```

### API 是什么？

API = Application Programming Interface，应用程序接口。

你不需要打开网页去跟 ChatGPT 聊天，而是可以通过代码直接"调用"它。就像你不需要去银行柜台，可以直接用手机银行转账一样。

**类比：** API 就像一个自动售货机的投币口——你塞进去钱（输入问题），它吐出来东西（AI 的回答）。

### 什么是 Agent？

**Agent = LLM + 能力**

普通 LLM 只能聊天，但 Agent 能：
- 调用工具（比如查天气、搜索网页）
- 执行代码
- 记住之前的对话
- 自己规划任务

**类比：**
- LLM = 一个很聪明的人，但只能聊天
- Agent = 一个很聪明的人 + 能打电话、能查资料、能记笔记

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

## 代码逐行讲解

我们来看第一个 Agent 的代码。不要怕，我会逐行解释。

### 文件：`lessons/00_setup/hello_agent.py`

#### 第一部分：准备工作

```python
import sys
from pathlib import Path

# 这两行的作用是告诉 Python："去找 src/harness 这个目录下的代码"
# 因为我们的代码组织在 src 目录里，需要让 Python 知道去哪找
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))
```

**解释：** 这就像你告诉厨师"食材在冰箱第二层"，这样他知道去哪拿东西。Python 也需要知道我们的代码在哪里。

**为什么需要这行？**
- 我们的项目结构是 `src/harness/`，Python 默认找不到这个目录
- 这行代码相当于在 Python 的"搜索路径"里加了一个新位置
- 这样 `from harness.xxx import ...` 就能正常工作了

#### 第二部分：加载配置

```python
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

**config.py 做了什么？**
```python
# 简化版解释
class HarnessConfig:
    @classmethod
    def from_env(cls):
        # 1. 找到项目根目录下的 .env 文件
        # 2. 读取里面的配置（API Key、模型名称等）
        # 3. 返回一个配置对象
```

**llm.py 做了什么？**
```python
# 简化版解释
class LLM:
    def __init__(self, config):
        # 创建一个 OpenAI 客户端（兼容各种 API）
        self.client = OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
        )
    
    def chat(self, messages):
        # 把消息发给 AI，拿到回复
        response = self.client.chat.completions.create(
            model=self.config.model,
            messages=messages,
        )
        return response
```

#### 第三部分：定义对话历史

```python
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

**为什么需要 system 消息？**
- 它定义了 AI 的"人设"
- 比如你可以写："你是一个专业的程序员，用中文回答"
- AI 会根据这个设定来调整回答风格

#### 第四部分：对话循环

```python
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

**详细流程图：**
```
┌─────────────────────────────────────────────────────────┐
│  while True:                                            │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 1. 你输入: "你好"                                    ││
│  └─────────────────────────────────────────────────────┘│
│                        ↓                               │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 2. 存到 messages: [{"role":"user","content":"你好"}] ││
│  └─────────────────────────────────────────────────────┘│
│                        ↓                               │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 3. 发给 AI: messages = [system + user消息]           ││
│  └─────────────────────────────────────────────────────┘│
│                        ↓                               │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 4. AI 回复: "你好！有什么我可以帮你的吗？"           ││
│  └─────────────────────────────────────────────────────┘│
│                        ↓                               │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 5. 存到 messages: [..., assistant消息]               ││
│  └─────────────────────────────────────────────────────┘│
│                        ↓                               │
│  ┌─────────────────────────────────────────────────────┐│
│  │ 6. 回到第1步，等待你下一次输入                        ││
│  └─────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────┘
```

---

## 项目结构说明

```
harness-engineering/
├── .env.example          # 环境变量模板（复制一份改名为 .env）
├── .env                  # 你的真实配置（API Key 在这里，不要提交到 git）
├── pyproject.toml        # 项目依赖配置
├── src/harness/          # 核心库代码
│   ├── config.py         # 配置管理（读取 .env）
│   └── llm.py            # LLM 调用封装
├── lessons/              # 各阶段实践代码
│   └── 00_setup/         # Part 0 的实践
│       └── hello_agent.py  # 你正在学的这个文件
└── docs/                 # 讲解文档（就是你现在看的这个）
    ├── README.md
    └── part-0-setup.md   # 本章文档
```

### 关键文件说明

| 文件 | 作用 | 类比 |
|------|------|------|
| `.env` | 存 API Key 等配置 | 银行卡密码 |
| `config.py` | 读取配置 | 银行卡读卡器 |
| `llm.py` | 封装 AI 调用 | 手机银行 APP |
| `hello_agent.py` | 第一个 Agent | 你的第一次转账 |

---

## 动手实践

### 第一步：配置你的 API Key

```bash
cd ~/code/project/harness-engineering

# 复制配置模板
cp .env.example .env

# 用你喜欢的编辑器打开 .env 文件
# Mac 推荐用 nano（简单）：
nano .env
```

在 `.env` 文件里，填入你已有的 API Key：

```bash
# 选一个填就行
OPENAI_API_KEY=sk-xxxx          # OpenAI 的
OPENROUTER_API_KEY=sk-or-xxx    # OpenRouter 的（推荐，便宜）
```

> **OpenRouter 是什么？** 它是一个"AI 中间商"，一个 Key 就能用 GPT、Claude、DeepSeek 等几十个模型，价格便宜。推荐新手用它。

### 第二步：激活虚拟环境并安装依赖

```bash
# 激活虚拟环境（一个隔离的 Python 环境，不影响系统）
source .venv/bin/activate

# 安装项目依赖
pip install -e .
```

**什么是虚拟环境？**
- 就像一个"独立的厨房"，里面装了你需要的工具
- 不会影响你电脑上其他的 Python 项目
- 用完可以关掉，不会留下垃圾

### 第三步：验证环境（重要！）

在运行之前，先确认一切就绪：

```bash
# 检查 Python 版本（需要 3.10 或更高）
python --version

# 检查依赖是否安装成功
python -c "import openai; print('✅ openai OK')"

# 检查 .env 配置是否能读取
python -c "
from harness.config import HarnessConfig
config = HarnessConfig.from_env()
print(f'✅ 配置加载成功')
print(f'   模型: {config.llm.model}')
print(f'   API: {config.llm.base_url[:30]}...')
"
```

**如果报错怎么办？**
- `ModuleNotFoundError` → 回到第二步，确认 `pip install -e .` 执行成功
- `API key not found` → 检查 `.env` 文件是否存在，API Key 是否填对

### 第四步：运行！

```bash
python lessons/00_setup/hello_agent.py
```

你应该会看到：

```
🤖 Hello Agent!
   输入 'quit' 退出

你: 你好！
AI: 你好！有什么我可以帮你的吗？

你: 你叫什么名字？
AI: 我是一个 AI 助手，没有名字。你可以叫我"助手"或者随便什么名字。

你: quit
👋 再见！
```

🎉 **恭喜！你已经运行了人生中第一个 Agent！**

虽然它还很简单（只是一个聊天机器人），但这是后面所有复杂 Agent 的基础。

---

## 常见问题

### Q1：运行时报错 "ModuleNotFoundError: No module named 'harness'"
**原因：** Python 找不到我们的代码
**解决：**
1. 确认你在项目根目录（`cd ~/code/project/harness-engineering`）
2. 确认虚拟环境已激活（看命令行前面有没有 `(.venv)`）
3. 确认已安装依赖（`pip install -e .`）

### Q2：运行时报错 "API key not found"
**原因：** .env 文件没配置好
**解决：**
1. 确认 .env 文件存在（`ls -la .env`）
2. 确认 API Key 填对了（注意不要有多余空格）
3. 确认 API Key 是有效的（去对应平台检查）

### Q3：AI 回复很慢
**原因：** 网络延迟或模型太大
**解决：**
1. 换一个更快的模型（比如 `gpt-4o-mini`）
2. 检查网络连接
3. 这是正常的，LLM 调用需要时间

### Q4：AI 回复乱码
**原因：** 终端编码问题
**解决：** 尝试设置环境变量 `export PYTHONIOENCODING=utf-8`

### Q5：怎么退出程序？
**解决：** 输入 `quit`、`exit` 或 `q`，然后按回车。或者直接按 `Ctrl+C` 强制退出。

### Q6：对话历史会保存吗？
**不会。** 关闭程序后对话就没了。这是 Part 0 的局限——我们还没有学习"记忆系统"（Part 4 会讲）。现在每次运行都是从零开始。

---

## 你学到了什么

1. **LLM 是什么** — AI 的"大脑"
2. **API 是什么** — 跟 AI 大脑通信的"投币口"
3. **Agent 是什么** — 能自己"动手干活"的 AI
4. **对话历史** — LLM 没有记忆，需要我们把历史消息发给它
5. **Token 和 Temperature** — 影响速度、价格和创造性的参数
6. **项目结构** — 知道每个文件是干什么的

---

## 思考题

1. **为什么 LLM 需要我们每次把对话历史都发给它？** 如果只发最新的那条消息会怎样？
   <details>
   <summary>点击查看答案</summary>
   因为 LLM 是"无状态的"，每次调用都是独立的，它不记得上一次说了什么。如果只发最新消息，AI 就不知道上下文，无法进行连贯的对话。
   </details>

2. **你觉得 Temperature=0 和 Temperature=1，哪个更适合用来做数据分析？**
   <details>
   <summary>点击查看答案</summary>
   Temperature=0 更适合数据分析。因为数据分析需要准确、一致的结果，不能有随机性。
   </details>

3. **这个最简单的 Agent 有什么局限？**（提示：它只能聊天，不能"干活"）
   <details>
   <summary>点击查看答案</summary>
   它不能调用工具、不能执行代码、不能记住长期信息、不能自己规划任务。只是一个简单的聊天机器人，还不是一个真正的 Agent。
   </details>

4. **如果我想让 AI 扮演一个"翻译官"，应该怎么修改 system 消息？**
   <details>
   <summary>点击查看答案</summary>
   把 system 消息改成：`{"role": "system", "content": "你是一个专业的翻译官。用户会给你中文，你翻译成英文；用户给你英文，你翻译成中文。只输出翻译结果，不要解释。"}`
   </details>

---

## 下一节预告

**Part 1: Prompt Engineering** — 同样的 AI，不同的提示词，效果天差地别。我们将学习怎么"说人话"让 AI 更好地理解你。

→ 准备好了告诉我，开始 Part 1！
