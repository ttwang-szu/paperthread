# Problem-Oriented Abstract Narrative Templates

This note distills a general closed-loop frame for writing problem-oriented
research-paper abstracts (Section 1), together with several narrative arcs that
instantiate it for different kinds of contribution. Two arcs are developed in
detail because they are frequent:

1. **Decision--Proxy--Alignment (DPA)** for papers that introduce a metric,
   criterion, diagnostic, calibration rule, or decision framework.
2. **Problem--Mechanism--Method (PMM)** for papers that introduce a new
   algorithm, architecture, objective, or optimization method.

Section 5 adds further arcs for papers whose contribution is not a constructed
artifact: attacks, measurements, explanations, theoretical bounds, systems,
unifying views, benchmarks, corrections, and systematizations. Section 6
explains how to derive a new arc when none of these fits.

**The general loop is primary; the arcs are instances.** The list of arcs is
not exhaustive, and a paper should never be forced into an arc whose slots it
cannot fill honestly.

These names are writing aids rather than established terms from the literature.
Their common principle is that a paper's contribution should appear as the
necessary answer to a clearly diagnosed problem, rather than as the starting
point of the abstract.

## 1. General Principle

A problem-oriented abstract should answer the following questions in order:

1. What real decision or capability matters?
2. What prevents existing approaches from achieving it reliably?
3. Why does that limitation arise?
4. What does the paper introduce to address the limitation?
5. Why should the proposed contribution work?
6. What evidence shows that it works?
7. What should a reader do differently as a result?

The abstract should form a closed loop:

```text
operational goal
    -> diagnosed limitation
    -> targeted contribution
    -> theoretical or mechanistic justification
    -> empirical evidence
    -> operational implication
```

The contribution is therefore not the narrative starting point. It is the
answer derived from the problem diagnosis.

This loop is general. Its six slots are abstract roles, and their concrete
content depends on what kind of contribution the paper makes:

| Slot | General role | Examples of what fills it |
|---|---|---|
| Operational goal | What the reader cares about | A decision, a capability, a security property, a design practice, an understanding, an achievable trade-off |
| Diagnosed limitation | Where expectation and reality diverge | A misaligned proxy, a bottleneck, a broken trust assumption, an untested belief, an unexplained phenomenon, an unknown limit |
| Targeted contribution | What the paper delivers | A metric, a method, an attack, a measurement, a mechanism, a bound, a system, a lens, a benchmark, a correction, a taxonomy |
| Justification | Why the contribution is valid | A theorem, a mechanistic argument, a root-cause analysis, a methodology check, controlled interventions, a proof |
| Empirical evidence | What shows it holds | Benchmarks, real-world exploits, large-scale data, verified predictions, constructions meeting a bound |
| Operational implication | What the reader should now do differently | A decision rule, a design lesson, a mitigation, a revised practice, an evaluation protocol, a research agenda |

A narrative arc is a recurring way of filling these slots. Choose the arc after
identifying the contribution type and the gap, not before.

---

## 2. Decision--Proxy--Alignment Arc

### 2.1 When to use it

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

### 2.2 Three macro stages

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

### 2.3 Expanded narrative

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

### 2.4 Sentence-level template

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

> We find no resolved gain from **[complex intervention]**, indicating that
> **[upstream estimation or input quality]**, rather than **[optimization
> component]**, is the limiting factor.

#### Final sentence: Decision payoff

For a generally superior construct:

> Calibrating or optimizing with **[new construct]** therefore yields
> **[practical payoff]** over **[baseline]**.

For a conditional decision framework:

> These results support **[simple/default policy]** when **[condition]**, while
> **[more complex intervention]** is warranted when **[boundary condition]**.

### 2.5 Full fill-in-the-blank template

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

---

## 3. Problem--Mechanism--Method Arc

### 3.1 When to use it

Use the **Problem--Mechanism--Method** arc when the paper proposes a new
algorithm, architecture, objective, training procedure, or optimization method.

The central question is:

> What bottleneck limits existing methods, why does it arise, and what design
> directly removes it?

### 3.2 Three macro stages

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

### 3.3 Expanded narrative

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

### 3.4 Sentence-level template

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

### 3.5 Full fill-in-the-blank template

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

---

## 4. Choosing Between DPA and PMM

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

If the paper's contribution is not a constructed metric or method, neither arc
may fit. Do not force it; see Sections 5 and 6.

---

## 5. Beyond DPA and PMM: Other Narrative Arcs

DPA and PMM share a hidden premise: the contribution is a **constructed
artifact** (a metric or a method) that repairs a diagnosed problem. Many papers
contribute something else: a fact, an explanation, a bound, a critique, a lens,
an instrument, or a map. Forcing such a paper into DPA or PMM typically produces
"we propose X" where X is not the real contribution.

The arcs below are further instances of the general loop in Section 1. They
are common, not exhaustive.

### 5.1 Slot mapping at a glance

| Arc | Operational goal | Diagnosed limitation | Contribution | Justification | Evidence | Implication |
|---|---|---|---|---|---|---|
| DPA | Decision under a constraint | Proxy misaligned with target | Target-aligned construct | Alignment theorem or decision boundary | Regimes; held-out result | Calibrated decision rule |
| PMM | Capability under a constraint | Bottleneck and its mechanism | Method | Why the design removes the mechanism | Gains; ablation | Where the method is practical |
| Assumption--Violation--Consequence | Security property a system promises | Hidden or unstated trust assumption | Attack | Root cause: why the assumption fails | Real exploit; cost; impact | Mitigation; design lesson |
| Belief--Measurement--Revision | Practice guided by a belief | Belief never tested at scale | Measurement and finding | Methodology validity | Headline numbers | Revised practice |
| Puzzle--Hypothesis--Explanation | Understanding a phenomenon | Existing accounts fail to explain it | Mechanism | Controlled interventions isolating it | Verified new prediction | How to exploit or avoid it |
| Question--Barrier--Characterization | Desired combination of properties | Unknown whether achievable | Bound or impossibility | Proof; tightness | Constructions at the bound; gap of existing schemes | Where designs should aim |
| Tension--Insight--Realization | Requirements in tension | Prior systems sacrifice one side | Insight and system design | Why the insight dissolves the tension | End-to-end evaluation | Deployability |
| Fragmentation--Lens--Unification | Understanding a family of methods | Ad hoc, disconnected treatments | Unifying lens | Formal equivalence | New results that fall out | Guidance for future design |
| Claim--Blindspot--Instrument | Measuring progress on a capability | Evaluation cannot separate real from apparent progress | Benchmark or dataset | Instrument validity | Hidden differences revealed | How to evaluate |
| Claim--Re-examination--Correction | A claim that guides practice | Flaw or confound in the original evidence | Re-examination | Controlled design | Effect vanishes or reverses | Corrected conclusion |
| Landscape--Taxonomy--Gaps | Navigating a fragmented field | No shared structure | Systematization | Classification criteria | Gaps and shared hidden assumptions | Research agenda |

### 5.2 Assumption--Violation--Consequence (attack or vulnerability)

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

**Key point.** The headline is the broken assumption and its consequence. The
defense is the landing point of the root-cause analysis, not the opening
contribution. Writing an attack paper as PMM ("we propose a defense") buries
the actual finding.

### 5.3 Belief--Measurement--Revision (empirical or measurement study)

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

**Key point.** The methodology is the justification slot, not the contribution.
Spend words on what was found, and only enough on method to establish
validity.

### 5.4 Puzzle--Hypothesis--Explanation (explanatory or mechanistic study)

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

### 5.5 Question--Barrier--Characterization (theoretical limit)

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

### 5.6 Tension--Insight--Realization (systems)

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

### 5.7 Fragmentation--Lens--Unification (unifying view)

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
produces. Without the "new results that fall out" slot, it reads as
re-labeling.

### 5.8 Claim--Blindspot--Instrument (benchmark or dataset)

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

**Key point.** The benchmark is the means; the finding it reveals is the
headline. An abstract that only describes the dataset's size and composition
has no diagnosed gap.

### 5.9 Claim--Re-examination--Correction (reproduction or negative result)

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

### 5.10 Landscape--Taxonomy--Gaps (systematization or survey)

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

### 5.11 Hybrid arcs

Real papers often chain two arcs. Choose one as the spine and let the other
supply a later slot:

| Spine | Supporting arc | Shape |
|---|---|---|
| Assumption--Violation--Consequence | PMM | Attack -> root cause -> defense derived from the root cause |
| Puzzle--Hypothesis--Explanation | PMM | Phenomenon -> mechanism -> method that exploits the mechanism |
| Belief--Measurement--Revision | DPA | Measurement reveals that a practical proxy is misaligned -> aligned construct |
| Question--Barrier--Characterization | Tension--Insight--Realization | Bound -> system that attains it in practice |
| Claim--Blindspot--Instrument | Belief--Measurement--Revision | Benchmark -> finding that revises belief about progress |

The spine determines the first and last sentences. The supporting arc should
occupy at most two sentences in the middle.

---

## 6. Deriving an Arc When None Fits

The arcs above are recurring patterns, not a closed list. When a paper does not
fit any of them comfortably, derive its arc directly from the general loop.

### 6.1 Procedure

1. **Name the contribution type in one noun.** What does the reader take away:
   a tool, a fact, an explanation, a bound, a critique, a system, a lens, an
   instrument, a correction, a map, or something else?
2. **Locate the gap.** Where do expectation and reality diverge: in a decision,
   a capability, an assumption, a belief, an explanation, a limit of
   possibility, an evaluation, prior evidence, or an overview of the field?
3. **Fill the six slots in the vocabulary of that gap.** Each slot should use
   words native to the contribution type, not words borrowed from DPA or PMM.
4. **Check closure.** The final sentence must answer the first.
5. **Name the arc only if it recurs.** A one-off arc does not need a name.

### 6.2 Signs that a paper is being forced into the wrong arc

- "We propose" introduces something the paper does not actually propose, such
  as a measurement methodology presented as a method.
- A "proxy" is invented that no practitioner actually uses, only so that DPA
  has something to criticize.
- A "bottleneck" is named for a paper whose real finding is a broken
  assumption, an unexplained phenomenon, or an impossibility.
- An ablation-style evidence sentence is written for a paper with nothing to
  ablate.
- One slot can be filled only with vague filler, such as "and improves
  efficiency".
- The most interesting result of the paper appears in the middle of the
  abstract, or not at all, because the arc has no slot for it.

When these signs appear, return to Step 1 of Section 6.1 rather than rephrasing
sentences within the current arc.

---

## 7. Worked Mappings: Two DPA Papers

Both examples are DPA papers from different fields. Read them for the shared
pattern rather than the domain details: in each, the field's standard
statistic (node-level delay; singleton value) is a proxy for a target that
actually governs the decision (uninformed mining power; post-update batch
utility); the paper names the mismatch, builds a construct aligned with the
target, proves how the construct relates to the target, and ends with a
decision rule rather than a claim of universal superiority.

### 7.1 Safe-rate calibration in blockchain networks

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

### 7.2 Batch selection in active preference learning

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

---

## 8. Condensed Mappings for Other Arcs

The cases below are illustrative sketches, not real papers. Each shows how the
six slots of Section 1 are filled when the contribution is not a constructed
metric or method, and what differs from DPA.

### 8.1 An attack paper (Assumption--Violation--Consequence)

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

### 8.2 A measurement paper (Belief--Measurement--Revision)

```text
"most model updates are small, so incremental deployment is cheap"
    -> belief never measured on production traffic
    -> measurement: 12 months of update logs from M services
    -> finding: a few rare updates dominate total cost
    -> implication: plan capacity for the tail, not the median
```

What differs: the method is the justification slot; the finding is the
contribution, and the closing sentence revises a practice.

### 8.3 A systematization (Landscape--Taxonomy--Gaps)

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

---

## 9. Information-Density Rules

### Keep one central mismatch or bottleneck

Every theorem, diagnostic, module, and experiment should either:

- explain the central problem;
- repair it;
- validate the repair; or
- delimit its scope.

If a contribution does none of these, it probably does not belong in the
abstract.

### Define concepts operationally before naming them

Prefer:

> A common pointwise strategy scores each candidate independently and fills the
> batch with the highest-scoring candidates.

Then introduce the term:

> We refer to this as pointwise acquisition.

The same pattern in a systems paper:

> The server holds incoming requests and sends them as one batch once the
> batch is full. We call this size-triggered batching.

Avoid expecting a broad reader to understand a newly coined or subfield-specific
term before seeing what it does.

### Use one main theoretical chain

Prefer:

```text
decomposition -> criterion -> diagnostic
```

Avoid listing several representations, lemmas, certificates, and corollaries as
parallel contributions in the abstract.

### Use numbers to create contrasts

Good quantitative evidence usually consists of:

- one mechanism contrast;
- one realistic or held-out result;
- optionally one practical payoff.

Numbers should make the argument memorable, not reproduce a results table.

### End with a decision

The last sentence should answer the first:

- What should be calibrated differently?
- When is the simple method sufficient?
- When is the complex method warranted?
- What new capability is now practical?

---

## 10. Emphasis and Notation

### Italic emphasis

Use italics sparingly. The strongest use is to highlight one defining contrast,
for example:

> it treats *singleton value* as a proxy for *post-update batch utility*

> it optimizes *average latency*, whereas users experience *tail latency*

Avoid italicizing every new term or result. One contrast pair is usually enough.

### Variables in an abstract

Do not introduce a variable merely to abbreviate a phrase used once or twice.
For example, instead of using an undefined `top-\(B\)` in an abstract, write:

> fills the batch with the highest-scoring candidates

Define the variable formally in the method:

> For a prescribed acquisition batch size \(B\), ...

Notation that is conventional but not universal must still be defined on first
use.

---

## 11. Common Failure Modes

### Starting with literature instead of the decision

Weak:

> Many methods have been proposed for active preference learning.

Stronger:

> A learner must select a useful batch of comparisons under a limited
> annotation budget.

The same pattern in a security paper:

> Weak: Many intrusion detection systems have been proposed.
>
> Stronger: A security team must decide which alerts to investigate with a
> fixed number of analyst hours.

### Introducing the method before diagnosing the problem

Weak:

> We propose a novel joint-batch framework.

Stronger:

> Singleton scores evaluate candidates independently, whereas learning utility
> is realized only after their labels jointly update the model. To address this
> mismatch, we introduce ...

### Using vague criticism

Weak:

> Existing methods are inaccurate and inefficient.

Stronger:

> Existing methods rank candidates by singleton value, which can reverse the
> ordering of batches when update directions cancel.

> Existing caches evict the least recently used item, which discards items that
> are reused periodically but rarely.

The pattern: name what existing methods do, then the specific condition under
which that leads to a specific failure.

### Listing contributions without hierarchy

Weak:

> We introduce a framework, a decomposition, a Bregman representation, a
> diagnostic, three regimes, and a new optimizer.

Stronger:

> We introduce a framework whose utility decomposition yields a ranking
> criterion and motivates a diagnostic.

### Forcing the paper into a familiar arc

Weak (an attack paper written as PMM):

> Existing protocols suffer from limited robustness. We propose a defense that
> improves security.

Stronger:

> The protocol assumes that **[trust assumption]**. We show that an adversary
> with **[weak capability]** can break this assumption and **[concrete
> consequence]**.

Choose the arc from the contribution type and the gap (Section 6.1), not from
the arcs most recently used.

### Forcing a universal-superiority conclusion

If the evidence supports a conditional decision rule, state it:

> The simple method is sufficient under condition A; the complex method is
> warranted under condition B.

Do not force the paper into:

> Our method consistently outperforms all alternatives.

---

## 12. Final Abstract Checklist

Before writing, decide:

0. What kind of contribution is this, and where is the gap? Which arc follows
   from these, or must one be derived (Section 6)?

Before finalizing an abstract, verify that a broad reader can answer:

1. What real decision, capability, or outcome matters?
2. What do existing methods currently use or assume?
3. What exact bottleneck or mismatch causes failure?
4. What does the paper introduce?
5. How does the contribution directly address the diagnosed problem?
6. What is the main theoretical or mechanistic reason it works?
7. What is the most important controlled result?
8. What is the most important realistic or held-out result?
9. What is the practical decision rule or payoff?
10. Under what conditions should the claim not be generalized?
11. Can a reader outside the subfield understand every term in the first four
    sentences, and can they tell, at each name's first mention, whether it is
    proposed here, existing, or taken from a cited work (Section 13, T1--T3)?
12. Does every claim in the abstract have an anchor in the body, and does each
    key object keep one canonical name (or one declared short form), with no
    undeclared aliases (Section 13, T5--T6)?

A strong abstract should permit a one-sentence summary of its central contrast:

> Existing approaches optimize or measure **A**, but the decision is governed by
> **B**; we introduce **C** to align the two and show when that alignment changes
> the decision.

That sentence is the DPA form. The general form, valid for every arc, is:

> Readers expect or assume **A**, but **B** holds; we **[build / show / prove /
> measure / explain]** **C**, which changes what they should do about **D**.

---

## 13. Term Scaffolding and Consistency

Section 9 states the principle "define concepts operationally before naming
them". This section turns it into a procedure. It applies to the abstract
first, and then to the first page of the introduction, the contribution list,
and the conclusion. Rule numbers (T1--T7) are used in revision reports.

### T1. Sentence-by-sentence term audit

Read the abstract as a reader who has not seen the introduction. For each
sentence, list every term that the reader must understand but that has not been
explained before that point. Count the total.

| # | Sentence (gist) | Terms used before being explained | Problem |
|---|---|---|---|
| S1 | ... | ... | ... |

The count is a density signal. An abstract of about 200 words that leaves 15 or
more terms unexplained is unreadable to anyone outside the immediate subfield,
however accurate it is.

Typical sources of unexplained terms:

- names of experimental arms, splits, or conditions: internal labels that
  only the authors have seen (e.g., "the unsupported-rich arm", "listwise
  slates", "the matched-honest control");
- internal names of components or checks introduced only in the method section;
- a demonstrative that points to something never stated ("We study **this**
  gap" when no gap has been named);
- symbols and subscripts (see Section 10).

### T2. Three tiers of treatment

Assign every term found in T1 to one tier:

| Tier | Criterion | Treatment |
|---|---|---|
| A | The main line depends on it | Explain it in plain words in the abstract, before or as it is used |
| B | Internal to the experimental design or method | Remove it from the abstract, or replace it with a half-sentence description; define it in the body |
| C | Familiar to the target reader, or already explained in place | Keep it |

Do not raise a Tier-B term to Tier A merely because it appears in a key result.
Rewrite the result in plain words instead.

### T3. State where every name comes from

When a method, system, framework, or term is first named, the reader must be
able to tell at once whether it is:

- **proposed in this paper**;
- **an existing method**, such as the state of the art or a baseline; or
- **a concept or definition taken from a cited work**.

Weak (the origin of X is unclear):

> X separates three decisions: ...

The reader cannot tell whether X is this paper's method, an existing
state-of-the-art method, or something from the literature.

Stronger:

- Ours: "We present X, a [type] that [what it does]."
- Existing: "The state-of-the-art method X [cite] ..." / "The widely used
  baseline X [cite] ..."
- From the literature: "X, introduced by [cite], ..." / "Following [cite], we
  define X as ..."

Rules:

- For anything this paper contributes, use a verb that claims it on first
  mention ("we propose", "we introduce", "we present"), and say what type of
  thing it is and what it is for.
- For anything this paper does not contribute, attach a citation on first
  mention, or state explicitly that it is existing or standard.
- Apply the rule separately to the abstract and to the introduction. The
  introduction is often written independently and repeats the weak form.
- Expand every acronym in a name on its first use.

### T4. Anchor the problem with one concrete instance

The opening problem statement should include one concrete instance taken from
the paper's own data or analysis, chosen to make the diagnosed limitation
visible at once:

- a pair of cases that the existing approach cannot tell apart;
- a single number that shows the failure (e.g., the same resolved set yielding
  three different rates under three denominators);
- a baseline outcome that makes the cost of the failure concrete.

Use an instance from the paper, never an invented illustration. If the paper
has none, flag this as a gap rather than inventing one.

### T5. One object, one canonical name: no undeclared aliases

Treat the name of every key concept, object, method, technique, metric, and
experimental condition like a variable name in a program: give it one
canonical name, define it once, and use it unchanged.

- Short forms are allowed if declared. Give the full name and its
  abbreviation or short name at first use, then use the short form
  consistently; do not alternate.
- Generic references ("our method", "the system", "it") are allowed when the
  referent is unambiguous in context. When two systems or methods are in play
  nearby, use the canonical name.
- Do not coin a new descriptive name for stylistic variety. The common advice
  to avoid repeating a word by using a synonym does not apply to technical
  names. Wrong: "evaluation divide" in one place and "operational divide" in
  another; "the reranker" in one place and "the defense framework" in another.
- Test: a reader who sees two different names will assume two different
  objects. If they are the same object, the second name is an alias; remove it.
- Scope: abstract, introduction, body, contribution list, conclusion, figure
  captions, table headers, and submission-system metadata.
- When you rename an object at the point you are writing, search the whole
  paper for the old name and replace every occurrence; later sections,
  figure captions, and table headers are where old names most often survive.

### T6. Every claim in the abstract has an anchor in the body

Each number, comparison, and qualitative claim in the abstract must point to a
specific place in the body (section, table, or figure) that states the same
thing.

- A claim with no anchor is either supported by unreported work, which must
  then be reported, or unsupported, in which case it must be removed.
- Paraphrases must preserve scope: "no unaffected agent was blocked under the
  30 s window" is not the same claim as "revocation completes within 30 s".
- Verbs must match the evidence: "demonstrate" for a controlled experiment,
  "prove" only for a proof.

### T7. Check method

1. Build the T1 table and count.
2. Tier every term (T2); rewrite Tier-A terms in plain words; remove or
   compress Tier-B terms.
3. Check that every name's first mention in the abstract and in the
   introduction states its origin (T3).
4. Confirm one concrete instance in the opening (T4).
5. Search the whole paper for each key name, list all its undeclared aliases,
   and reduce them to the canonical name (T5).
6. For each sentence of the abstract, write down its body anchor (T6).

Acceptance test: give the first four or five sentences of the abstract to a
reader outside the subfield. They should be able to restate, in their own
words, what the problem is, why existing approaches fail, and what each key
term means.
