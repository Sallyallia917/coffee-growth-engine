"""Typed domain contracts for Coffee 2.0 evidence and feedback.

The module uses only the Python standard library so the current prototype does
not acquire a new runtime dependency for its first data-foundation slice.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Optional


class EvidenceClass(str, Enum):
    RESEARCH = "R"       # Aggregate thesis/research evidence
    OBSERVED = "O"       # Operationally observed customer-level evidence
    HYPOTHESIS = "H"     # Product or intervention hypothesis
    SYNTHETIC = "S"      # Synthetic/demo/test data


@dataclass(frozen=True)
class ResearchEvidence:
    evidence_id: str
    title: str
    construct: str
    statistic: str
    value: str
    sample_size: Optional[int]
    source_file: str
    source_location: str
    evidence_class: EvidenceClass = EvidenceClass.RESEARCH


@dataclass(frozen=True)
class ResearchDimension:
    dimension_id: str
    name: str
    description: str
    item_codes: tuple[str, ...]
    cronbach_alpha: Optional[float]


@dataclass(frozen=True)
class ResearchItem:
    item_code: str
    wording: str
    dimension_id: str
    rotated_loading: Optional[float]
    source_location: str
    included_in_final_model: bool = True


@dataclass(frozen=True)
class FeedbackResponse:
    feedback_id: str
    customer_id: Optional[str]
    order_id: Optional[str]
    store_id: Optional[str]
    occurred_at: str
    source: str
    evidence_class: EvidenceClass
    consent_status: str
    item_responses: tuple[tuple[str, float], ...] = ()
    raw_text: Optional[str] = None
    questionnaire_version: Optional[str] = None

    def validate(self, scale_min: float = 1.0, scale_max: float = 7.0) -> None:
        if self.evidence_class not in (EvidenceClass.OBSERVED, EvidenceClass.SYNTHETIC):
            raise ValueError("反馈记录 evidence_class 只能是 O 或 S")
        if not self.feedback_id.strip():
            raise ValueError("feedback_id 不能为空")
        if not self.source.strip():
            raise ValueError("source 不能为空")
        try:
            parsed = datetime.fromisoformat(self.occurred_at.replace("Z", "+00:00"))
        except (TypeError, ValueError) as exc:
            raise ValueError("occurred_at 必须是 ISO 8601 日期时间") from exc
        if parsed.tzinfo is None:
            raise ValueError("occurred_at 必须包含时区")
        if not self.consent_status.strip():
            raise ValueError("consent_status 不能为空")
        from domain.research_taxonomy import ITEM_BY_CODE

        seen = set()
        for code, score in self.item_responses:
            if code in seen:
                raise ValueError(f"题项重复: {code}")
            seen.add(code)
            if not code.strip():
                raise ValueError("item_code 不能为空")
            if code not in ITEM_BY_CODE:
                raise ValueError(f"当前研究问卷不包含题项: {code}")
            if not scale_min <= float(score) <= scale_max:
                raise ValueError(
                    f"{code} 得分必须在 {scale_min:g} 到 {scale_max:g} 之间"
                )


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()
