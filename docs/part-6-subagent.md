# Part 6: SubAgent（多智能体协作）

## 这一节你会学到什么

- Orchestrator-Worker 模式
- 任务拆分与并行执行
- 多 Agent 间的信息传递
- 结果汇总与冲突处理

---

## 单 Agent 的瓶颈

一个 Agent 处理复杂任务时：
- 上下文越来越长 → 速度变慢
- 一个任务卡住 → 整体阻塞
- 不同子任务可能互相干扰

## 多 Agent 的优势

```
用户："帮我调研3个竞品并写报告"
        ↓
   Orchestrator（调度者）
   ├── Worker A：调研竞品1
   ├── Worker B：调研竞品2
   └── Worker C：调研竞品3
        ↓
   Orchestrator 汇总 → 输出报告
```

---

## 实践内容

1. **worker.py** — Worker Agent 实现
2. **orchestrator.py** — 调度者实现
3. **parallel_tasks.py** — 并行任务执行
4. **result_merger.py** — 结果汇总

---

## 下一节预告

**Part 7: Harness 系统集成** — 把所有模块组合成一个完整的 Agent 产品。

→ 准备好了告诉我，开始 Part 7！
