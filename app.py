
import streamlit as st
from core_engine import intelligent_compare, get_intelligent_insight

st.set_page_config(page_title="Tax Intelligence SaaS", layout="centered")

st.title("💰 Smart Tax Optimization System")
st.write("Compare income scenarios and understand tax impact intelligently.")

st.subheader("Scenario Inputs")

income_a = st.number_input("Enter Scenario A Income", min_value=0.0, step=1000.0)
income_b = st.number_input("Enter Scenario B Income", min_value=0.0, step=1000.0)

if st.button("Compare Scenarios"):

    result = intelligent_compare(income_a, income_b)

    st.subheader("📊 Results Dashboard")

    # ================= INPUT SUMMARY =================
    st.markdown("## 🧾 Input Summary")

    col0, col1 = st.columns(2)

    with col0:
        st.info(f"Scenario A Income: {income_a}")

    with col1:
        st.info(f"Scenario B Income: {income_b}")

    # ================= SCENARIO CARDS =================
    st.markdown("## 📊 Scenario Comparison")

    col2, col3 = st.columns(2)

    with col2:
        st.markdown("### 🟦 Scenario A")
        st.metric("Income", result["scenario_a"]["income"])
        st.metric("Tax", result["scenario_a"]["tax"])
        st.metric("Net Income", result["scenario_a"]["net_income"])

    with col3:
        st.markdown("### 🟩 Scenario B")
        st.metric("Income", result["scenario_b"]["income"])
        st.metric("Tax", result["scenario_b"]["tax"])
        st.metric("Net Income", result["scenario_b"]["net_income"])

    # ================= DECISION =================
    st.markdown("## 🎯 Decision")

    st.success(result["decision"])

    # ================= INTELLIGENCE LAYER =================
    st.markdown("## 🧠 Intelligence Insights")

    insight_a = get_intelligent_insight(income_a)
    insight_b = get_intelligent_insight(income_b)

    col4, col5 = st.columns(2)

    with col4:
        st.markdown("### Insight A")
        st.write(f"Efficiency: {insight_a['efficiency']}% ")
        for i in insight_a["insights"]:
            st.markdown(f"- {i}")

    with col5:
        st.markdown("### Insight B")
        st.write(f"Efficiency: {insight_b['efficiency']}% ")
        for i in insight_b["insights"]:
            st.markdown(f"- {i}")
