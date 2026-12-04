# Coffee Growth Engine 2.0 — Research-informed Architecture Baseline

## 1. Product definition

**Coffee Growth Intelligence** is a research-informed customer experience and growth decision-support system for specialty coffee retail. It helps operators connect customer feedback and behavior, diagnose experience signals, choose proportionate interventions, enforce commercial constraints, and evaluate outcomes.

The thesis provides an aggregate research taxonomy and associations; it does not provide individual customer profiles, a causal model, or a validated campaign optimizer.

## 2. Research anchor

The 226-valid-questionnaire thesis identifies three final experience factors after EFA item removal and interpretive merging:
1. 综合消费体验价值感知 (Q26, Q23, Q14, Q18, Q9, Q21, Q27, Q8)
2. 品牌形象与环境体验 (Q17, Q11, Q25, Q28)
3. 核心产品与服务体验质量 (Q16, Q12, Q10, Q20, Q22, Q15, Q13)

The model for overall satisfaction reports R²=.399 and standardized Betas .297, .251 and .200 respectively for core product/service quality, overall experience/value perception and brand/environment experience. These are aggregate associations, not scoring weights or causal effects. See `COFFEE_2_0_RESEARCH_EVIDENCE_MAP.md`.

## 3. Core workflow

1. **Observe:** ingest transactions and feedback with source, time, identity-linkage and consent boundaries.
2. **Contextualize:** assemble customer/order/store context without conflating aggregate thesis evidence with customer records.
3. **Diagnose:** classify eligible feedback against the verified 19-item/factor taxonomy; show direct evidence, alternative explanations and data gaps.
4. **Decide:** propose proportionate interventions, including no action or asking for more information.
5. **Validate:** apply deterministic consent, inventory, budget, coupon and margin rules.
6. **Approve:** require a human to approve audience, offer, message and execution mode.
7. **Execute:** first use a simulated execution adapter; no real campaign message is sent.
8. **Measure:** separately track satisfaction, stated intentions/preferences and observed purchase/referral behavior.

## 4. Layered architecture

| Layer | Responsibility | Proposed modules |
|---|---|---|
| Presentation | Operator workflow and evidence display | Streamlit pages/components |
| Application | Use-case orchestration and state transitions | `ExperienceDiagnosisUseCase`, `GrowthPlanUseCase`, `CampaignApprovalUseCase`, `ExperimentReviewUseCase` |
| Domain | Typed entities, policies and decision rules | customer, feedback, research taxonomy, campaign, experiment |
| Services | Reusable capabilities | `CustomerIntelligenceService`, `FeedbackClassificationService`, `ExperienceAnalyticsService`, `InterventionPolicyService`, `ExperimentService` |
| AI orchestration | Evidence-grounded reasoning and tool selection | one bounded diagnostic/strategy workflow; typed tools; structured output |
| Infrastructure | Persistence, model client, data import/export | SQLite first, CSV import, DeepSeek client, audit/event records |
| Evaluation/observability | Quality, safety, policy and outcome measurement | offline evals, traces, decision/evidence logs, experiment reports |

Keep the existing deterministic segmentation, recommendation, coupon validation and campaign generation services working during migration.

## 5. Domain model

### ResearchEvidence
Aggregate thesis finding with source reference (PDF page/table/item), construct, statistic, value, sample size and evidence class R. Never model it as a customer record.

### ResearchDimension / ResearchItem
Versioned taxonomy based on the final 3-factor mapping and 19 retained items. Each item stores item code, exact thesis wording, factor assignment, source table/page, 7-point scale metadata, direction/reverse coding status and mapping verification status. Q24 is excluded from the final taxonomy because the thesis removed it.

### CustomerFeedback
Customer-linked or anonymous response:
- feedback_id
- customer_id (nullable)
- order_id / store_id (nullable)
- occurred_at
- channel/source
- raw_text
- structured item responses (when captured using a compatible questionnaire)
- consent/purpose metadata
- evidence_class (O or S)
- provenance

Do not assume a free-text comment can be converted to a precise Q-item score without a transparent classification process and uncertainty label.

### CustomerExperienceProfile
A descriptive view computed only from eligible linked feedback. Store per-dimension observed item summaries, response count, time window and missingness. Do not fill it from thesis regression Betas or aggregate means.

### CustomerBehavior
Derived from transaction history: recency, frequency, monetary value, category mix and product sequence. Keep behavior separate from experience diagnosis.

### Diagnosis / Intervention
Diagnosis includes observed signals, candidate dimensions, evidence references, alternative explanations, uncertainty and data gaps. Intervention includes target, rationale, evidence IDs, expected observable metric, constraints, risk and approval state.

### Campaign / Experiment / ExperimentResult
Campaign records approved intervention and simulated/real execution mode. Experiment records hypothesis, treatment/control assignment, eligibility, observation window and metrics. Results separate satisfaction Q29, stated repurchase Q30, stated recommendation Q31, brand preference Q32, actual repeat purchase and actual referral.

## 6. Agent design

Start with one bounded workflow, not a multi-agent swarm.

### Experience Diagnostic workflow
Inputs: customer/order/store context, eligible feedback, verified research taxonomy/evidence registry.
Tools:
- `get_customer_behavior`
- `get_customer_feedback`
- `get_research_evidence`
- `aggregate_experience_metrics`
- `request_missing_information`

Output:
- observed_signals[]
- candidate_dimensions[]
- evidence_refs[]
- alternative_explanations[]
- confidence / uncertainty
- data_gaps[]
- recommended_next_step
- prohibited_inferences[]

The agent must not infer an individual's satisfaction from aggregate thesis statistics, claim a causal churn reason from recency, or invent feedback scores.

### Growth Strategy workflow
Takes an approved diagnosis and proposes a bounded set of actions. Existing segmentation, recommendation and coupon rules remain authoritative for eligibility and commercial constraints. Couponing is one possible intervention, not the default response to dormancy.

## 7. Deterministic policy boundary

The LLM may summarize evidence, classify feedback with uncertainty, generate hypotheses and explain options. It may not:
- override marketing consent;
- invent stock, price, cost or coupon terms;
- select a coupon that failed rule validation;
- send a real campaign without explicit approval and integration;
- convert correlation into causation;
- present aggregate research as an individual customer fact;
- use standardized regression Betas as individual scoring or campaign allocation weights.

## 8. Persistence and state

Start with SQLite for a local portfolio demo. Use explicit records and append-only decision events for feedback import, diagnosis, evidence references, proposal, human approval/rejection, simulated execution and experiment review.

Persist model/provider/model-version, prompt version, input references, structured output, validation result and timestamps for each AI run. Do not store secrets or unnecessary personal data in logs.

## 9. Evaluation layers

1. **Domain tests:** research taxonomy, item mapping, scale metadata, data validation, aggregation, missing data and consent.
2. **Agent behavior evals:** evidence citation, uncertainty, correct factor mapping, no unsupported causal claims and abstention when feedback is missing.
3. **Policy tests:** consent, budget, stock, margin, offer eligibility and human approval.
4. **Human review:** usefulness, interpretability, intervention appropriateness and tone.
5. **Outcome evaluation:** controlled or appropriately qualified observational comparison; never claim business uplift from offline evals or thesis regressions.

## 10. Deployment maturity

Initial phases remain local portfolio/demo workflows with thesis evidence and clearly labeled synthetic data. Real customer data, campaign delivery, authentication/RBAC, privacy review, CRM/POS integration and production monitoring require separate design and authorization.
