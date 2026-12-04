# Coffee 2.0 Research Evidence Map

## 1. Research provenance currently known

| Item | Current known information | Verification status |
|---|---|---|
| Thesis | 《TS 咖啡消费者满意度研究》, Beihang MBA thesis | User-confirmed; original document not yet attached in this work session |
| Valid questionnaires | 226 | User's previously supplied research context; verify against thesis methodology/results |
| Research framework | CCSI-based consumer satisfaction framework | Previously supplied context; verify exact operationalization |
| Methods | Reliability/validity analysis, exploratory factor analysis, descriptive statistics, regression analysis | Previously supplied context; verify exact methods and model tables |
| Candidate dimensions | 综合感知价值；品牌形象与环境体验；核心产品与服务质量 | Previously summarized; must verify against factor naming, item loadings and regression model |
| Exact coefficients / significance | Not available in current repository/context | **待论文原表核验** |

## 2. Evidence extraction checklist

When the thesis is supplied, transcribe and cross-check the following. Do not derive product weights from dimension names alone.

### Factor analysis
- KMO statistic and Bartlett's test (statistic, degrees of freedom, p-value).
- Extraction method and rotation method.
- Number of retained factors and cumulative variance explained.
- For each observed item: item code, original wording, factor assignment, loading(s), cross-loading(s), communalities if reported.
- Factor names exactly as the thesis labels them.
- Any item deletion or factor-retention decisions and the stated rationale.

### Regression analysis
- Dependent variable(s): exact construct and scale.
- Independent variables: exact constructs/items included in each model.
- Model summary: R, R², adjusted R², standard error and sample size where available.
- ANOVA/F-test and significance.
- Coefficients: unstandardized B, standard error, standardized Beta, t, p-value and confidence interval if available.
- Collinearity diagnostics (Tolerance/VIF) and residual/assumption diagnostics if reported.
- Control variables and coding.
- Whether the model predicts overall satisfaction, repurchase intention, recommendation intention, or another outcome. Do not conflate these outcomes.

## 3. Evidence classification used by Coffee 2.0

Every research-derived rule, indicator or insight must carry one of these labels:

- **R — Research-supported:** directly supported by a traceable thesis table or reported result.
- **O — Operationally observed:** directly measured in a real operational system or linked customer feedback.
- **H — Product hypothesis:** plausible intervention or interpretation not yet validated by research or operational evidence.
- **S — Synthetic/demo:** generated or manually fabricated sample data used only for development and evaluation.

No H or S item may be presented to an operator as a proven research finding. An R finding is aggregate and does not automatically describe a specific customer. An O finding must retain source and timestamp.

## 4. Proposed evidence registry

A versioned machine-readable registry should eventually store:

- `evidence_id`
- `source_type` (thesis_table / customer_feedback / transaction / experiment)
- `source_reference` (document name, page, table number, row/item code)
- `construct` and `indicator`
- `value`, `unit`, `statistic_type`
- `sample_size`
- `p_value`, `coefficient`, `confidence_interval` where applicable
- `evidence_class` (R/O/H/S)
- `verified_by`, `verified_at`, `version`

The first implementation should be a reviewed static research evidence file, not an LLM-generated knowledge base. The model must cite evidence IDs in its diagnosis and must say “证据不足” when no applicable evidence is present.

## 5. Research-to-product mapping — provisional only

| Candidate dimension | Potential operational indicators | Potential product decisions | Status before thesis table review |
|---|---|---|---|
| 综合感知价值 | Price fairness feedback, perceived value score, promotion usefulness, product value comments | Value explanation, bundle/benefit design, price-sensitive intervention | H — exact items and statistical relationship pending |
| 品牌形象与环境体验 | Brand trust/image feedback, store environment, atmosphere, convenience, service touchpoints if measured | Store/brand experience diagnosis, experience recovery, brand communication | H — exact item coverage pending |
| 核心产品与服务质量 | Taste/quality consistency, product satisfaction, service quality, product availability if measured | Product quality follow-up, product recommendation constraints, service recovery | H — exact item coverage pending |

Do not assume that every indicator listed above exists in the thesis. The thesis item wording determines what can be operationalized. A dimension can contain several survey items; item wording must not be silently rewritten into operational metrics without a documented mapping.

## 6. Product scoring policy

- Do not create an overall weighted satisfaction score until the factor structure, measurement scale, factor score method and regression evidence have been reviewed.
- If the thesis provides factor loadings but no validated scoring procedure, treat them as measurement evidence, not automatic business weights.
- Regression standardized Beta describes association in the specified model and sample; it is not a causal intervention effect and must not be copied as a campaign allocation weight.
- For the first demo, display dimension-level feedback descriptively with sample size and missingness. Avoid opaque composite scores.
- Keep stated satisfaction, repurchase intention, recommendation intention, actual repeat purchase and actual referral as separate fields/outcomes.

## 7. Gate to close the research evidence baseline

This document can be updated from provisional to verified only after review of the complete thesis, prioritizing the factor analysis and regression tables. Required output: a table-by-table evidence ledger with page/table references, exact variable definitions, coefficients/significance and explicit limitations.
