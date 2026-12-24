# PaperThread

*Rigorous arguments. Natural prose. Your voice.*

**[Taotao Wang](https://ttwang-szu.github.io/)** · Shenzhen University · [ttwang@szu.edu.cn](mailto:ttwang@szu.edu.cn) · [GitHub](https://github.com/ttwang-szu)

PaperThread is an academic writing skill for Codex and Claude Code. It helps you carry an argument from the first outline through peer review while preserving your voice.

[安装与更新](#install) · [四种写作模式](#modes) · [论文叙事指南](narrative/README.md) · [修订与审稿回复](#revise)

**论证紧凑，叙述舒展。** 用 AI 改论文时，一句解释为什么要做下一个实验的话，很容易因为没有提供新数据而被删掉。读者看到了两组结果，却得自己猜出两者之间的联系。PaperThread 在改写前会先判断原句承担了哪一步论证，再决定哪些地方值得精简，哪些地方还需要多解释一句。

PaperThread 适合用中文讨论、用英文写作的研究者。你可以从一份提纲开始，也可以带着已有的 LaTeX 稿件、实验记录或审稿意见，检查论文主线，核对证据，逐段润色，最后结合编译出的 PDF 调整篇幅。

## 先判断论文的主线

如果拿掉新方法，论文还剩下什么独立的科学贡献？一套方法可能是主要成果，也可能是取得发现的手段，或是发现之后推导出的设计。三种角色会导向不同的标题、摘要和贡献陈述。

**[阅读《论文的叙事主线怎么选？》](narrative/README.md)** · [四类贡献和 11 条叙事弧](narrative/README.md#map) · [分片推理案例](narrative/README.md#case) · [英文写作模板](narrative/templates.md)

## 一个改稿例子

假设一个命题的证明很简单，真正值得讨论的是两个容易被忽略的推论。作者在证明后写道

> The proof matters less than what it implies, and two implications are easy to miss.

如果压成 *Two consequences follow.*，读者知道下文有两条推论，却失去了一个重要提示：该把注意力放在证明的意义上。技能要求在删改前判断原句承担的作用。这种情况下，优先保留原句。

更多实例见 [学术论文的叙述与论证](prose.md)，包括怎样补足句间推理、怎样让实验数据回答研究问题，以及怎样判断一段话是否真的重复。

<a id="modes"></a>

## 开始使用

安装后，可以在 Codex 中输入 `$paper-writing`，或在 Claude Code 中输入 `/paper-writing`，然后说明稿件位置、要处理的范围和希望得到的结果。例如

```text
润色 Introduction 的前三段，保留我的论证顺序和作者语气。
先给修改建议和英文改写，暂时不要改 TeX。
```

每次新调用都会先确认模式。已经指定“润色”时，第一层提供 **润色** 和 **其他模式**。选“其他模式”会展开全部四项。没有指定模式时，直接展示完整菜单。客户端支持交互选项时优先使用按钮，否则可回复编号或名称。

| 模式 | 适用场景 | 示例请求 |
| --- | --- | --- |
| 1 · 起草 Draft | 把提纲、数据和研究问题组织成文 | 根据这两项发现起草摘要，解释它们如何引出系统设计。 |
| 2 · 修订 Revise | 审查主线、结构、证据，处理审稿意见 | 通读全文，找出哪些段落过早引用后文，先分析结构。 |
| 3 · 润色 Polish | 保留主线，改善英文、指代和段落衔接 | 读一下命题前后两段，补足从证明到实际意义的过渡。 |
| 4 · 定稿 Finalize | 内容稳定后检查版面和页数 | 正文从 14 页减到 13 页，优先处理重复图表，保留关键解释。 |

回复 `2+3` 可组合修订与润色。同一次任务中补充材料或继续修改时沿用已选模式。选定模式后，“只分析”“不改文件”“只改第 3 节”等范围限制依然有效。

<a id="revise"></a>

## 用 Revise 修订已有论文

在同一个修订模式下，可以只检查一个问题，也可以把主线、结构、证据和审稿意见一起处理。下面的请求可以直接改成自己的文件名和章节。

| 你遇到的问题 | 可以这样提问 | 应该得到什么 |
| --- | --- | --- |
| 读者总要跳到后文才能读懂 | “修订模式。按 main.tex 的实际顺序检查前向引用、重复论述和附录首引。先给调序方案，不改文件。” | 指出读者在哪一步缺少什么前提，区分应保留的预告、需要提前的定义和可合并的内容。 |
| 摘要和实验看起来对不上 | “把摘要、贡献列表和结论中的主要主张逐条对应到公式、表格或实验记录。检查每个百分比的分母。” | 列出直接依据、成立条件、矛盾和待查项。标明哪些只核对了文稿，哪些已用数据复算。 |
| 收到大修或拒稿意见 | “对照审稿人看到的版本与当前稿，按 R1、R2 的子问题逐项核查。哪些已经解决，哪些需要新实验？” | 区分稿内修改与对外答复，逐项给出证据、实际位置、完成判据和未决问题。 |

例如，审稿人担心“零次成功”被写成了普遍保证。修订时先看实验究竟覆盖了哪些设置，再检查摘要和结论的措辞。如果现有证据只支持“本次测试中没有观察到成功”，就把条件写清楚。若核心主张本来就是普遍保证，仍需相应证明，改写回复信无法补上证据缺口。

完整修订会联动这些检查。只有审稿意见或稿件片段时，技能会说明可核对到哪一步。没有提供原稿或实验记录的部分会标为待核实。

<a id="install"></a>

## 安装与更新

GitHub 仓库名为 `paperthread`。技能目录和调用名沿用 `paper-writing`，已有安装可以继续使用原来的命令。首次安装时，按客户端选择下面一条命令。若已有同名目录或目录链接，请先检查它指向的源目录，避免重复安装。

**Codex**

```sh
git clone https://github.com/ttwang-szu/paperthread.git "$HOME/.agents/skills/paper-writing"
```

**Claude Code**

```sh
git clone https://github.com/ttwang-szu/paperthread.git "$HOME/.claude/skills/paper-writing"
```

若两个客户端需要共享同一份规则，可以只克隆一次，再把另一个客户端的技能目录链接到这份源码。例如在 Windows 上，先按上面的 Codex 命令安装，再用 PowerShell 创建目录联接。

```powershell
$source = Join-Path $HOME '.agents/skills/paper-writing'
$target = Join-Path $HOME '.claude/skills/paper-writing'
if (-not (Test-Path -LiteralPath (Join-Path $source 'SKILL.md'))) { throw "找不到技能源码" }
if (Test-Path -LiteralPath $target) { throw "目标目录已存在，请先检查现有安装" }
New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force | Out-Null
New-Item -ItemType Junction -Path $target -Target $source
```

**更新已有安装**

在实际克隆目录运行 `git pull --ff-only`。如果使用目录联接，只需更新一份源码。若从本项目改名前的仓库地址克隆，先用 `git remote -v` 确认 `origin` 指向作者的原仓库，再执行以下命令。使用个人 fork 时请保留自己的 `origin`。

```sh
git remote set-url origin https://github.com/ttwang-szu/paperthread.git
git pull --ff-only
```

安装路径与发现机制详见 [Codex 技能文档](https://developers.openai.com/codex/skills/) 和 [Claude Code 技能文档](https://code.claude.com/docs/en/skills)。

## 两个可独立运行的检查工具

在仓库根目录执行以下命令，把示例文件名换成自己的路径。脚本只输出候选问题，不改动手稿。

### 检查 LaTeX 中的指代与缩写

```sh
python scripts/lint_reference.py main.tex sections/intro.tex sections/method.tex
```

仅需 Python 3 标准库。按论文顺序列出文件，脚本不会自动展开 `\input`。报告包含缩写先用后定义、可能指向不清的代词等线索。判断时要结合上下文，尤其注意同一对象是否被换了称呼。

### 检查 PDF 中的段末短行

```sh
python -m pip install PyMuPDF
python scripts/find_short_last_lines.py main.pdf --max-words 2 --max-ratio 0.3
```

脚本根据最后一行的词数、相对栏宽和上一行的长度筛选候选位置，输出页码与邻近文字。表格、算法和参考文献可能误报。为收回一行而删掉关键限定或论证过渡时，应保留原句，另找节省空间的办法。

## 规则索引

| 文件 | 适合在什么情况下阅读 |
| --- | --- |
| [SKILL.md](SKILL.md) | 查看调用方式、模式选择和整体工作流程 |
| [prose.md](prose.md) | 判断如何推进论证、保留作者语气和调整叙述节奏 |
| [narrative.md](narrative.md) | 供 AI 判断核心贡献、选择叙事弧并核对全文主线 |
| [emphasis.md](emphasis.md) | 权衡主要贡献、证据和局限的位置 |
| [revision/structure.md](revision/structure.md) | 按读者实际阅读顺序核对章节依赖、交叉引用与附录 |
| [revision/evidence.md](revision/evidence.md) | 追踪主张、论证、数据和适用条件 |
| [revision/reviewers.md](revision/reviewers.md) | 处理 rebuttal、大修和拒稿重投，逐项核对回应 |
| [reference.md](reference.md) | 核对术语、缩写、代词和跨章节指代 |
| [sentence.md](sentence.md) | 检查英文句式、用词与搭配 |
| [style.md](style.md) | 把图表自然引入论述，判断段落分合 |
| [notation.md](notation.md) | 统一数学符号、公式排版和编号 |
| [final_pass.md](final_pass.md) | 安排压页顺序，复核版面与可读性 |

PaperThread 可以独立处理论文写作、图注和正文中的图表引用。绘图由单独的 `paper-figures` 技能处理，本仓库不包含该技能。

## 致谢与版权

[句子与用词规范](sentence.md) 参考了 Soung Chang Liew 的 *Log of Comments on Writing*（2021），其中的例句经过改写。

© 2026 Taotao Wang. 本声明仅适用于 PaperThread 的原创部分。
