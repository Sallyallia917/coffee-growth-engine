# Coffee 2.0 — TS Coffee Thesis Evidence Ledger

- Source: `08_ZF2208414_李小利.pdf`, 《TS 咖啡消费者满意度研究》
- Source type: MBA thesis; aggregate questionnaire research
- Evidence class: **R — Research-supported**
- Sample: 226 valid responses
- Reviewed sections: Chapter 4, printed pages 32–54; PDF pages 46–69 (factor and regression tables prioritized)
- Review status: table values transcribed from the uploaded thesis text. Table/page references below should be retained in product provenance.

## 1. Research design and measurement

- The initial theoretical framework uses CCSI constructs: consumer expectation, perceived quality, perceived value, brand image, satisfaction and loyalty.
- The questionnaire has 33 questions. Q8–Q32 are core 7-point Likert-scale items; Q29 is overall satisfaction; Q30/Q31/Q32 measure repurchase intention, recommendation intention and brand preference separately.
- 226 valid responses were retained from 237 target respondents after excluding 11 invalid responses. The reported valid-response rate is 95.4%.
- The survey sample is a cross-sectional, online questionnaire sample of people who had purchased TS Coffee. It is not a live POS/CRM customer table and does not provide customer-level linkage to the repository's synthetic members.

## 2. Reliability and exploratory factor analysis

### Suitability and extraction

| Evidence ID | Thesis source | Result | Interpretation |
|---|---|---:|---|
| TH-EFA-001 | Table 4.3, PDF p.46 | Overall Cronbach's α = 0.877 | Initial 20-item scale has good overall internal consistency |
| TH-EFA-002 | Table 4.4, PDF p.47 | KMO = 0.883 | Sampling adequacy supports EFA |
| TH-EFA-003 | Table 4.4, PDF p.47 | Bartlett χ² = 1225.698, df = 190, Sig reported 0 | Report as p < 0.001, not p = 0 |
| TH-EFA-004 | Section 4.4.2, PDF p.47 | PCA extraction; eigenvalue > 1; Varimax rotation | Exact extraction/rotation procedure documented |
| TH-EFA-005 | Table 4.5, PDF p.48 | Q24 Brand professionalism had no loading ≥ 0.45 and no clear factor assignment | Q24 removed |
| TH-EFA-006 | Table 4.6 and text, PDF pp.49–50 | 19 retained items; cumulative variance explained = 50.4%; rotation converged in 7 iterations | Final retained item set |
| TH-EFA-007 | Section 4.4.3, PDF pp.49–50 | Four extracted components interpreted as three factors after merging two overlapping product/service-related components | The final three-factor construct is a context-specific interpretation, not simply a three-component extraction output |

### Final three-factor structure

| Factor | Thesis name | Items | Rotated loadings (Table 4.6) |
|---|---|---|---|
| F1 | 综合消费体验价值感知 | Q26 品牌知名度; Q23 会员服务与数字化体验; Q14 口感风味; Q18 出品速度; Q9 预期-产品种类; Q21 品牌超值感; Q27 品牌信任度; Q8 预期-价格 | 0.734, 0.595, 0.544, 0.544, 0.541, 0.535, 0.535, 0.497 |
| F2 | 品牌形象与环境体验 | Q17 门店环境舒适度; Q11 门店整体氛围; Q25 品牌档次; Q28 品牌个人品味/身份认同 | 0.721, 0.716, 0.582, 0.526 |
| F3a | 核心产品与服务体验质量（合并前部分） | Q16 服务质量; Q12 预期-服务水平; Q10 预期-出品稳定性; Q20 产品服务性价比 | 0.741, 0.660, 0.486, 0.483 |
| F3b | 核心产品与服务体验质量（合并前部分） | Q22 满足功能价值; Q15 咖啡师制作水平; Q13 咖啡豆质量 | 0.646, 0.623, 0.589 |

**Important interpretation:** Table 4.6 still displays four component columns. The thesis then merges the two product/service-related components based on conceptual overlap and reliability considerations, resulting in the three named factors used in subsequent analysis. Do not claim that the rotated matrix directly extracted only three components.

### Final factor reliability

| Evidence ID | Factor | Items | Cronbach's α | Thesis interpretation |
|---|---|---:|---:|---|
| TH-EFA-008 | 综合消费体验价值感知 | 8 | 0.795 | Acceptable |
| TH-EFA-009 | 品牌形象与环境体验 | 4 | 0.673 | Slightly below 0.7; thesis accepts it in an exploratory context with four items |
| TH-EFA-010 | 核心产品与服务体验质量 | 7 | 0.742 | Acceptable |
| TH-EFA-011 | Total retained scale | 19 | 0.873 | Good internal consistency |

## 3. Descriptive results: where the experience gaps appear

Table 4.9, PDF p.53:

| Construct | Mean | SD |
|---|---:|---:|
| 综合消费体验价值感知 | 5.705 (table display) | 0.602 |
| 品牌形象与环境体验 | 5.881 | 0.614 |
| 核心产品与服务体验质量 | 5.901 | 0.529 |
| Overall satisfaction | 6.03 | 0.797 |
| Repurchase intention | 6.22 | 0.870 |
| Recommendation intention | 5.76 | 0.936 |
| Brand preference | 5.68 | 0.835 |

All construct means are above the 7-point scale midpoint (4). The thesis identifies the relative weaknesses as perceived value, brand awareness and digital experience, while core bean quality and store comfort are stronger-rated items.

Table 4.10, PDF pp.54–55, selected item means:

| Item | Indicator | Mean | SD | Product interpretation |
|---|---|---:|---:|---|
| Q26 | Brand awareness | 5.42 | 1.202 | Lowest item mean and high dispersion; potential brand reach/awareness gap |
| Q23 | Membership and digital experience | 5.54 | 0.976 | Potential digital/member journey gap |
| Q8 | Price expectation fit | 5.54 | 0.811 | Potential price/value fit gap |
| Q21 | Perceived value versus other brands | 5.65 | 1.036 | Relative value perception varies |
| Q20 | Product/service value for money | 5.70 | 0.798 | Potential value-for-money gap |
| Q17 | Store comfort | 6.03 | 0.891 | Stronger-rated store environment item |
| Q13 | Coffee bean quality | 6.10 | 0.827 | Highest-rated item; product strength |

These are aggregate descriptive results, not customer-level labels. They justify prioritizing diagnostic capabilities for value perception and digital/member experience while preserving core product quality as a strength. They do not prove why any particular customer lapsed.

## 4. Satisfaction-driver regression

Source: Tables 4.14–4.17, PDF pp.62–65.

### Correlation with overall satisfaction

| Dimension | Pearson r with Q29 satisfaction |
|---|---:|
| 综合消费体验价值感知 | 0.540** |
| 品牌形象与环境体验 | 0.487** |
| 核心产品与服务体验质量 | 0.557** |

All three correlations are reported significant at p < 0.01. The highest bivariate correlation is core product/service experience quality.

### Multiple regression predicting overall satisfaction

| Evidence ID | Predictor | B | SE | Standardized Beta | t | Sig |
|---|---|---:|---:|---:|---:|---:|
| TH-REG-001 | 综合消费体验价值感知 | 0.333 | 0.092 | 0.251 | 3.623 | 0.000 |
| TH-REG-002 | 品牌形象与环境体验 | 0.259 | 0.083 | 0.200 | 3.125 | 0.002 |
| TH-REG-003 | 核心产品与服务体验质量 | 0.448 | 0.105 | 0.297 | 4.285 | 0.000 |

Model summary (Table 4.15, PDF p.64):
- R² = 0.399
- Adjusted R² = 0.391
- F reported in table = 49.096
- Sig reported = 0.000 (interpret as p < 0.001)
- VIF: 1.775, 1.512, 1.779 respectively

**Source discrepancy to retain:** the narrative paragraph on PDF p.64 reports F = 49.069, whereas Table 4.15 reports F = 49.096. Use the table value provisionally and flag the discrepancy rather than silently harmonizing it.

The regression equation reported in the thesis is:
`Satisfaction = -0.036 + 0.333 × F1 + 0.259 × F2 + 0.448 × F3`.

Interpretation: in this sample and model, all three factors have statistically significant positive associations with overall satisfaction. Standardized Beta ranks them F3 (0.297), F1 (0.251), F2 (0.200). These Betas are not causal effects, intervention ROI estimates, or automatic weights for customer scores.

## 5. Satisfaction and loyalty-intention regressions

Source: Tables 4.18–4.19, PDF pp.66–67.

### Baseline models

| Evidence ID | Outcome | Reported coefficient for satisfaction | R² | F |
|---|---|---:|---:|---:|
| TH-LOY-001 | Repurchase intention (Q30) | 0.354*** (0.324) | 0.105 | 26.212*** |
| TH-LOY-002 | Recommendation intention (Q31) | 0.390*** (0.332) | 0.110 | 27.724*** |
| TH-LOY-003 | Brand preference (Q32) | 0.464*** (0.422) | 0.196 | 54.467*** |

The table notation reports a coefficient followed by a parenthetical value. The thesis narrative describes the first coefficient in each pair as the regression coefficient and interprets all three relationships as positive and significant at p < 0.001. The exact meaning of the parenthetical value should be confirmed from the original SPSS output or thesis table note before treating it as standardized Beta.

### Robustness models with demographic/behavior controls

| Evidence ID | Outcome | Satisfaction coefficient | R² | F |
|---|---|---:|---:|---:|
| TH-LOY-004 | Repurchase intention | 0.335*** (0.307) | 0.146 | 7.549*** |
| TH-LOY-005 | Recommendation intention | 0.367*** (0.311) | 0.120 | 5.987*** |
| TH-LOY-006 | Brand preference | 0.441*** (0.421) | 0.227 | 12.950*** |

The thesis reports the positive relationship remains significant after adding gender, age, disposable income and coffee consumption frequency. This supports a research-backed product narrative that satisfaction is associated with loyalty intentions. It does not demonstrate actual repeat purchase, referral conversion or causal lift.

## 6. Product requirements directly supported by this evidence

1. Use the final three research constructs as the top-level experience taxonomy.
2. Preserve the exact 19 retained item codes and item wording in a versioned research dictionary.
3. Keep Q24 excluded from the validated 19-item factor mapping unless a new validation study supports its return.
4. Treat value perception (Q8, Q20, Q21), brand awareness (Q26) and membership/digital experience (Q23) as high-priority diagnostic dimensions because their aggregate item means are relatively lower.
5. Treat bean quality (Q13), taste/flavor (Q14) and store comfort (Q17) as existing strengths to preserve, not as reasons to stop monitoring.
6. Separate overall satisfaction (Q29), repurchase intention (Q30), recommendation intention (Q31), brand preference (Q32), actual repeat purchase and actual referral.
7. Use F3 > F1 > F2 as an evidence-backed priority for explaining the relative association with overall satisfaction in this sample, not as an intervention budget split or per-customer score weight.

## 7. Limitations and implementation guardrails

- Cross-sectional questionnaire regressions establish associations within the sampled respondents; they do not establish causal effects.
- The sample consists of 226 valid respondents who had purchased TS Coffee, recruited online. Generalization to all customers, non-customers or future cohorts is limited.
- The thesis does not provide customer-level row data in the repository. Aggregate results cannot be joined to the synthetic member CSV.
- The three-factor solution is exploratory; the F3 merge is a theory-informed interpretation after extracting four components. A confirmatory factor analysis on a new sample would strengthen validation.
- Factor loadings are not business weights. Standardized regression Betas are not intervention effects.
- A seven-point Likert survey response is not equivalent to an operational event or transaction metric.
- The repository's synthetic customer/order records must remain labeled S; only newly collected traceable feedback can be labeled O.
