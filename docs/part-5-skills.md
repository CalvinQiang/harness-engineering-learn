# Part 5: Skills（上下文卸载）

## 这一节你会学到什么

- 什么是 Skills，为什么要"卸载上下文"
- Skill 的注册与发现机制
- 动态加载与执行
- 什么时候该用 Skill

---

## 为什么需要 Skills？

当 Agent 变复杂，所有知识都塞进 system prompt 会撑爆上下文窗口。

**Skills 的核心思想：** 不把所有技能都写死在提示词里，而是按需加载。

```
用户："帮我写个爬虫"
→ Agent 检测到需要"爬虫"技能
→ 从 skills/ 目录加载 spider.md
→ 把技能内容注入上下文
→ 执行任务
```

---

## 实践内容

1. **skill_registry.py** — 技能注册系统
2. **skill_loader.py** — 动态加载器
3. **my_first_skill.py** — 创建你的第一个 Skill

---

## 下一节预告

**Part 6: SubAgent** — 多智能体协作，让多个 Agent 并行工作。

→ 准备好了告诉我，开始 Part 6！
