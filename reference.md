# 术语、符号与指代规范

起草、修订、润色的每一处文字都遵守本文件。规则编号（R1–R6）用于修改报告中引用。

**改指代不能改意思**：合并名称、把代词换成名词、补充术语解释时，依据只能来自稿件或作者。无法确定两个叫法是否同一对象、或代词指谁时，**不要猜**，列出可能的读法交给作者。下面“强”例中多出的信息，都假定作者已经确认。

**类比的范围**　下表只借用程序中标识符的命名和引用规则。读者看到名词、缩写、代词或符号时，应当立即知道它指什么。句式、段落节奏和解释深度按 `prose.md` 判断。为澄清指代，可以多写几个词，把对象和逻辑关系说清楚。

| 写代码 | 写论文 | 规则 |
|---|---|---|
| 不中途改变量名 | 一个对象只用一个名字 | R1 |
| 一个名字不指两样东西 | 一个名字、缩写、符号只给一个含义 | R2 |
| 先声明，后使用 | 术语先定义，再使用 | R3 |
| 引用必须唯一解析 | 代词和指示词必须只有一个可能的所指 | R4 |
| 接口两端名字一致 | 正文、图、表、公式、算法叫法一致 | R5 |

## R1. 一个对象，一个名字

- 每个关键的模块、方法、数据结构、指标、实验条件都有一个规范名，定义一次，原样使用。
- “避免重复、换个同义词”的作文习惯不适用于技术名词。读者看到两个名字，会认为是两个东西。
- 允许已声明的简称（首次出现时给出全称和简称，之后只用简称）。
- 改名时搜索全文替换；旧名最容易残留在图注、表头和后面的章节。

> 弱：Our agent has a memory module. The history buffer records each step, and the planner reads the context store.
> 强：Our agent has a memory module that records each step. The planner reads the memory module.

摘要和引言的术语审计流程见 `narrative.md` 第 14 节（T1–T7），其中 T5 是本条在摘要上的展开。

## R2. 一个名字，一个对象

- 不重载：同一个词、缩写或符号不在不同章节表示不同的东西（例如 `state` 先指智能体状态，后指协议状态机状态；`N` 先指节点数，后指样本数）。
- 两个不同的东西名字太像（`task graph` / `task tree`）时，改一个。
- 符号层面的规则见 `notation.md` N2。

## R3. 先定义，再使用

- 缩写第一次出现时写全称。
- 专有名称（他人的方法、框架、现象名）第一次出现时加半句话说明它做什么，并给引用。
- 本文提出的名字第一次出现时说明它是什么类型的东西、由本文提出。
- 冠词就是声明和引用：第一次提到用 `a memory module`（声明），之后用 `the memory module`（引用前面声明过的那一个）。读者看到 `the X` 却找不到前面的 X，等于使用了未声明的变量。
- 摘要、正文各自是一个作用域：摘要里定义过的缩写，正文第一次使用时重新给全称。
- 不为只出现一两次的短语定义缩写或符号（删掉没用到的变量）。目标读者都认识的领域通用缩写（如 LLM）按会议惯例处理。判断使用次数要看全文，不能只看当前这一节。

> 弱：The SR module updates EM after each episode.
> 强：After each task attempt, the self-reflection module writes a lesson into the episodic memory, a log of past attempts.

## R4. 代词和指示词必须唯一解析

- 优先沿用已定义的名词，尤其在主语切换或多个对象同时出现时。所指一目了然时可以用代词。若重复全称读起来生硬，先考虑调整句式，避免为求变化而另换称呼。
- `it`、`they`、`its`、`them`：前文有两个以上可能的所指时，换成名词。
- 单独的 `this` / `these` / `that` 后面直接跟动词时（`This shows ...`），补上名词（`This latency gap shows ...`）。
- `which` 有多个可能的先行词时，写清所指。先行词唯一且从句解释关系时保留（`prose.md` P4）。`the former / the latter`、`respectively` 需要读者跨句配对时，优先写出名词。
- `the method`、`the system`、`our approach`：附近只有一个方法或系统时可用，否则写规范名。
- `the difference`、`better`、`the advantage`：先说清和谁比（见 `sentence.md` W4）。

> 弱：The planner sends a plan to the executor, and it then updates its memory.
> 强：The planner sends a plan to the executor. The executor then updates its own memory.
>
> 弱：We shorten the prompt and remove the examples. This hurts accuracy.
> 强（已确认影响来自删例子）：We shorten the prompt and remove the examples. Removing the examples hurts accuracy.

## R5. 跨载体一致

正文、图内文字、图注、表头、公式说明、算法块、附录里，同一对象用同一个名字和同一个符号。图里画的模块名，正文要能原样搜到。

## R6. 检查命名与指代

1. **建符号表**：列出全文的关键名词、缩写、符号，每项记录规范名、首次定义位置、出现过的其他叫法。长稿件或多作者稿件必做，并把表附在报告里。
2. **跑扫描脚本**：`python <skill目录>/scripts/lint_reference.py main.tex [其他.tex ...]`，按论文顺序传入文件。脚本报告缩写未定义、重复定义、定义后很少使用，以及孤立的 `This`、句首和分句里的代词；输出中的 `<math>` 代表原文公式。结果是线索，逐条人工判断。
3. **脚本查不出的部分要人读**：别名（R1）和重载（R2）只能通过读全文对照符号表发现。
4. **冷读**：从任意一节开头读，每遇到一个名词问“它在哪里声明的”。
