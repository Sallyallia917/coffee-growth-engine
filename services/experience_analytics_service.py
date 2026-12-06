"""Descriptive customer-experience analytics with explicit evidence boundaries.

This service reports item-level raw response statistics and dimension coverage.
It intentionally does not calculate factor/dimension composite scores: the
questionnaire wording, scale anchors and reverse-coding protocol still need
to be verified against the final instrument.
"""
from collections import Counter, defaultdict

from domain.research_taxonomy import DIMENSIONS, ITEM_BY_CODE
from domain.schemas import EvidenceClass
from repositories.feedback_repository import FeedbackRepository


class ExperienceAnalyticsService:
    def __init__(self, feedback_repository: FeedbackRepository):
        self.feedback_repository = feedback_repository

    def build_dimension_report(
        self,
        evidence_class: EvidenceClass = EvidenceClass.OBSERVED,
        customer_id=None,
        store_id=None,
    ):
        if evidence_class not in (EvidenceClass.OBSERVED, EvidenceClass.SYNTHETIC):
            raise ValueError("分析必须明确选择 O（观察数据）或 S（模拟数据）")

        feedback_rows = self.feedback_repository.list_feedback(
            customer_id=customer_id
        )
        selected = [
            row for row in feedback_rows
            if row["evidence_class"] == evidence_class.value
            and (store_id is None or row["store_id"] == store_id)
        ]

        reports = []
        for dimension in DIMENSIONS:
            dimension_items = [
                ITEM_BY_CODE[code] for code in dimension.item_codes
            ]
            feedback_with_any_answer = set()
            answered_cells = 0
            expected_cells = len(selected) * len(dimension.item_codes)
            item_reports = []

            for item in dimension_items:
                values = []
                distribution = Counter({score: 0 for score in range(1, 8)})
                for row in selected:
                    response_map = {
                        response["item_code"]: float(response["score"])
                        for response in row["item_responses"]
                    }
                    if item.item_code in response_map:
                        value = response_map[item.item_code]
                        values.append(value)
                        distribution[int(value)] += 1
                        feedback_with_any_answer.add(row["feedback_id"])

                answered_cells += len(values)
                item_reports.append({
                    "item_code": item.item_code,
                    "wording": item.wording,
                    "response_count": len(values),
                    "missing_count": len(selected) - len(values),
                    "mean_raw_score": (
                        round(sum(values) / len(values), 3) if values else None
                    ),
                    "distribution": {
                        str(score): distribution[score]
                        for score in range(1, 8)
                    },
                    "interpretation": "原始分值描述，不代表已完成反向计分或正负向解释",
                })

            reports.append({
                "dimension_id": dimension.dimension_id,
                "dimension_name": dimension.name,
                "dimension_description": dimension.description,
                "feedback_count": len(selected),
                "feedback_with_any_answer": len(feedback_with_any_answer),
                "item_count": len(dimension.item_codes),
                "expected_response_cells": expected_cells,
                "answered_response_cells": answered_cells,
                "missing_response_cells": expected_cells - answered_cells,
                "missing_rate": (
                    round((expected_cells - answered_cells) / expected_cells, 4)
                    if expected_cells else None
                ),
                "dimension_mean": None,
                "dimension_mean_status": (
                    "暂不计算：待核验问卷量表锚点、反向题及计分规则"
                ),
                "items": item_reports,
            })

        return {
            "evidence_class": evidence_class.value,
            "evidence_label": (
                "实际观察反馈" if evidence_class == EvidenceClass.OBSERVED
                else "模拟反馈"
            ),
            "customer_filter": customer_id,
            "store_filter": store_id,
            "feedback_count": len(selected),
            "dimensions": reports,
            "limitations": [
                "仅分析所选证据等级的数据，不混合 O 与 S。",
                "题项均值是原始分值的描述性统计，不作高低好坏解释。",
                "当前不计算维度综合均值或个人满意度分数。",
                "论文的因子载荷和回归 Beta 不作为个人评分权重。",
                "没有反馈不等于消费者不满意。",
            ],
        }
