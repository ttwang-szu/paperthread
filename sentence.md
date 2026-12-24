# 句子与用词规范

整理自 Soung Chang LIEW, *Log of Comments on Writing* (2021)，面向中国作者常见问题；例句为改写。起草、修订、润色时遵守。规则编号（W1–W8）用于修改报告中引用。指代问题见 `reference.md`，图表引用和段落长度见 `style.md`，公式见 `notation.md`。

先按 `prose.md` 把握原段落的论证任务。W1–W4 优先解决确实妨碍理解的问题。W5–W8 用于处理具体用词和格式问题。句式建议不能替代对上下文的判断。

## W1. 句子结构

- **判断 `which` 的指向和分量**。先行词唯一、从句自然解释关系时保留（P4）。指向不清时写出名词，后半句是独立重点时可拆句。改为 `-ing` 结构时检查逻辑主语和因果强度。
- **按理解负担决定分合**。嵌套过深或主干难辨时拆句，保留原有转折、条件和推理。连续短句割裂同一步推理时，可以合并或补出缺失的前提。
- **目的和做法的顺序由前文决定**。读者还不知道为什么做下一步时，可用 `To understand why …, we …` 承接疑问。目的已清楚时，直接交代做法。
- **直接说**：`There exists a phase error causing ...` → `A phase error causes ...`。`there exists` 留给定理。
- **用主动语态，写清谁做的**：`It is shown that ...` → `We show that ...`。可以放心用 `we`。
- **一段一个论证任务**。按 P6 和 `style.md` S2 判断何处展开或分段。

## W2. 主张与证据

- 让主要贡献清晰可辨。概括结果时可先给结论，再给证据。解释发现时可以从观察入手，分析原因和意义。引入方法时可以先建立直觉、揭示困难，再说明选择。不要把任一种顺序套在所有段落上。
- 段落之间应有承接。下一段可以回答上一段留下的问题，无须每段都以问句收尾。
- 贡献的轻重分配见 `emphasis.md`。

## W3. 用词朴素

- 用领域里通行的说法，不自造词和新奇表达。
- `utilize`、`leverage` → `use`。只在巧妙地把某物用于它本来用途之外时保留。
- `novel` 删掉；新不新由读者判断。`our proposed scheme` → `our scheme`。
- `propose` 不要过度使用，可换 `present`、`design`，或直接用动词说做了什么。（偏好项）
- 简单的图用 `shows`；`illustrates` 用于借图说明一个一般性的想法。
- `denote` 不要滥用：`where v is the speed`。
- `actually` 只在纠正读者可能的错误印象时用。

## W4. 表达精确

- 比较要给对象、指标、幅度、条件。`better`、`advantages`、`normal schemes` 单独出现都要补全。
- `normally` → 给出频次或比例。
- 表原因用 `because`，不用 `as`（`as` 也可表示“与此同时”）。
- `number of users`，不写 `user number`（像编号）。
- 区分 `accuracy`（离真值多近）和 `precision`（分辨率或方差）；`compute`、`calculate`、`derive`；`estimate`（一个具体值）和 `estimation`（过程）。
- 复合修饰语加连字符：`channel-coded system`、`point-to-point link`。

## W5. 冠词与单复数

- 单数可数名词前通常需要 `a` 或 `the`；专有名称和泛指的动作名词（`decoding`、`training`）不加。`a` / `the` 的声明与引用关系见 `reference.md` R3。
- `a` / `an` 按读音：`an ML decoder`。
- 名词作定语用单数：`a 64-point FFT`、`a 5-agent system`。
- `traffic`、`feedback`、`work`（指研究工作，`Related Work`）不加 `s`。
- `fewer errors`（可数），`less delay`（不可数）。
- `users A and B`；`more than one item is`。

## W6. 过渡与连接

先按 P2 判断相邻句的关系。若读者需要自己猜出一个条件或原因，优先补足依据明确的那一步。语义已自然承接时，无须再加连接词。下表只用于处理具体搭配，不能通过批量替换制造连贯感。

| 避免 | 改为 |
|---|---|
| Besides, | In addition, / Furthermore, |
| In detail, （句首） | Specifically, / In particular, |
| Similar to [11], we ... | As in [11], we ... |
| Different from [11], ... | Unlike [11], ... / Unlike the method in [11], ... |
| Comparing with A, B ... | Compared with A, B ... |
| Firstly, Secondly | First, Second（美式期刊会议） |
| more and more | increasing / a growing number of |
| a lot of | much / many |
| due to（反复出现） | because of / caused by / owing to |

对比两个事物用 `unlike`、`in contrast to`、`by contrast`；`contrary to` 用于与看法或预期相反。

## W7. 常见搭配错误

| 错 | 对 |
|---|---|
| denoted as x | denoted by x |
| composes of | consists of / is composed of / comprises |
| call it as X | call it X |
| is referred as X | is referred to as X |
| as follow / as below / as following | as follows / below |
| let the node to send | let the node send |
| totally N devices | N devices in total |
| I ever saw | I saw / I have seen |

## W8. 时态与格式

- 作者做过的动作用过去时或现在时（沿用稿件既定写法）；至今仍成立的系统性质和结论用现在时。
- 句子不以数学符号开头：`. The variable x(t) is positive.`
- 显示公式前是否加冒号，与同一句写成行内公式时一致。
- 图题编号后有标点（模板已处理时不动）。
- `BER performance` → `BER`；图题里多余的 `Comparison of` 删掉。

## 检查方法

在 `.tex` 中搜索：`which`、`utiliz`、`leverag`、`novel`、`propos`、`Besides`、`In detail`, `Different from`、`Similar to`、`Comparing with`、`denoted as`、`composes of`、`as follow`、`a lot of`、`more and more`、`It is (shown|observed|known)`、`there exists`、`In order to`。命中是线索，不是错误，逐条判断。
