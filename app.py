import csv
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

import streamlit as st

from services.campaign_service import build_campaign_context
from services.llm_service import LLMServiceError, generate_marketing_plan
from domain.schemas import EvidenceClass
from infrastructure.database import initialize_database
from repositories.feedback_repository import FeedbackRepository
from repositories.research_evidence_repository import ResearchEvidenceRepository
from services.experience_analytics_service import ExperienceAnalyticsService
from services.feedback_import_service import FeedbackImportService


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
REQUIRED_FIELDS = {
    "members.csv": {
        "member_id",
        "preferred_category",
        "days_since_last_order",
        "order_count",
        "consent_marketing",
    },
    "products.csv": {
        "product_id",
        "product_name",
        "category",
        "price",
        "cost",
        "stock",
    },
    "coupons.csv": {
        "coupon_id",
        "coupon_name",
        "min_spend",
        "discount",
        "budget",
        "valid_days",
    },
}
SEGMENTS = (
    "活跃会员",
    "复购召回",
    "沉睡待唤醒",
    "新会员待转化",
)


@st.cache_data
def load_campaign_data(data_dir: str = str(DATA_DIR)) -> dict[str, list[dict[str, str]]]:
    """Load and validate the CSV files used by the campaign rules."""
    root = Path(data_dir)
    records: dict[str, list[dict[str, str]]] = {}
    for filename, required_fields in REQUIRED_FIELDS.items():
        path = root / filename
        try:
            with path.open(encoding="utf-8-sig", newline="") as source:
                reader = csv.DictReader(source)
                headers = set(reader.fieldnames or [])
                missing = required_fields - headers
                if missing:
                    raise ValueError(
                        f"{filename} 缺少字段：{', '.join(sorted(missing))}"
                    )
                rows = [
                    {key: value for key, value in row.items() if key is not None}
                    for row in reader
                    if any(value is not None and value.strip() for value in row.values())
                ]
        except OSError as exc:
            raise ValueError(f"无法读取数据文件 {path}: {exc}") from exc
        except csv.Error as exc:
            raise ValueError(f"数据文件 {filename} 格式错误: {exc}") from exc
        if not rows:
            raise ValueError(f"数据文件 {filename} 没有数据记录")
        records[filename] = rows
    return records


def prepare_campaign_context(
    campaign_request: dict[str, Any],
    data: dict[str, list[dict[str, str]]],
    coupon_strategy: str,
    coupon_id: str | None = None,
) -> dict[str, Any]:
    """Apply the selected coupon strategy and run deterministic business rules."""
    coupons = data["coupons.csv"]
    request = dict(campaign_request)
    if coupon_strategy == "自动筛选可用优惠券":
        request.pop("coupon_id", None)
    elif coupon_strategy == "指定优惠券":
        if not coupon_id:
            raise ValueError("请选择要校验的优惠券")
        request["coupon_id"] = coupon_id
    elif coupon_strategy == "不使用优惠券":
        request.pop("coupon_id", None)
        coupons = []
    else:
        raise ValueError("请选择有效的优惠券策略")

    return build_campaign_context(
        request,
        data["members.csv"],
        data["products.csv"],
        coupons,
    )


def _render_business_results(context: dict[str, Any]) -> None:
    st.subheader("业务规则结果")
    audience = context["audience"]
    st.metric("符合条件的可营销会员", audience["eligible_member_count"])
    st.caption("分群统计为完整会员数据集的分布（包含未授权营销的会员）。")
    st.dataframe(
        [
            {"会员分群": segment, "人数": count}
            for segment, count in audience["segment_counts"].items()
        ],
        hide_index=True,
        use_container_width=True,
    )

    st.markdown("#### 目标会员")
    st.dataframe(
        [
            {
                "会员编号": member["member_id"],
                "分群": member["segment"],
                "偏好品类": member["preferred_category"],
            }
            for member in audience["members"]
        ],
        hide_index=True,
        use_container_width=True,
    )

    st.markdown("#### 商品推荐")
    product_counts: Counter[str] = Counter()
    product_details: dict[str, dict[str, Any]] = {}
    for recommendation in context["recommendations"]:
        for product in recommendation["products"]:
            product_id = product["product_id"]
            product_counts[product_id] += 1
            product_details[product_id] = product
    st.dataframe(
        [
            {
                "商品编号": product_id,
                "商品名称": product_details[product_id]["product_name"],
                "品类": product_details[product_id]["category"],
                "价格": product_details[product_id]["price"],
                "库存": product_details[product_id]["stock"],
                "推荐会员数": count,
                "推荐理由": product_details[product_id]["reason"],
            }
            for product_id, count in product_counts.most_common()
        ],
        hide_index=True,
        use_container_width=True,
    )
    if not product_counts:
        st.info("当前目标会员没有可推荐的有库存商品。")

    st.markdown("#### 优惠券校验")
    st.dataframe(
        [
            {
                "优惠券": coupon.get("coupon_name") or coupon.get("coupon_id"),
                "编号": coupon.get("coupon_id"),
                "校验结果": "通过" if coupon["valid"] else "未通过",
                "预计优惠成本": coupon["estimated_coupon_cost"],
                "预算上限": coupon["effective_budget_limit"],
                "错误/限制": "；".join(coupon["errors"]) or "无",
                "单品可用商品": "、".join(
                    coupon["single_item_eligible_product_ids"]
                ) or "无",
            }
            for coupon in context["coupon_options"]
        ],
        hide_index=True,
        use_container_width=True,
    )


def _render_marketing_plan(plan: dict[str, Any]) -> None:
    st.subheader("AI 营销方案")
    st.markdown(f"### {plan['campaign_title']}")
    st.markdown(f"**策略：** {plan['strategy']}")
    st.markdown(f"**营销文案：** {plan['copywriting']}")
    st.markdown("#### 渠道文案")
    for channel in plan["channels"]:
        st.markdown(f"**{channel['channel']}**：{channel['message']}")
    st.markdown("#### 方案采用")
    st.write("推荐商品编号：", "、".join(plan["recommended_product_ids"]) or "无")
    st.write("优惠券编号：", "、".join(plan["selected_coupon_ids"]) or "不使用优惠券")
    if plan["compliance_notes"]:
        st.markdown("#### 合规说明")
        for note in plan["compliance_notes"]:
            st.write(f"- {note}")



def _render_experience_workspace() -> None:
    """Render the research-grounded customer experience workspace."""
    st.header("消费者体验分析")
    st.write(
        "基于 TS 咖啡消费者满意度研究的三个体验维度，"
        "查看消费者反馈的题项分布、样本覆盖和缺失情况。"
    )
    database_path = DATA_DIR / "coffee_growth_engine_2_0.sqlite3"
    initialize_database(database_path)
    evidence_repository = ResearchEvidenceRepository(database_path)
    evidence_repository.seed_taxonomy()
    feedback_repository = FeedbackRepository(database_path)
    analytics = ExperienceAnalyticsService(feedback_repository)

    st.info(
        "研究论文的 226 份问卷是聚合研究证据，不是当前会员反馈数据。"
        "请导入经授权的消费者反馈；演示数据必须标记为 S（模拟数据）。"
    )

    with st.expander("导入消费者反馈 CSV", expanded=False):
        st.caption(
            "必填列：feedback_id、occurred_at（含时区）、source、"
            "evidence_class（O/S）、consent_status。"
            "可选列：customer_id、order_id、store_id、raw_text、questionnaire_version；"
            "题项列使用 Q8、Q9 等研究题项编码，分值范围为 1–7。"
        )
        uploaded = st.file_uploader(
            "选择反馈 CSV 文件",
            type=["csv"],
            key="experience_feedback_csv",
        )
        if uploaded is not None and st.button("导入反馈数据", key="import_experience_feedback"):
            temp_path = None
            try:
                with tempfile.NamedTemporaryFile(
                    mode="wb", suffix=".csv", delete=False
                ) as temporary:
                    temporary.write(uploaded.getvalue())
                    temp_path = Path(temporary.name)
                report = FeedbackImportService(feedback_repository).import_csv(temp_path)
                st.session_state["experience_import_report"] = report
                st.success(f"成功导入 {report['imported']} 条反馈记录。")
                if report["failed"]:
                    st.warning(f"{len(report['failed'])} 行未导入，请检查错误明细。")
            except (OSError, ValueError) as exc:
                st.error(f"导入失败：{exc}")
            finally:
                if temp_path is not None:
                    temp_path.unlink(missing_ok=True)

        import_report = st.session_state.get("experience_import_report")
        if import_report:
            st.metric("最近一次成功导入", import_report["imported"])
            if import_report["failed"]:
                st.dataframe(
                    import_report["failed"],
                    hide_index=True,
                    use_container_width=True,
                )

    evidence_choice = st.radio(
        "数据类型",
        ["实际观察反馈（O）", "模拟反馈（S）"],
        horizontal=True,
        key="experience_evidence_choice",
    )
    evidence_class = (
        EvidenceClass.OBSERVED
        if evidence_choice.startswith("实际")
        else EvidenceClass.SYNTHETIC
    )
    all_feedback = feedback_repository.list_feedback()
    selected_feedback = [
        row for row in all_feedback
        if row["evidence_class"] == evidence_class.value
    ]
    customer_ids = sorted({
        row["customer_id"] for row in selected_feedback if row["customer_id"]
    })
    store_ids = sorted({
        row["store_id"] for row in selected_feedback if row["store_id"]
    })

    filter_col1, filter_col2 = st.columns(2)
    with filter_col1:
        customer_choice = st.selectbox(
            "会员筛选",
            ["全部会员", *customer_ids],
            key="experience_customer_filter",
        )
    with filter_col2:
        store_choice = st.selectbox(
            "门店筛选",
            ["全部门店", *store_ids],
            key="experience_store_filter",
        )

    report = analytics.build_dimension_report(
        evidence_class=evidence_class,
        customer_id=None if customer_choice == "全部会员" else customer_choice,
        store_id=None if store_choice == "全部门店" else store_choice,
    )

    metric_cols = st.columns(3)
    metric_cols[0].metric("反馈记录数", report["feedback_count"])
    metric_cols[1].metric("关联会员数", len({
        row["customer_id"] for row in selected_feedback
        if row["customer_id"]
        and (customer_choice == "全部会员" or row["customer_id"] == customer_choice)
        and (store_choice == "全部门店" or row["store_id"] == store_choice)
    }))
    metric_cols[2].metric("数据类型", report["evidence_label"])

    st.subheader("三个消费者体验维度")
    for dimension in report["dimensions"]:
        with st.expander(
            f"{dimension['dimension_id']} · {dimension['dimension_name']}",
            expanded=True,
        ):
            st.caption(dimension["dimension_description"])
            col1, col2, col3 = st.columns(3)
            col1.metric("反馈样本", dimension["feedback_count"])
            col2.metric("已回答题项数", dimension["answered_response_cells"])
            col3.metric(
                "缺失率",
                (
                    f"{dimension['missing_rate']:.1%}"
                    if dimension["missing_rate"] is not None
                    else "暂无数据"
                ),
            )
            st.caption(dimension["dimension_mean_status"])
            item_rows = [
                {
                    "题项": item["item_code"],
                    "研究内容": item["wording"],
                    "回答数": item["response_count"],
                    "缺失数": item["missing_count"],
                    "原始均值": item["mean_raw_score"],
                    **{
                        f"{score}分": item["distribution"][str(score)]
                        for score in range(1, 8)
                    },
                }
                for item in dimension["items"]
            ]
            st.dataframe(item_rows, hide_index=True, use_container_width=True)

    with st.expander("会员反馈明细"):
        filtered_rows = [
            row for row in selected_feedback
            if (customer_choice == "全部会员" or row["customer_id"] == customer_choice)
            and (store_choice == "全部门店" or row["store_id"] == store_choice)
        ]
        if filtered_rows:
            st.dataframe(
                [
                    {
                        "反馈编号": row["feedback_id"],
                        "会员编号": row["customer_id"] or "匿名",
                        "订单编号": row["order_id"] or "未关联",
                        "门店": row["store_id"] or "未填写",
                        "时间": row["occurred_at"],
                        "来源": row["source"],
                        "证据等级": row["evidence_class"],
                        "题项回答数": len(row["item_responses"]),
                    }
                    for row in filtered_rows
                ],
                hide_index=True,
                use_container_width=True,
            )
        else:
            st.info("当前筛选条件下没有反馈记录。")

    with st.expander("研究口径与分析限制"):
        for limitation in report["limitations"]:
            st.write(f"- {limitation}")
        st.write(
            "- 论文中的 Cronbach's alpha 和因子载荷属于研究样本层面的统计结果，"
            "不直接代表当前会员群体的体验得分。"
        )
        st.write(
            "- 当前页面不将反馈分数解释为满意/不满意，也不推断流失原因。"
        )

def main() -> None:
    st.set_page_config(page_title="Coffee Growth Engine", page_icon="☕", layout="wide")
    st.title("☕ Coffee Growth Engine")
    page = st.sidebar.radio(
        "工作空间", ["营销方案", "消费者体验分析"], key="coffee_workspace"
    )
    if page == "消费者体验分析":
        _render_experience_workspace()
        return

    st.header("AI 咖啡营销方案")
    st.write("先由确定性业务规则完成人群、商品和优惠券校验，再生成营销方案。")

    try:
        data = load_campaign_data()
    except ValueError as exc:
        st.error(f"数据加载失败：{exc}")
        st.stop()

    coupon_names = {
        coupon["coupon_id"]: coupon["coupon_name"]
        for coupon in data["coupons.csv"]
    }

    with st.form("campaign_form"):
        goal = st.text_input("活动目标", value="提升复购")
        budget = st.number_input(
            "营销预算（元）",
            min_value=0.0,
            value=1000.0,
            step=100.0,
        )
        target_segment_choice = st.selectbox(
            "目标会员分群",
            ["所有已授权会员", *SEGMENTS],
        )
        redemption_rate = st.slider(
            "预计优惠券核销率",
            min_value=0.0,
            max_value=1.0,
            value=0.3,
            step=0.05,
            help="用于优惠券预算的确定性估算，不是模型预测。",
        )
        coupon_strategy = st.radio(
            "优惠策略",
            [
                "自动筛选可用优惠券",
                "指定优惠券",
                "不使用优惠券",
            ],
            horizontal=True,
        )
        selected_coupon_id = None
        if coupon_strategy == "指定优惠券":
            selected_coupon_id = st.selectbox(
                "选择优惠券",
                list(coupon_names),
                format_func=lambda coupon_id: (
                    f"{coupon_id} - {coupon_names[coupon_id]}"
                ),
            )
        generate_plan = st.checkbox("调用 DeepSeek 生成方案", value=True)
        submitted = st.form_submit_button(
            "计算业务结果并生成方案",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        request = {
            "goal": goal,
            "budget": budget,
            "expected_redemption_rate": redemption_rate,
        }
        if target_segment_choice != "所有已授权会员":
            request["target_segment"] = target_segment_choice
        try:
            context = prepare_campaign_context(
                request,
                data,
                coupon_strategy,
                selected_coupon_id,
            )
        except (TypeError, ValueError) as exc:
            st.error(f"输入或业务数据有误：{exc}")
            st.stop()

        st.session_state["campaign_context"] = context
        st.session_state.pop("marketing_plan", None)
        st.session_state.pop("llm_error", None)
        if generate_plan:
            with st.spinner("正在请求 DeepSeek 并校验方案……"):
                try:
                    st.session_state["marketing_plan"] = (
                        generate_marketing_plan(context)
                    )
                except (LLMServiceError, ValueError) as exc:
                    st.session_state["llm_error"] = str(exc)

    context = st.session_state.get("campaign_context")
    if context:
        _render_business_results(context)
        if "llm_error" in st.session_state:
            st.warning(
                "业务规则计算已完成，但 AI 方案未生成或未通过校验："
                f"{st.session_state['llm_error']}"
            )
            st.info("会员分群、商品推荐和优惠券校验结果仍可查看。")
        elif "marketing_plan" in st.session_state:
            _render_marketing_plan(st.session_state["marketing_plan"])
        else:
            st.info("当前仅显示业务规则结果；提交表单并勾选调用 DeepSeek 可生成方案。")


if __name__ == "__main__":
    main()