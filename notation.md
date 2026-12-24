# 符号体系与公式排版

规则编号（N1–N4）用于修改报告中引用。

## N0. 优先级

1. 稿件导言区（preamble）中已有的宏和稿件已形成的符号惯例，优先级最高。修改时沿用它们，不要引入与之冲突的新写法。
2. 稿件没有既定惯例时，使用下面 N1 中的默认体系。它参照密码学和安全领域的惯例，用多层级字体区分对象类型。
3. 目标会议或领域有强惯例时（例如 ML 论文里的 $\theta$、$\mathcal{L}$），保留该惯例，但仍要遵守 N2 和 N3。

## N1. 默认字体层级

| 对象 | 字体 | 示例 | LaTeX |
|---|---|---|---|
| 标量、下标、计数变量 | 斜体小写 | $x, n, i, t$ | `x` |
| 向量 | 粗体小写 | $\mathbf{x}, \mathbf{w}$；希腊字母 $\boldsymbol{\theta}$ | `\mathbf{x}`、`\boldsymbol{\theta}` |
| 矩阵 | 粗体大写 | $\mathbf{A}, \mathbf{M}$ | `\mathbf{A}` |
| 集合、空间、分布、敌手 | 花体 | $\mathcal{S}, \mathcal{X}, \mathcal{D}, \mathcal{A}$ | `\mathcal{S}` |
| 数域 | 黑板粗体 | $\mathbb{N}, \mathbb{Z}_p, \mathbb{R}, \mathbb{G}$ | `\mathbb{Z}_p` |
| 算法、协议、过程、方案 | 无衬线体 | $\mathsf{Setup}, \mathsf{KeyGen}, \mathsf{Sign}, \mathsf{Verify}, \Pi$ | `\mathsf{KeyGen}` |
| 谕言机 | 花体 + 无衬线下标 | $\mathcal{O}_{\mathsf{Sign}}$ | `\mathcal{O}_{\mathsf{Sign}}` |
| 安全实验、优势 | 无衬线体 + 上下标 | $\mathsf{Exp}^{\mathsf{euf}}_{\Pi,\mathcal{A}}(\lambda)$，$\mathsf{Adv}^{\mathsf{euf}}_{\Pi,\mathcal{A}}(\lambda)$ | `\mathsf{Exp}^{\mathsf{euf}}_{\Pi,\mathcal{A}}(\lambda)` |
| 常量串、消息类型、标签 | 等宽体 | $\texttt{commit}, \texttt{reveal}$ | `\texttt{commit}` |
| 安全参数 | 固定符号 | $\lambda$，输入写作 $1^\lambda$ | `\lambda`、`1^\lambda` |
| 可忽略函数、多项式 | 无衬线体 | $\mathsf{negl}(\lambda), \mathsf{poly}(\lambda)$ | `\mathsf{negl}(\lambda)` |
| 概率、期望 | 固定算子 | $\Pr[\cdot]$，$\mathbb{E}[\cdot]$ | `\Pr[\cdot]`、`\mathbb{E}[\cdot]` |
| 确定性赋值 / 随机采样 / 定义 | 箭头与等号 | $y \gets \mathsf{F}(x)$；$r \xleftarrow{\$} \{0,1\}^\lambda$；$f(x) \coloneqq \dots$ | `\gets`、`\xleftarrow{\$}`（mathtools）、`\coloneqq` |
| 拼接 | 双竖线 | $a \,\|\, b$ | `a \,\|\, b` |

补充规则：

- **多字母名称不能用斜体**：`$KeyGen$` 会被读作 $K \cdot e \cdot y \cdots$ 的乘积。算法名称用 `\mathsf`，描述性的下标用 `\mathrm` 或 `\mathsf`，例如 $x_{\mathrm{max}}$、$t_{\mathsf{prop}}$。
- **建议在导言区定义宏**，避免同一个对象在全文写出两种字体：

```latex
\newcommand{\alg}[1]{\mathsf{#1}}      % 算法 / 协议
\newcommand{\negl}{\mathsf{negl}}
\newcommand{\sample}{\xleftarrow{\$}}
\newcommand{\adv}{\mathcal{A}}
```

  加宏之前先检查导言区里有没有同名或同义的宏，有就沿用。

## N2. 符号一致性

- 一个符号只表示一个对象，一个对象只用一个符号，全文统一（包括图表和附录）。
- 符号在第一次出现时定义；定义位置在正文中，不能只在附录里定义。
- 符号较多（大约超过 15 个）时，在预备知识一节放一张符号表。
- 不为只用一两次的短语引入符号（与 `narrative.md` 第 10 节中摘要的记号规则一致）。

## N3. 行内公式与行间公式

### N3.1 放在哪里

**行间（独立成行）**：

- 核心定义、主定理里的关键式子、文中会反复引用的公式；
- 长公式（在行内会占据大半行或跨行的）；
- 含有大型结构的公式：分式 `\frac`、带上下限的 `\sum` / `\prod` / `\int`、多行对齐、分段函数、矩阵。

**行内**：

- 简短公式、一般性定义、变量取值范围，例如 $n = |\mathcal{S}|$、$i \in [n]$、$p \in (0,1)$；
- 行内必须用分式时，写作 $a/b$ 或 `\tfrac`，不用 `\frac`。

### N3.2 行间公式必须编号

- 所有行间公式都要编号，不使用无编号的行间公式。
- 禁止使用：`\[ ... \]`、`$$ ... $$`、`equation*`、`align*`、`gather*`、`multline*`，以及 `align` 中的 `\nonumber` / `\notag`（多行只编一个号的情况除外，见下一条）。
- 用 `equation`、`align`、`gather`。多行推导只需要一个编号时，用 `equation` + `split`。
- 每个行间公式都加 `\label{eq:...}`，便于引用。
- 一个公式如果"不值得编号"，往往说明它应该放在行内（回到 N3.1 判断）。

### N3.3 引用公式

- 用 `\eqref{}` 或稿件已有的 `\cref{}` 方式引用，句式参照 `style.md` S1。例如 `By Eq.~\eqref{eq:objective}, ...`、`Substituting (3) into (5) yields ...`。
- 公式和图表一样不能执行动作：不写 `Eq. (3) computes ...`，而写 `We compute ... via Eq. (3)` 或 `Eq. (3) gives / defines ...`。

## N4. 检查方法

在 `.tex` 中搜索以下内容并逐条处理：

- `\[`、`$$`、`equation*`、`align*`、`gather*`、`\nonumber`、`\notag`
- 行内的 `\frac`、`\sum_`、`\int_`（在 `$...$` 内部）
- 斜体的多字母标识符，例如 `$[A-Za-z]{3,}$`、`_{[a-z]{3,}}`
- 同一对象的不同写法（例如同时出现 `\mathsf{Sign}` 和 `\mathrm{Sign}`）
