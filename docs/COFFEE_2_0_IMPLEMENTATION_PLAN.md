# Coffee 2.0 Implementation Plan — updated after thesis review

## Delivery principles
- Build on the existing code; no rewrite.
- Keep aggregate research evidence, customer-linked operational feedback, hypotheses and synthetic demo data distinct.
- Implement explainable evidence retrieval and deterministic validation before expanding agent autonomy.
- Do not add LangGraph, vector DB, MCP or multi-agent complexity without a demonstrated requirement.

## Phase 0 — Repository and research baseline (completed)
Deliverables: repository audit, research evidence map with thesis page/table provenance, architecture baseline, MVP PRD, and thesis factor mapping/regression evidence.

Exit criteria met for architecture/taxonomy design:
- EFA's final 19-item, three-factor interpretation is documented, including Q24 deletion and interpretive merging of two product/service components.
- Satisfaction regression model and satisfaction-to-intention regressions are documented with coefficients and limitations.
- No regression Beta is treated as a scoring weight or causal effect.

Still gated:
- Item-level scoring requires full questionnaire wording, scale anchors, reverse coding and scoring protocol.
- Individual customer diagnosis requires customer-linked operational feedback.

## Phase 1 — Research registry and feedback data foundation
1. Typed schemas for ResearchEvidence, ResearchDimension, ResearchItem, FeedbackResponse, CustomerExperienceProfile, Intervention and Experiment.
2. A versioned static research registry populated from the evidence map, with source PDF page/table and evidence class R.
3. CSV feedback importer with row-level validation, identity linkage, source, timestamp and consent provenance.
4. SQLite repositories for research evidence and feedback.
5. Explicit evidence class R/O/H/S.
6. No aggregate customer score initially. Descriptive aggregation is permitted only for compatible, correctly coded item responses with sample size and missingness shown.
7. Tests for item mapping, scales, missingness, duplicate IDs, anonymous records, provenance and synthetic/real separation.

Exit criteria: import is reproducible; invalid rows are visible; aggregate thesis findings cannot be mistaken for customer-level feedback; no inferred composite score or Beta-based weighting exists.

## Phase 2 — Experience Diagnostic MVP
- Research evidence lookup service.
- Customer behavior and feedback retrieval tools.
- Deterministic evidence assembly before model invocation.
- One structured diagnostic workflow with observed signals, evidence IDs, alternative explanations, uncertainty and data gaps.
- LLM output validation; reject unsupported evidence IDs and unsupported customer-level claims.
- Offline eval cases mapped to the thesis factors: F1 overall experience/value; F2 brand/environment; F3 core product/service; mixed signals; no feedback.

Exit criteria: each factual claim is traceable; no-feedback and ambiguous-feedback cases abstain or ask for clarification; recency alone never yields a causal churn explanation.

## Phase 3 — Intervention strategy and approval
- InterventionPolicyService maps verified diagnosis to bounded action options.
- Reuse existing segmentation, product recommendation and coupon validation.
- Human approval state machine and append-only decision events.
- Simulated campaign execution adapter.

Intervention examples are hypotheses to test, not thesis-proven effects: F1 value/price explanation, member digital experience, brand awareness or product discovery; F2 store atmosphere/comfort, brand identity and in-store experience; F3 product consistency, barista craft, service quality and product/service value. Couponing is not the default response.

## Phase 4 — Experiment and outcome loop
- Experiment definition with hypothesis, eligibility, treatment/control and observation window.
- Separate metrics: satisfaction, stated repurchase intention, stated recommendation intention, brand preference, observed repeat purchase and observed referral.
- Baseline/post comparison and caveats.
- Incrementality estimation only where experiment design and data quality support it.

## Phase 5 — Productization and portfolio demonstration
- Streamlit operator workspaces: Research Evidence, Customer Experience, Diagnosis, Growth Plan, Experiment Review.
- Seeded demo scenarios with explicit synthetic labels.
- Architecture diagram, PRD, eval report, demo script and evidence-backed resume bullets.
- Security/privacy boundary documentation.

## First coding slice
1. domain/schemas.py: typed domain models and evidence classes.
2. domain/research_taxonomy.py: three-factor / 19-item registry; Q24 excluded.
3. infrastructure/database.py: SQLite initialization and migrations.
4. repositories/research_evidence_repository.py.
5. repositories/feedback_repository.py.
6. services/feedback_import_service.py.
7. Tests for provenance, factor mapping and feedback import.

Do not implement factor-weighted customer satisfaction scoring, causal churn prediction or campaign optimization from thesis Betas. The cross-sectional regressions support association and product prioritization hypotheses, not individual prediction or intervention effect estimates.