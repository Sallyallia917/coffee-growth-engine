"""Versioned research taxonomy transcribed from the TS Coffee MBA thesis.

Source: 08_ZF2208414_李小利.pdf, Tables 4.6 and 4.8, PDF pp.49 and 52.
Loadings are the rotated component loadings as printed in Table 4.6. The
thesis interpreted/merged two product-service components into its final
three-factor conceptual structure; loadings are therefore retained as
source-table values, not recalculated post-merge loadings.
"""
from domain.schemas import ResearchDimension, ResearchItem

TAXONOMY_VERSION = "ts-coffee-thesis-v1"
SOURCE_FILE = "08_ZF2208414_李小利.pdf"

DIMENSIONS = (
    ResearchDimension(
        dimension_id="F1",
        name="综合消费体验价值感知",
        description="品牌认知、数字化体验、口感、出品速度、产品种类、超值感、信任与价格预期",
        item_codes=("Q26", "Q23", "Q14", "Q18", "Q9", "Q21", "Q27", "Q8"),
        cronbach_alpha=0.795,
    ),
    ResearchDimension(
        dimension_id="F2",
        name="品牌形象与环境体验",
        description="门店舒适度、门店氛围、品牌档次与个人品味/身份认同",
        item_codes=("Q17", "Q11", "Q25", "Q28"),
        cronbach_alpha=0.673,
    ),
    ResearchDimension(
        dimension_id="F3",
        name="核心产品与服务体验质量",
        description="服务质量、服务预期、出品稳定性、产品服务性价比、功能价值、咖啡师水平与咖啡豆质量",
        item_codes=("Q16", "Q12", "Q10", "Q20", "Q22", "Q15", "Q13"),
        cronbach_alpha=0.742,
    ),
)

_ITEMS = (
    ("Q26", "品牌知名度", "F1", .734),
    ("Q23", "会员服务与数字化体验", "F1", .595),
    ("Q14", "口感风味", "F1", .544),
    ("Q18", "出品速度", "F1", .544),
    ("Q9", "预期-产品种类符合度", "F1", .541),
    ("Q21", "品牌超值感（相对其他品牌）", "F1", .535),
    ("Q27", "品牌信任度", "F1", .535),
    ("Q8", "预期-价格符合度", "F1", .497),
    ("Q17", "门店环境舒适度", "F2", .721),
    ("Q11", "门店整体氛围", "F2", .716),
    ("Q25", "品牌档次", "F2", .582),
    ("Q28", "品牌个人品味/身份认同", "F2", .526),
    ("Q16", "服务质量", "F3", .741),
    ("Q12", "预期-服务水平符合度", "F3", .660),
    ("Q10", "预期-出品稳定性符合度", "F3", .486),
    ("Q20", "产品服务性价比", "F3", .483),
    ("Q22", "满足功能价值", "F3", .646),
    ("Q15", "咖啡师制作水平", "F3", .623),
    ("Q13", "咖啡豆质量", "F3", .589),
)

ITEMS = tuple(
    ResearchItem(
        item_code=code,
        wording=wording,
        dimension_id=dimension,
        rotated_loading=loading,
        source_location="Table 4.6, PDF p.49",
    )
    for code, wording, dimension, loading in _ITEMS
)

EXCLUDED_ITEMS = {
    "Q24": {
        "wording": "品牌专业性",
        "reason": "因载荷未达到0.45且因子归属不明确，论文在最终分析中删除",
        "source_location": "Section 4.4.2, PDF pp.47-48",
    }
}

DIMENSION_BY_ID = {item.dimension_id: item for item in DIMENSIONS}
ITEM_BY_CODE = {item.item_code: item for item in ITEMS}
