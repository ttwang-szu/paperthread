# 句级与段落规范

起草、修改、润色的每一处文字都必须遵守本文件的规则。规则编号（S1、S2）用于修改报告中引用。

## S1. 图表引用

### S1.1 不用括号点名

在读者需要图表理解当前主张的地方引入图表，让读者知道要看哪项关系或对照。避免把图表编号放在句末括号里，例如 `... (Figure 3).`、`... (Table 2).`。也不要为满足点名要求独立插入一个只复述图题的段落（`prose.md` P6）。

可将图表自然写进已有论述，例如以下两种句式。

- **图表作宾语**：`..., as shown / illustrated / provided in Figure X.`
- **图表作主语**：`Figure X presents / illustrates / provides / shows / summarizes / reports ...`

| 弱 | 强 |
|---|---|
| Latency grows linearly with the number of shards (Figure 3). | As shown in Figure 3, latency grows linearly with the number of shards. |
| Our scheme reduces proof size by 41% (Table 2). | Table 2 summarizes the proof sizes; our scheme reduces them by 41%. |
| The protocol consists of three phases (Figure 1). | Figure 1 illustrates the three phases of the protocol. |

### S1.2 图表只能"呈现"，不能"执行"

图表不能做测量、扫参、比较、评估这些动作。这些动作的发起人是我们。

- 图表作主语时，谓语**只能**是呈现类动词：presents、shows、illustrates、provides、summarizes、reports、depicts、plots、lists、compares（仅指"并列展示"）。
- 图表作主语时**禁止**使用的动词：tests、evaluates、measures、sweeps、varies、benchmarks、examines、investigates、explores、analyzes、studies、demonstrates（"证明"义）。
- 实验动作要以 **we** 作主语，结果再交给图表：

> We vary the learning rate from 10⁻⁴ to 10⁻², and the resulting validation loss is given in Figure 5.

> We evaluate all five baselines on the held-out split; Table 3 reports the results.

| 弱 | 强 |
|---|---|
| Figure 5 sweeps the block interval from 1 s to 20 s. | We sweep the block interval from 1 s to 20 s, and Figure 5 presents the resulting stale rates. |
| Table 3 evaluates all baselines on the held-out split. | We evaluate all baselines on the held-out split, and Table 3 reports the results. |
| Figure 4 tests robustness under churn. | We test robustness under churn; the results are shown in Figure 4. |

### S1.3 一致性

- `Figure` 还是 `Fig.`、`Table`、`Section`、`Appendix` 这些引用词，遵循论文模板和稿件中已有的写法，全文统一。没有既定写法时，正文一律用全称 `Figure`。
- 稿件已经在用 `\cref` / `\autoref` 时，沿用原有方式，不要混用手写的 `Figure~\ref{}`。
- 图表编号要防止断行：写作 `Figure~\ref{...}`（`\cref` 会自动处理）。

### S1.4 检查方法

在 `.tex` 中搜索以下模式，结合上下文判断是否需要改写。

- `(Figure`、`(Fig.`、`(Table`、`(\cref`、`(\autoref`、`(see Figure`
- `Figure~\ref{...} (tests|evaluates|measures|sweeps|varies|benchmarks|examines|explores|analyzes)`，`Table` 同理

## S2. 让自然段完成一个论证任务

### S2.1 判断完整性

依照 `prose.md` P6，先判断读者从段首到段末获得了什么认识。只有一两句话的自然段值得复查，句数本身不能决定去留。连续短段若把同一个推理拆碎，应恢复衔接。一段中若已有两项独立任务，即使有压页压力也应考虑分开。

### S2.2 分合方向

- 补充、例子或意义解释与上一段属于同一任务时，并入上一段。若为下一步提出问题或动机，优先与下一段连读。
- 合并时补好指代和逻辑关系。若读者读到段末已经忘记开头的主张，检查是否应该在论证转折处另起一段。
- 孤立短段缺少依据或解释时，利用已有证据补足。若已有完整作用，可独立保留。只有 P3 所列功能都已得到保留或确实无关时才删。

### S2.3 保护结构边界

- 不跨标题合并。定理、定义、算法、图表之前的独立引导语有明确引导作用时保留，单纯预告可以改成解释为什么需要它。
- 摘要按 [P9](prose.md) 保持一个自然段。不要因从问题转到发现、从发现转到设计就另起一段。合并原有段落时补好句间衔接，检查 LaTeX 源码中会实际分段的空行或 `\par`。
- 列表、算法块和公式环境不按自然段判断长度。

### S2.4 执行时机

起草和修改时就要检查论证是否完整。定稿前若需调整段落，先完成分合与衔接，再检测孤词行。
