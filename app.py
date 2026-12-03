
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Smart Investment Robo Advisor")
st.write(
    "Welcome! This application helps you understand "
    "your investment risk profile and explore sample portfolios."
)

st.divider()

# --------------------------------
# RISK PROFILE ASSESSMENT
# --------------------------------

st.header("1. Investor Information")

age = st.number_input(
    "Enter your age",
    min_value=18,
    max_value=100,
    value=25
)

investment_goal = st.selectbox(
    "What is your main investment goal?",
    [
        "Long-term wealth creation",
        "Short-term savings",
        "Retirement planning",
        "Capital preservation"
    ]
)

investment_period = st.selectbox(
    "How long do you plan to invest?",
    ["1-3 years", "3-5 years", "5-10 years", "More than 10 years"]
)

risk_tolerance = st.selectbox(
    "How would you react if your investment lost 15% of its value?",
    [
        "Sell my investment immediately",
        "Wait and observe",
        "Continue investing"
    ]
)

experience = st.selectbox(
    "What is your investment experience?",
    ["Beginner", "Intermediate", "Experienced"]
)

emergency_fund = st.radio(
    "Do you have an emergency fund?",
    ["Yes", "No"]
)

# --------------------------------
# RISK ASSESSMENT LOGIC
# --------------------------------

def calculate_risk(age, investment_period, risk_tolerance,
                   experience, emergency_fund):

    score = 0

    if age < 35:
        score += 2
    elif age < 55:
        score += 1

    if investment_period == "More than 10 years":
        score += 2
    elif investment_period in ["5-10 years", "3-5 years"]:
        score += 1

    if risk_tolerance == "Continue investing":
        score += 2
    elif risk_tolerance == "Wait and observe":
        score += 1

    if experience == "Experienced":
        score += 2
    elif experience == "Intermediate":
        score += 1

    if emergency_fund == "No":
        score -= 1

    if score <= 3:
        return "Conservative"

    elif score <= 6:
        return "Moderate"

    else:
        return "Aggressive"


if st.button("Calculate My Risk Profile", type="primary"):

    profile = calculate_risk(
        age,
        investment_period,
        risk_tolerance,
        experience,
        emergency_fund
    )

    st.session_state["profile"] = profile

# --------------------------------
# PORTFOLIO RECOMMENDATION
# --------------------------------

if "profile" in st.session_state:

    profile = st.session_state["profile"]

    st.divider()
    st.header("2. Your Investment Profile")

    st.success(f"Your estimated risk profile is: {profile}")

    portfolios = {

        "Conservative": {
            "Cash / Savings": 20,
            "Bonds": 55,
            "Equity Funds": 20,
            "Gold": 5
        },

        "Moderate": {
            "Cash / Savings": 10,
            "Bonds": 35,
            "Equity Funds": 45,
            "Gold": 10
        },

        "Aggressive": {
            "Cash / Savings": 5,
            "Bonds": 15,
            "Equity Funds": 70,
            "Gold": 10
        }
    }

    portfolio = portfolios[profile]

    st.write("### Suggested Sample Asset Allocation")

    df = pd.DataFrame({
        "Asset Class": list(portfolio.keys()),
        "Allocation (%)": list(portfolio.values())
    })

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            df,
            names="Asset Class",
            values="Allocation (%)",
            hole=0.4,
            title="Portfolio Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    # --------------------------------
    # INVESTMENT CALCULATOR
    # --------------------------------

    st.divider()
    st.header("3. Investment Calculator")

    currency = st.selectbox(
        "Select Currency",
        ["PKR", "USD", "EUR", "GBP"]
    )

    initial_investment = st.number_input(
        "Initial Investment",
        min_value=0,
        value=50000,
        step=5000
    )

    monthly_investment = st.number_input(
        "Monthly Investment",
        min_value=0,
        value=5000,
        step=500
    )

    years = st.slider(
        "Investment Duration (Years)",
        1,
        40,
        10
    )

    return_rates = {
        "Conservative": 5.0,
        "Moderate": 7.0,
        "Aggressive": 9.0
    }

    expected_return = st.number_input(
        "Assumed Annual Return (%)",
        min_value=0.0,
        max_value=25.0,
        value=return_rates[profile],
        step=0.5
    )

    # --------------------------------
    # FUTURE VALUE CALCULATION
    # --------------------------------

    def calculate_future_value(
        initial,
        monthly,
        annual_return,
        years
    ):

        months = years * 12

        monthly_rate = (
            (1 + annual_return / 100) ** (1 / 12)
        ) - 1

        initial_value = initial * (
            (1 + monthly_rate) ** months
        )

        if monthly_rate == 0:
            monthly_value = monthly * months

        else:
            monthly_value = monthly * (
                ((1 + monthly_rate) ** months - 1)
                / monthly_rate
            )

        return initial_value + monthly_value

    if st.button("Calculate Investment Growth"):

        future_value = calculate_future_value(
            initial_investment,
            monthly_investment,
            expected_return,
            years
        )

        total_investment = (
            initial_investment
            + monthly_investment * years * 12
        )

        profit = future_value - total_investment

        st.subheader("Investment Results")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Estimated Future Value",
            f"{currency} {future_value:,.2f}"
        )

        c2.metric(
            "Total Contributions",
            f"{currency} {total_investment:,.2f}"
        )

        c3.metric(
            "Estimated Growth",
            f"{currency} {profit:,.2f}"
        )

        # Investment growth chart

        projection = []

        for year in range(years + 1):

            value = calculate_future_value(
                initial_investment,
                monthly_investment,
                expected_return,
                year
            )

            contribution = (
                initial_investment
                + monthly_investment * year * 12
            )

            projection.append({
                "Year": year,
                "Portfolio Value": value,
                "Total Contributions": contribution
            })

        projection_df = pd.DataFrame(projection)

        chart = px.line(
            projection_df,
            x="Year",
            y=["Portfolio Value", "Total Contributions"],
            markers=True,
            title="Investment Growth Projection"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

# --------------------------------
# INVESTMENT EDUCATION
# --------------------------------

st.divider()

st.header("4. Investment Tips")

st.markdown("""
- Diversify your investments across different asset classes.
- Maintain an emergency fund.
- Understand investment risks before investing.
- Review your portfolio regularly.
- Consider your financial goals and investment duration.
""")

# --------------------------------
# DISCLAIMER
# --------------------------------

st.divider()

st.warning("""
**Financial Disclaimer**

This application is an educational investment robo-advisor
prototype. It does not provide regulated or personalized
financial advice and does not execute actual investments.

All portfolio allocations and return assumptions are
hypothetical. Actual investment returns may be negative.
Consult a qualified financial professional before making
investment decisions.
""")

st.caption("Smart Investment Robo Advisor | Built with Streamlit")


    
     
   
    

       
