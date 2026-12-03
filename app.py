"""Streamlit interface for the integrated capstone decision system."""

import os

import streamlit as st

from ai_risk import call_purdue_genai, exact_prompt, requires_review_hold, validate_model_output
from capstone_engine import FROZEN_DCF_PER_SHARE, FROZEN_DOWNSIDE_PER_SHARE, MARKET_PRICE, evaluate_system


st.set_page_config(page_title="Tesla-Informed Meridian Decision System", layout="wide")
st.title("Tesla-Informed Meridian Decision System")
st.caption("Education only; not investment advice. The analysis and decision remain the student's responsibility.")
st.info("AI use: Codex supported development. This app includes a guarded generative-AI risk-extraction workflow; no unvalidated AI output changes a financial decision.")

with st.sidebar:
    st.header("Corporate inputs")
    intrinsic = st.number_input("Tesla intrinsic value per share ($)", min_value=1.0, value=float(FROZEN_DCF_PER_SHARE))
    downside = st.number_input("Tesla downside value per share ($)", min_value=1.0, value=float(FROZEN_DOWNSIDE_PER_SHARE))
    market_price = st.number_input("Tesla market reference price per share ($)", min_value=1.0, value=float(MARKET_PRICE))
    st.caption("Frozen Project 1 market-price input: $354.81 on 2026-09-30")

st.subheader("Optional guarded AI risk review")
source_citation = st.text_input("Source citation", placeholder="Tesla 2026 10-K, page X")
source_excerpt = st.text_area("Source excerpt", placeholder="Paste a short, source-cited excerpt for review.")
raw_output = st.text_area("AI JSON output or documented manual fallback", placeholder='{"label":"margin","severity":"medium","evidence":"...","source_citation":"..."}')
confirmed = st.checkbox("I reviewed the source and confirm a validated high-severity flag should impose a hold.")

if st.button("Run Purdue GenAI Studio extraction", disabled=not (source_citation and source_excerpt)):
    try:
        raw_output = call_purdue_genai(source_excerpt, source_citation, os.environ.get("GENAI_MODEL"))
        st.session_state["generated_ai_output"] = raw_output
    except Exception as error:
        st.error(f"API route unavailable: {error}. Use the documented manual fallback below.")

if "generated_ai_output" in st.session_state:
    raw_output = st.session_state["generated_ai_output"]
    st.code(raw_output, language="json")

review_hold = False
if raw_output:
    try:
        extraction = validate_model_output(raw_output, source_citation)
        review_hold = requires_review_hold(extraction, confirmed)
        st.success(f"Validated AI output: {extraction.label} / {extraction.severity}. Review hold: {review_hold}.")
        with st.expander("Reproducible prompt"):
            st.code(exact_prompt(source_excerpt, source_citation))
    except ValueError as error:
        st.error(f"Rejected AI output: {error}")

result = evaluate_system(
    intrinsic_value=intrinsic,
    downside_value=downside,
    market_price=market_price,
    ai_review_hold=review_hold,
)
left, right = st.columns(2)
with left:
    st.subheader("Corporate guard")
    st.metric("DCF upside", f"{result.corporate.upside:.1%}")
    st.write(result.corporate.reason)
    st.write(f"TSLA cap passed to portfolio engine: **{result.tsla_cap:.0%}**")
with right:
    st.subheader("Portfolio outcome")
    if result.portfolio.feasible:
        st.json({key: f"{value:.0%}" for key, value in result.portfolio.weights.items()})
        st.write(f"Expected return: {result.portfolio.expected_return:.2%}; volatility: {result.portfolio.volatility:.2%}; reserve: {result.portfolio.reserve_weight:.0%}.")
    else:
        st.error(result.portfolio.reason)

st.subheader("Committee recommendations for displayed inputs")
st.write(f"**Action:** {result.action_recommendation}")
st.write(f"**System use:** {result.system_recommendation}")
