# English narrative examples and templates

[Selection guide](../narrative.md) · [中文阅读指南](README.md)

Use these examples **after** selecting the main contribution. Numbers refer to the corresponding entries in the selection guide. Sentence labels show one possible order. Omit unsupported steps, including hypothetical interventions, deployment, claims of tightness or a proposed mitigation. Treat the worked cases as illustrations of argument structure, never as evidence for another manuscript.

## Crosswalk for the six questions

Use the rows as examples of what might fill each role. The evidence column describes possible support. Omit any element the paper does not establish.

| Arc | Stakes | Gap | Contribution | Justification | Evidence | Implication |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 Assumption | Promised property | Unexamined premise | Failure condition | Why the premise fails | Counterexample or measured impact | Scope of protection |
| 3.2 Belief | Empirical expectation | Missing observations | Finding | Measurement validity | Population and contrast | Revised understanding |
| 4.1 Puzzle | Unexplained observation | Rival accounts | Mechanism | Distinguishing prediction | Test, derivation or intervention | What the account explains |
| 4.2 Question | Desired properties | Unknown limits | Bound | Key obstruction | Proof and, if available, construction | What remains possible |
| 5.1 PMM | Capability | Bottleneck | Method | Operation targets the cause | Analysis or comparison | Where it helps |
| 5.2 DPA | Decision | Proxy mismatch | Criterion | Link to target | Ranking or boundary case | When the decision changes |
| 5.3 Tension | Joint requirements | Cost of satisfying both | System | Design insight | End-to-end trade-off | Deployment conditions |
| 5.4 Claim | Capability of interest | Hidden distinction | Instrument | Construct validity | Discriminating cases | What can now be measured |
| 6.1 Fragmentation | Family of results | Disconnected accounts | Shared view | Explicit mapping | Equivalence or new deduction | Generalization |
| 6.2 Claim | Prior conclusion | Evidence in doubt | Reassessment | Controlled comparison | Persistent or changed effect | Corrected scope |
| 6.3 Landscape | Fragmented literature | No basis for comparison | Taxonomy | Coverage and axes | Pattern across studies | Research questions |

<a id="arc-3-1"></a>

## 3.1 Assumption–Violation–Consequence (attack or vulnerability)

[中文提纲](README.md#arc-3-1)

**Use when** the contribution is showing that a system does not provide a
property it is believed to provide.

```text
Security property
    -> Trust assumption it rests on
    -> Adversary capability that breaks the assumption
    -> Concrete attack
    -> Measured impact and cost
    -> Root cause and mitigation
```

**Template.**

> **[System]** is designed to guarantee **[security property]**, which rests on
> the assumption that **[trust assumption]**. We show that this assumption fails
> when **[adversary capability or condition]**. We present **[attack]**, which
> **[core attack operation]** to **[violate the property]**. The attack requires
> only **[low cost or weak capability]** and **[affects scope: deployments,
> users, value at risk]**. We demonstrate it on **[real or realistic target]**,
> achieving **[success rate or impact]**. The root cause is **[design-level
> cause]**; we propose **[mitigation]**, which **[restores the property]** at
> **[overhead]**.

**Key point.** The headline is the broken assumption and its consequence. A supported mitigation may follow from the root cause. Writing an attack paper as PMM ("we propose a defense") buries
the actual finding.

### Worked example · An attack paper (Assumption--Violation--Consequence)

```text
"only the owner can trigger a password reset"
    -> assumption: the reset link is bound to the requesting session
    -> violation: the link is bound only to the e-mail address
    -> attack: an attacker-triggered reset races the owner's session
    -> measured on N deployed services, k vulnerable
    -> root cause and a session-binding fix
```

What differs: the headline is the broken assumption; the defense is the
landing point, not the opening.

<a id="arc-3-2"></a>

## 3.2 Belief–Measurement–Revision (empirical or measurement study)

[中文提纲](README.md#arc-3-2)

**Use when** the contribution is a fact about the world established by data.

```text
Practice guided by a belief
    -> Belief untested or tested only in narrow settings
    -> Measurement design
    -> Finding that contradicts or refines the belief
    -> Implication for practice
```

**Template.**

> **[Design or policy decisions]** in **[domain]** commonly assume that
> **[belief]**. This assumption has not been tested **[at scale / in realistic
> settings / over time]**. We conduct **[measurement: scale, duration, data
> source]**. We find that **[headline finding]**, contrary to **[belief]**:
> **[one quantitative contrast]**. We further show that **[secondary finding
> that explains or localizes the first]**. These results suggest that **[revised
> practice]**.

**Key point.** When the finding leads, explain the measurement well enough to assess validity. If the instrument is itself the main advance, compare 5.4.

### Worked example · A measurement paper (Belief--Measurement--Revision)

```text
"most model updates are small, so incremental deployment is cheap"
    -> belief never measured on production traffic
    -> measurement: 12 months of update logs from M services
    -> finding: a few rare updates dominate total cost
    -> implication: plan capacity for the tail, not the median
```

What differs: the method is the justification slot; the finding is the
contribution, and the closing sentence revises a practice.

<a id="arc-4-1"></a>

## 4.1 Puzzle–Hypothesis–Explanation (explanatory or mechanistic study)

[中文提纲](README.md#arc-4-1)

**Use when** the contribution is an explanation of an observed phenomenon.

```text
Observed phenomenon
    -> Why existing accounts are insufficient
    -> Competing hypotheses
    -> Identified mechanism
    -> Interventions isolating the mechanism
    -> New prediction confirmed
```

**Template.**

> **[Phenomenon]** is widely observed in **[setting]**, yet **[existing
> explanations]** cannot account for **[specific aspect]**. We show that
> **[mechanism]** is responsible. Controlled interventions that **[manipulate
> the mechanism]** **[produce or eliminate]** the phenomenon, whereas
> **[competing explanation]** does not. The mechanism further predicts
> **[new, non-obvious consequence]**, which we confirm in **[setting]**. This
> account implies that **[how to exploit, avoid, or design around it]**.

**Key point.** The strongest evidence is a confirmed prediction that the
explanation made in advance, not merely a fit to the original observation.

<a id="arc-4-2"></a>

## 4.2 Question–Barrier–Characterization (theoretical limit)

[中文提纲](README.md#arc-4-2)

**Use when** the contribution is a bound, impossibility result, or exact
characterization of what is achievable.

```text
Desired combination of properties
    -> Unknown whether achievable
    -> Impossibility or lower bound
    -> Exact characterization of the achievable region
    -> Matching construction or comparison with existing schemes
    -> Where designs should aim
```

**Template.**

> **[Applications]** require **[property A]** together with **[property B]**.
> Whether both are simultaneously achievable has remained open. We prove that
> no **[class of schemes]** can achieve **[A]** and **[B]** beyond **[bound]**.
> We show that the bound is tight by constructing **[scheme]** that attains it.
> Measured against this bound, **[existing schemes]** **[are optimal / leave a
> gap of X]**. These results identify **[where future designs should aim or
> which assumption must be relaxed]**.

**Key point.** A negative theorem is a positive contribution. Phrase it as a
characterization of the achievable region, not as a failure.

<a id="arc-5-1"></a>

## 5.1 Problem–Mechanism–Method (PMM)

[中文提纲](README.md#arc-5-1)

### When to use it

Use the **Problem--Mechanism--Method** arc when the paper proposes a new
algorithm, architecture, objective, training procedure, or optimization method.

The central question is:

> What bottleneck limits existing methods, why does it arise, and what design
> directly removes it?

### Three macro stages

#### Problem

State the desired capability and the concrete bottleneck.

#### Mechanism

Explain why the bottleneck arises. Common mechanisms include:

- objective mismatch;
- granularity mismatch;
- information bottleneck;
- computational bottleneck;
- assumption mismatch;
- representation bottleneck;
- optimization bottleneck.

#### Method

Introduce a design whose core operation directly addresses that mechanism.

### Expanded narrative

```text
Operational problem
    -> Existing bottleneck
    -> Why the bottleneck occurs
    -> Design requirement
    -> Proposed method and mechanism
    -> Theoretical or structural justification
    -> Empirical improvement
    -> Scope and practical implication
```

### Sentence-level template

#### Sentence 1: Task and constraint

> **[Task]** requires **[desired capability]** under **[practical constraint]**.

#### Sentence 2: Existing bottleneck

> Existing methods typically **[current approach]**, but their effectiveness is
> limited by **[specific bottleneck]**.

#### Sentence 3: Underlying mechanism

> This limitation arises because **[mechanism]**, causing **[concrete failure]**.

#### Sentence 4: Proposed method

> To address it, we introduce **[Method X]**, which replaces or augments
> **[old mechanism]** with **[core new mechanism]**.

Useful contrast:

> Instead of **[old operation]**, Method X **[new operation]**, allowing it to
> **[desired effect]**.

#### Sentence 5: Why it works

Theoretical form:

> We show that **[method property]** guarantees, bounds, or preserves
> **[desired property]** under **[conditions]**.

Mechanistic form:

> By **[mechanism]**, the method prevents, reduces, or enables **[specific
> effect]**.

Structural form:

> The design separates **[two previously entangled components]**, enabling
> **[capability]** without **[cost or failure]**.

#### Sentences 6--7: Evidence

> Across **[benchmarks/settings]**, Method X improves **[primary metric]** by
> **[result]** over **[strong baselines]**, while reducing **[identified
> cost/failure]** by **[result]**.

> Ablations or controlled analyses confirm that **[core component]**, rather
> than **[incidental factor]**, accounts for the gain.

#### Final sentence: Scope and payoff

Generally useful method:

> These results make **[previously difficult capability]** practical under
> **[constraint]**.

Conditional method:

> Method X is most beneficial when **[condition]**, while the simpler baseline
> remains preferable when **[condition]**.

Method with a tradeoff:

> The method improves **[benefit]** at the cost of **[computation, memory, or
> data]**, making it suitable for **[target use case]**.

### Full fill-in-the-blank template

> **[Task]** requires **[desired capability]** under **[practical constraint]**.
> Existing methods typically **[current approach]**, but they are limited by
> **[specific bottleneck]**. This limitation arises because **[underlying
> mechanism or mismatch]**, causing **[concrete failure]**. To address it, we
> introduce **[Method X]**, which replaces or augments **[old mechanism]** with
> **[core new mechanism]**. By **[technical explanation]**, Method X
> **[desired property or theoretical guarantee]** while **[avoiding cost or
> failure]**. Across **[benchmarks/settings]**, it improves **[primary outcome]**
> by **[result]** over **[baselines]** and reduces **[bottleneck-related metric]**
> by **[result]**. Further **[ablation/analysis]** confirms that **[claimed
> mechanism]** drives the improvement. These results establish **[practical
> implication]**, particularly when **[applicable regime]**.

<a id="arc-5-2"></a>

## 5.2 Decision–Proxy–Alignment (DPA)

[中文提纲](README.md#arc-5-2)

### When to use it

Use the **Decision--Proxy--Alignment** arc when the paper argues that existing
decisions are based on a proxy that is not aligned with the quantity that truly
governs the outcome.

It is especially suitable for papers proposing:

- a new metric or estimand;
- a diagnostic or certificate;
- a calibration rule;
- a decision criterion or boundary;
- a framework that determines when an existing method is reliable;
- a conditional policy rather than a universally superior algorithm.

### Three macro stages

#### Decision

State the concrete operational decision and its true target:

> What must be selected, calibrated, ranked, or controlled?

#### Proxy

Identify what conventional methods use as a surrogate:

> What does the proxy actually measure, and what target does it fail to
> represent?

#### Alignment

Introduce a construct that reconnects the observable quantity to the true
decision target:

> How does the proposed metric, framework, or criterion restore alignment, and
> what decision does it enable?

### Expanded narrative

```text
Decision target
    -> Conventional proxy
    -> Proxy--target mismatch
    -> Concrete decision failure
    -> Target-aligned construct
    -> Theoretical relationship
    -> Empirical validation
    -> Decision payoff or rule
```

### Sentence-level template

#### Sentence 1: Operational decision

> **[Desired outcome]** in **[system]** depends on **[governing mechanism]**, so
> **[decision variable]** must be chosen under **[budget, risk, or resource
> constraint]**.

Alternative:

> In **[setting]**, a learner or operator must **[make a concrete decision]**
> under **[constraint]**.

#### Sentence 2: Conventional proxy

> Conventional **[selection/calibration/evaluation]** relies on **[proxy]**,
> which measures **[what the proxy captures]** rather than **[the target that
> governs the decision]**.

Alternative:

> A common approach uses **[proxy]** to choose **[decision]**, implicitly
> treating **[proxy quantity]** as a surrogate for **[true target]**.

#### Sentence 3: Decision failure

> We challenge this assumption, showing that **[mismatch mechanism]** can make
> **[apparently accurate proxy]** produce **[wrong decision]**.

Stronger theoretical form:

> We prove that **[proxy]** can **[reverse rankings / violate a risk budget /
> select an inferior set / miscalibrate a control variable]**, while
> characterizing the regime in which it remains reliable.

#### Sentence 4: Target-aligned construct

> To address this mismatch, we introduce **[new metric/framework/criterion]**,
> which **[operational definition]** and thereby aligns **[observable quantity]**
> with **[true decision target]**.

Useful contrast:

> Instead of **[what the old proxy measures]**, it **[what the new construct
> measures]**---directly capturing **[target mechanism]**.

#### Sentence 5: Theoretical relationship

> Analytically, **[new construct]** **[determines/decomposes/bounds]**
> **[target outcome]** under **[assumptions]**, yielding **[exact criterion,
> guarantee, or decision boundary]**.

Two-level form:

> Under **[simple setting]**, **[exact result]**; under **[general setting]**,
> **[distributional or boundary result]**, showing that **[implication]**.

#### Sentence 6: Controlled evidence

> Across **[controlled settings]**, **[diagnostic or mechanism]** identifies
> **[regimes or transition]**: **[one key quantitative contrast]**.

#### Sentence 7: Realistic or held-out evidence

> On **[realistic or held-out setting]**, **[result]**, indicating that
> **[limiting factor or practical implication]**.

Negative-result form:

> We could not resolve a gain from **[complex intervention]** under **[conditions]**.
> **[Independent comparison]** suggests that **[input quality]** limits the gain.

#### Final sentence: Decision payoff

For a generally superior construct:

> Calibrating or optimizing with **[new construct]** therefore yields
> **[practical payoff]** over **[baseline]**.

For a conditional decision framework:

> These results support **[simple/default policy]** when **[condition]**, while
> **[more complex intervention]** is warranted when **[boundary condition]**.

### Full fill-in-the-blank template

> **[Desired outcome]** in **[system]** depends on **[governing mechanism]**, so
> **[decision]** must be made under **[budget or risk constraint]**. Conventional
> **[practice]** relies on **[proxy]**, which captures **[proxy target]** rather
> than **[true decision target]**. We challenge this practice, showing that
> **[mismatch mechanism]** can cause **[specific decision failure]**, while
> characterizing when the proxy remains reliable. To address this mismatch, we
> introduce **[new construct]**, which **[operational explanation of its
> alignment with the target]**. Analytically, **[construct]**
> **[determines/decomposes/bounds]** **[target]**, yielding **[exact condition or
> decision boundary]**. Across **[controlled experiments]**, **[key mechanism
> result and contrast]**. On **[realistic or held-out setting]**, **[practical
> result]**, indicating that **[limiting factor or operational implication]**.
> Thus, **[default decision]** is appropriate when **[condition]**, whereas
> **[alternative decision]** is warranted when **[boundary condition]**.

### Choosing between a criterion and a method

| Question | Decision--Proxy--Alignment | Problem--Mechanism--Method |
|---|---|---|
| Central issue | Is the current decision based on the wrong proxy? | What bottleneck limits the current method? |
| Typical contribution | Metric, criterion, diagnostic, framework, calibration rule | Algorithm, architecture, objective, optimizer |
| Role of theory | Establish alignment or characterize a decision boundary | Explain or guarantee why the method works |
| Experimental focus | Regimes, reversals, failure boundaries, calibration | Performance, mechanism, ablation, cost |
| Typical conclusion | When should each policy be used? | What does the method improve, and where? |

The two arcs can be combined when a paper both diagnoses a proxy mismatch and
introduces a new method:

```text
Decision target
    -> Existing proxy
    -> Mismatch mechanism
    -> New method
    -> Restored alignment
    -> Decision payoff
```

The combined structure should still have one primary narrative. Avoid presenting
the metric, theorem, diagnostic, algorithm, and benchmark results as unrelated
contributions of equal weight.

### Comparing two decisions

Both examples are DPA papers from different fields. Read them for the shared
pattern rather than the domain details: in each, the field's standard
statistic (node-level delay; singleton value) is a proxy for a target that
actually governs the decision (uninformed mining power; post-update batch
utility); the paper names the mismatch, builds a construct aligned with the
target, proves how the construct relates to the target, and ends with a
decision rule rather than a claim of universal superiority.

### Worked example · Safe-rate calibration in blockchain networks

#### Decision

Calibrate a safe block rate under a race-risk budget.

#### Proxy

Conventional rules use mean delay or node-reach-time quantiles. These statistics
measure propagation to ordinary nodes, whereas races are governed by the mining
power that remains uninformed.

#### Failure

Under heterogeneous mining-power placement, node-level delay statistics can
miscalibrate the block rate and even reverse the safety ranking of two overlays.

#### Alignment

Mining-power-weighted propagation exposure integrates uninformed mining power
over time and therefore directly represents competing-block risk.

#### Theory

Exposure determines exact no-race probability under deterministic propagation;
under random propagation, the probability is the Laplace functional of realized
exposure and depends on its full distribution.

#### Evidence and payoff

Exposure predicts race and stale rates more accurately and yields higher safe
throughput when used for risk-budget calibration.

Condensed arc:

```text
safe-rate calibration
    -> node-level delay proxy
    -> mining-power mismatch
    -> propagation exposure
    -> exact race-risk relationship
    -> higher safe throughput
```

### Worked example · Batch selection in active preference learning

#### Decision

Select a useful batch of preference comparisons under a limited annotation
budget.

#### Proxy

Pointwise acquisition ranks candidates by singleton value and implicitly uses
that value as a proxy for post-update batch utility.

#### Failure

All acquired labels act through a shared update. Redundancy, cancellation, and
nonlinear evaluation can therefore make an accurate singleton ranking select a
poor batch.

#### Alignment

The joint-batch actionability framework separates candidate ranking from
post-update set-level evaluation.

#### Theory

Joint utility decomposes into average singleton value and a set-dependent Jensen
rebate. The decomposition yields a ranking-preservation criterion and motivates
a pre-acquisition cancellation diagnostic.

#### Evidence and decision rule

Controlled experiments reveal additive-, intermediate-, and
interaction-dominated regimes. BERT-based experiments further show that
estimated-\(q\) precision can be the limiting gate. Pointwise ranking is a sound
default under low cancellation and precise inputs; joint optimization is best
reserved for high-cancellation regimes.

Condensed arc:

```text
useful batch selection
    -> singleton-value proxy
    -> pointwise-to-set mismatch
    -> joint-batch actionability
    -> decomposition and diagnostic
    -> conditional policy rule
```

<a id="arc-5-3"></a>

## 5.3 Tension–Insight–Realization (systems)

[中文提纲](README.md#arc-5-3)

**Use when** the contribution is a working system whose value comes from
reconciling requirements that appear to conflict. This differs from PMM:
the problem is a trade-off between requirements, not a single bottleneck.

```text
Requirements in tension
    -> Prior systems sacrifice one side
    -> Key insight that dissolves the tension
    -> Design and implementation
    -> End-to-end evaluation
    -> Deployment implication
```

**Template.**

> **[Application]** needs both **[requirement A]** and **[requirement B]**, but
> existing systems **[achieve A at the cost of B, or vice versa]**. Our key
> insight is that **[observation that makes the trade-off unnecessary]**. Based
> on this insight, we build **[system]**, which **[core design]**. On **[workload
> or deployment]**, it achieves **[A-metric]** comparable to **[A-optimized
> baseline]** while improving **[B-metric]** by **[result]**. **[System]** is
> **[deployed / open-sourced / compatible with existing infrastructure]**.

**Key point.** Name the insight in one sentence. A list of engineering
components without a single insight reads as an implementation report.

<a id="arc-5-4"></a>

## 5.4 Claim–Blindspot–Instrument (benchmark or dataset)

[中文提纲](README.md#arc-5-4)

**Use when** the contribution is an evaluation instrument.

```text
Claimed progress on a capability
    -> Existing evaluation cannot separate real from apparent progress
    -> New instrument
    -> Validity of the instrument
    -> Hidden differences revealed
    -> How evaluation should change
```

**Template.**

> Progress on **[capability]** is measured by **[existing benchmarks]**, which
> **[saturate / leak / test only X]**, so **[real and apparent progress cannot be
> separated]**. We introduce **[benchmark]**, which **[design property that
> closes the blind spot]**. **[Validation: human agreement, contamination
> control, construct validity]**. Evaluating **[N systems]**, we find that
> **[headline finding hidden by prior evaluation]**. We recommend **[evaluation
> practice]**.

**Key point.** Show what the instrument makes measurable and what supports its validity. If the finding is primary, see 3.2.

<a id="arc-6-1"></a>

## 6.1 Fragmentation–Lens–Unification (unifying view)

[中文提纲](README.md#arc-6-1)

**Use when** the contribution is a perspective under which several known
methods become instances of one structure.

```text
Family of seemingly unrelated methods
    -> Ad hoc treatments; no shared explanation
    -> Unifying lens
    -> Formal equivalences
    -> New results that fall out of the lens
    -> Guidance for future design
```

**Template.**

> **[Methods A, B, C]** are developed separately for **[problem]**, each with
> its own **[justification or analysis]**. We show that they are all instances
> of **[unifying structure]**, differing only in **[parameter or choice]**.
> This view explains **[previously unexplained observation]** and yields
> **[new method, bound, or variant]** as a direct consequence, which **[result]**.
> The lens suggests that **[design guidance]**.

**Key point.** A unification earns its place through what it newly predicts or
produces. Explain how the shared view changes an interpretation or supports a deduction.

<a id="arc-6-2"></a>

## 6.2 Claim–Re-examination–Correction (reproduction or negative result)

[中文提纲](README.md#arc-6-2)

**Use when** the contribution is showing that an accepted conclusion does not
hold, or holds only under narrower conditions.

```text
Accepted claim guiding practice
    -> Flaw or confound in the original evidence
    -> Controlled re-examination
    -> Effect vanishes, shrinks, or reverses
    -> Corrected conclusion
```

**Template.**

> **[Claim]** has motivated **[practice or follow-up work]**. We identify
> **[confound or methodological flaw]** in the evidence supporting it. Under
> **[controlled protocol]** that removes this confound, **[effect]**
> **[vanishes / shrinks from X to Y / reverses]** across **[settings]**. The
> original gain is instead explained by **[actual cause]**. Practitioners
> should therefore **[corrected practice]**.

**Key point.** End with the corrected conclusion, not with the refutation.
The reader needs to know what is true, not only what is false.

<a id="arc-6-3"></a>

## 6.3 Landscape–Taxonomy–Gaps (systematization or survey)

[中文提纲](README.md#arc-6-3)

**Use when** the contribution is a structured map of a field.

```text
Fragmented field
    -> No shared structure for comparing approaches
    -> Systematization criteria
    -> Taxonomy
    -> Gaps and shared hidden assumptions
    -> Research agenda
```

**Template.**

> Work on **[topic]** spans **[communities]** with **[incompatible terminology
> or threat models]**, making approaches difficult to compare. We systematize
> **[N works]** along **[dimensions]**. This reveals that **[shared hidden
> assumption]** and that **[region of design space]** remains unexplored. We
> identify **[open problems]** and propose **[research agenda]**.

**Key point.** A taxonomy is justified by what it reveals. The strongest SoK
abstracts lead with a non-obvious finding exposed by the systematization.

### Worked example · A systematization (Landscape--Taxonomy--Gaps)

```text
"systems in area X are hard to compare"
    -> each community uses its own threat model and terminology
    -> systematization of N systems along explicit criteria
    -> finding: most systems rely on a trusted setup that none of
       their evaluations tests
    -> research agenda targeting that gap
```

What differs: the taxonomy is justified by the non-obvious finding it
exposes, which should lead the abstract.
