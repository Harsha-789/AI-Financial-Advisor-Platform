import streamlit as st
import matplotlib.pyplot as plt
from report_generator import generate_report


def show_recommendation():

    st.header("Portfolio Recommendation Engine")

    age = st.number_input(
        "Enter Age",
        min_value=18,
        max_value=100,
        value=25
    )

    income = st.number_input(
        "Annual Income",
        min_value=0
    )

    investment = st.number_input(
        "Investment Amount",
        min_value=0
    )

    risk = st.selectbox(
        "Risk Tolerance",
        ["Low", "Medium", "High"]
    )

    goal = st.selectbox(
        "Financial Goal",
        [
            "Retirement",
            "Wealth Growth",
            "Capital Preservation",
            "Children Education",
            "Stable Income",
            "High Returns",
            "Wealth Creation",
            "Long-Term Growth"
        ]
    )

    if st.button("Generate Recommendation"):

        if risk == "Low":

            profile = "Conservative Investor"
            stocks = 30
            bonds = 50
            cash = 20

            advice = (
                "Focus on stable investments, fixed income assets, and diversified portfolios."
            )

            risk_message = (
                "Lower stock exposure reduces portfolio volatility."
            )

        elif risk == "Medium":

            profile = "Balanced Investor"
            stocks = 60
            bonds = 30
            cash = 10

            advice = (
                "Maintain a balanced portfolio with moderate exposure to equities and bonds."
            )

            risk_message = (
                "Moderate risk provides balanced returns and stability."
            )

        else:

            profile = "Aggressive Investor"
            stocks = 80
            bonds = 15
            cash = 5

            advice = (
                "You can consider higher equity exposure for long-term growth opportunities."
            )

            risk_message = (
                "High stock exposure may increase portfolio volatility."
            )

        st.subheader("Investor Profile")
        st.success(f"Profile: {profile}")

        st.subheader("Recommended Portfolio Allocation")

        st.write(f"Stocks: {stocks}%")
        st.write(f"Bonds: {bonds}%")
        st.write(f"Cash: {cash}%")

        labels = ["Stocks", "Bonds", "Cash"]
        sizes = [stocks, bonds, cash]

        fig, ax = plt.subplots()
        ax.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%"
        )
        _ = ax.axis("equal")

        st.pyplot(fig)

        st.subheader("Advisor Suggestions")
        st.info(advice)

        st.subheader("Risk Analysis")

        if stocks > 70:
            st.warning(risk_message)
        else:
            st.success(risk_message)

        st.markdown("---")

        st.subheader("Life Event Detection")

        if age >= 55 or goal == "Retirement":
            st.warning(
                "Potential retirement planning event detected. Suggested action: review fixed-income exposure and withdrawal planning."
            )

        elif goal == "Children Education":
            st.info(
                "Education planning goal detected. Suggested action: maintain medium-term stable growth allocation."
            )

        elif goal in ["Wealth Growth", "High Returns", "Wealth Creation", "Long-Term Growth"]:
            st.success(
                "Growth-oriented goal detected. Suggested action: evaluate equity-oriented opportunities based on risk profile."
            )

        else:
            st.info(
                "Goal-based planning detected. Suggested action: review allocation according to financial objective."
            )

        st.markdown("---")

        st.subheader("Product Suitability Mapping")

        if risk == "Low":
            st.info(
                "Suitable products: bonds, fixed income funds, debt mutual funds, and capital preservation products."
            )

        elif risk == "Medium":
            st.info(
                "Suitable products: balanced funds, index funds, hybrid mutual funds, and diversified portfolios."
            )

        else:
            st.info(
                "Suitable products: equity funds, sector funds, growth stocks, and long-term wealth creation instruments."
            )

        st.markdown("---")

        st.subheader("Cross-Sell / Upsell Opportunity")

        if goal in ["Wealth Growth", "High Returns", "Wealth Creation", "Long-Term Growth"]:
            st.success(
                "Opportunity identified: suggest growth-focused advisory services or premium portfolio review."
            )

        elif goal in ["Retirement", "Stable Income"]:
            st.info(
                "Opportunity identified: suggest retirement planning, income protection, or stable income products."
            )

        else:
            st.info(
                "Opportunity identified: suggest goal-based financial planning services."
            )

        st.markdown("---")

        generate_report(
            profile,
            stocks,
            bonds,
            cash,
            risk_message
        )

        with open("financial_report.pdf", "rb") as file:

            st.download_button(
                label="Download Financial Report",
                data=file,
                file_name="financial_report.pdf",
                mime="application/pdf"
            )