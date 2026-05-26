import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from audit import log_action
from data_layer import load_clients
from anomaly_detection import detect_anomalies
from graph_model import show_client_graph


def mask_name(name):
    name = str(name)

    if len(name) <= 2:
        return name[0] + "*"

    return name[0] + "*" * (len(name) - 2) + name[-1]


def mask_amount(amount):
    return "Restricted"


def show_dashboard():

    st.markdown(
        """
        <style>
        .dashboard-title {
            font-size: 42px;
            font-weight: bold;
            animation: fadeInDown 1s ease-in-out;
        }

        .dashboard-subtitle {
            font-size: 18px;
            color: #94A3B8;
            margin-bottom: 20px;
            animation: fadeIn 1.5s ease-in-out;
        }

        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fadeIn {
            from {opacity: 0;}
            to {opacity: 1;}
        }
        </style>

        <div class="dashboard-title">
            Financial Advisor Dashboard
        </div>

        <div class="dashboard-subtitle">
            Secure portfolio analytics with data layer, anomaly detection, audit logging, predictive recommendations, graph relationship insights, and next-best-action insights
        </div>
        """,
        unsafe_allow_html=True
    )

    df = load_clients()

    role = st.session_state.get("user_role", "Advisor")

    st.info(f"Access Level: {role}")

    if role == "Client":

        client_name = st.session_state.get("client_name", "")

        df = df[
            df["Client"].str.lower() == client_name.lower()
        ]

        st.subheader("My Portfolio Dashboard")

        if df.empty:
            st.error("No portfolio found for this client.")
            return

    else:

        search_client = st.text_input("Search Client")

        if search_client:
            df = df[
                df["Client"].str.contains(
                    search_client,
                    case=False,
                    na=False
                )
            ]

    if role == "Compliance":
        secure_df = df.copy()
        secure_df["Client"] = secure_df["Client"].apply(mask_name)
        secure_df["Income"] = secure_df["Income"].apply(mask_amount)
        secure_df["Investment"] = secure_df["Investment"].apply(mask_amount)
    else:
        secure_df = df.copy()

    st.markdown("---")

    st.subheader("Individual Client Dashboard")

    if len(df) == 0:
        st.error("No client found. Please search with a valid client name.")
        return

    selected_client = st.selectbox(
        "Select Client",
        df["Client"].unique()
    )

    client_data = df[df["Client"] == selected_client].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Age", client_data["Age"])

    if role == "Compliance":
        col2.metric("Income", "Restricted")
        col3.metric("Investment", "Restricted")
    else:
        col2.metric("Income", f"${client_data['Income']:,.0f}")
        col3.metric("Investment", f"${client_data['Investment']:,.0f}")

    col4.metric("Return", f"{client_data['Portfolio_Return']}%")

    if role == "Compliance":
        st.write(f"**Client:** {mask_name(client_data['Client'])}")
    else:
        st.write(f"**Client:** {client_data['Client']}")

    st.write(f"**Risk Profile:** {client_data['Risk']}")
    st.write(f"**Investment Strategy:** {client_data['Strategy']}")
    st.write(f"**Financial Goal:** {client_data['Goal']}")

    st.markdown("---")

    st.subheader("Client 360 Summary")

    if role == "Compliance":
        display_name = mask_name(selected_client)
        income_text = "restricted"
        investment_text = "restricted"
    else:
        display_name = selected_client
        income_text = f"${client_data['Income']:,.0f}"
        investment_text = f"${client_data['Investment']:,.0f}"

    st.info(
        f"""
        {display_name} is a {client_data['Age']}-year-old client with a
        {client_data['Risk']} risk profile.

        Annual income: {income_text}

        Current investment value: {investment_text}

        Current investment strategy: {client_data['Strategy']}

        Financial goal: {client_data['Goal']}

        Current portfolio return: {client_data['Portfolio_Return']}%

        Advisor focus: review portfolio performance, risk exposure, and goal alignment.
        """
    )

    if client_data["Age"] >= 55:
        st.warning(
            "Life-event signal detected: client may require retirement planning support."
        )

    elif client_data["Goal"] in ["Children Education", "Retirement", "Stable Income"]:
        st.info(
            f"Life-event goal detected: {client_data['Goal']}. Advisor should align portfolio strategy accordingly."
        )

    st.markdown("---")

    st.subheader("Scenario Simulation")

    market_change = st.slider(
        "Simulate Market Change (%)",
        -20,
        20,
        0
    )

    simulated_value = client_data["Investment"] * (1 + market_change / 100)

    col5, col6 = st.columns(2)

    if role == "Compliance":
        col5.metric("Current Portfolio Value", "Restricted")
        col6.metric("Simulated Portfolio Value", "Restricted")
    else:
        col5.metric(
            "Current Portfolio Value",
            f"${client_data['Investment']:,.0f}"
        )

        col6.metric(
            "Simulated Portfolio Value",
            f"${simulated_value:,.0f}"
        )

    if market_change < 0:
        st.warning(
            "Negative market scenario detected. Advisor may consider defensive allocation or diversification."
        )
    elif market_change > 0:
        st.success(
            "Positive market scenario detected. Advisor may review growth opportunities."
        )
    else:
        st.info(
            "Neutral scenario selected. Portfolio value remains unchanged."
        )

    st.markdown("---")

    st.subheader("Predictive Recommendation")

    predicted_return = client_data["Portfolio_Return"] + (market_change * 0.25)

    col_pred1, col_pred2 = st.columns(2)

    col_pred1.metric(
        "Current Return",
        f"{client_data['Portfolio_Return']}%"
    )

    col_pred2.metric(
        "Predicted Return",
        f"{predicted_return:.2f}%"
    )

    if predicted_return >= 15:

        predictive_action = (
            "Predicted Outlook: Strong. The portfolio may perform well under the selected market scenario. "
            "Recommendation: Continue growth-focused strategy while monitoring concentration risk."
        )

        st.success(predictive_action)

    elif predicted_return >= 8:

        predictive_action = (
            "Predicted Outlook: Moderate. The portfolio may remain stable under the selected scenario. "
            "Recommendation: Maintain diversification and review allocation periodically."
        )

        st.info(predictive_action)

    else:

        predictive_action = (
            "Predicted Outlook: At Risk. The portfolio may underperform under the selected market scenario. "
            "Recommendation: Consider rebalancing toward safer assets and reducing high-risk exposure."
        )

        st.warning(predictive_action)

    log_action(
        role,
        selected_client,
        client_data["Risk"],
        predictive_action
    )

    st.caption("Audit log recorded for predictive recommendation.")

    st.markdown("---")

    st.subheader("Client-Specific Recommendation")

    if client_data["Risk"] == "High":
        recommendation_action = (
            "This client has a high-risk profile. Suggested action: monitor volatility and consider partial diversification."
        )
        st.warning(recommendation_action)

    elif client_data["Risk"] == "Medium":
        recommendation_action = (
            "This client has a balanced profile. Suggested action: maintain diversified allocation and review quarterly."
        )
        st.info(recommendation_action)

    else:
        recommendation_action = (
            "This client has a conservative profile. Suggested action: focus on capital preservation and stable income."
        )
        st.success(recommendation_action)

    log_action(
        role,
        selected_client,
        client_data["Risk"],
        recommendation_action
    )

    st.caption("Audit log recorded for this recommendation.")

    st.markdown("---")

    st.subheader("Product Suitability Mapping")

    if client_data["Risk"] == "High":
        st.info(
            "Suitable products: equity funds, growth stocks, sector funds, and long-term wealth creation instruments."
        )

    elif client_data["Risk"] == "Medium":
        st.info(
            "Suitable products: balanced funds, diversified mutual funds, index funds, and hybrid investment products."
        )

    else:
        st.info(
            "Suitable products: bonds, fixed-income funds, debt mutual funds, and stable income products."
        )

    st.markdown("---")

    show_client_graph(client_data)

    st.markdown("---")

    st.subheader("Cross-Sell / Upsell Opportunity")

    if client_data["Goal"] in ["Wealth Growth", "High Returns", "Wealth Creation", "Long-Term Growth"]:
        st.success(
            "Opportunity identified: suggest growth-oriented investment products or premium advisory services."
        )

    elif client_data["Goal"] in ["Retirement", "Stable Income"]:
        st.info(
            "Opportunity identified: suggest retirement planning, fixed-income products, or income protection solutions."
        )

    else:
        st.info(
            "Opportunity identified: suggest goal-based financial planning and portfolio review services."
        )

    st.markdown("---")

    st.subheader("Anomaly Detection")

    anomalies = detect_anomalies(df)

    if len(anomalies) > 0:

        anomaly_df = pd.DataFrame(anomalies)

        if role == "Compliance":
            anomaly_df["Client"] = anomaly_df["Client"].apply(mask_name)

        st.warning(
            f"{len(anomalies)} anomaly/anomalies detected in portfolio data."
        )

        st.dataframe(
            anomaly_df,
            use_container_width=True
        )

    else:

        st.success(
            "No major portfolio anomalies detected."
        )

    st.markdown("---")

    st.subheader("Client Portfolio Data")

    st.dataframe(
        secure_df,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Portfolio Health Status")

    def portfolio_health(row):
        if row["Portfolio_Return"] >= 15 and row["Risk"] == "High":
            return "Excellent"
        elif row["Portfolio_Return"] >= 8:
            return "Good"
        else:
            return "Needs Review"

    df["Portfolio_Health"] = df.apply(portfolio_health, axis=1)

    health_df = df[[
        "Client",
        "Risk",
        "Portfolio_Return",
        "Portfolio_Health"
    ]].copy()

    if role == "Compliance":
        health_df["Client"] = health_df["Client"].apply(mask_name)

    st.dataframe(
        health_df,
        use_container_width=True
    )

    st.markdown("---")

    total_clients = len(df)
    total_investment = df["Investment"].sum()
    avg_return = df["Portfolio_Return"].mean()
    high_risk_clients = len(df[df["Risk"] == "High"])

    col7, col8, col9, col10 = st.columns(4)

    col7.metric("Total Clients", total_clients)

    if role == "Compliance":
        col8.metric("Total Investment", "Restricted")
    else:
        col8.metric("Total Investment", f"${total_investment:,.0f}")

    col9.metric("Average Portfolio Return", f"{avg_return:.2f}%")
    col10.metric("High Risk Clients", high_risk_clients)

    st.markdown("---")

    st.subheader("Risk Distribution")

    risk_counts = df["Risk"].value_counts()

    fig1, ax1 = plt.subplots()
    ax1.pie(
        risk_counts,
        labels=risk_counts.index,
        autopct="%1.1f%%"
    )
    _ = ax1.axis("equal")
    st.pyplot(fig1)

    st.markdown("---")

    st.subheader("Investment Strategy Distribution")

    strategy_counts = df["Strategy"].value_counts()

    fig2, ax2 = plt.subplots()
    ax2.bar(
        strategy_counts.index,
        strategy_counts.values
    )
    ax2.set_xlabel("Strategy")
    ax2.set_ylabel("Number of Clients")
    st.pyplot(fig2)

    st.markdown("---")

    st.subheader("Portfolio Return Analysis")

    fig3, ax3 = plt.subplots()
    fig3.set_size_inches(10, 4)

    ax3.plot(
        df["Client"],
        df["Portfolio_Return"],
        marker="o"
    )

    ax3.set_xlabel("Client")
    ax3.set_ylabel("Portfolio Return (%)")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig3)

    st.markdown("---")

    st.header("Advisor Insights")

    if high_risk_clients > total_clients * 0.5:
        st.warning(
            "Large number of clients have high-risk portfolios. Review diversification strategies."
        )
    else:
        st.success(
            "Client portfolio distribution appears balanced."
        )

    if avg_return < 8:
        st.warning(
            "Average portfolio return is below expected threshold."
        )
    else:
        st.success(
            "Portfolio returns are performing well."
        )

    st.markdown("---")

    st.header("Next Best Action Recommendations")

    for _, row in df.iterrows():

        client = row["Client"]
        age = row["Age"]
        risk = row["Risk"]
        portfolio_return = row["Portfolio_Return"]
        goal = row["Goal"]

        if role == "Compliance":
            display_client = mask_name(client)
        else:
            display_client = client

        st.subheader(display_client)

        if risk == "High" and portfolio_return < 10:
            action = (
                f"{display_client} has a high-risk portfolio with lower returns. Suggested action: diversify investments into balanced funds."
            )
            st.warning(action)

        elif risk == "High" and portfolio_return >= 15:
            action = (
                f"{display_client} is performing well with aggressive investments. Suggested action: continue growth-focused strategy while monitoring volatility."
            )
            st.success(action)

        elif risk == "High":
            action = (
                f"{display_client} has a high-risk portfolio with moderate returns. Suggested action: monitor volatility and consider partial diversification."
            )
            st.warning(action)

        elif risk == "Medium":
            action = (
                f"{display_client} has a balanced portfolio. Suggested action: maintain diversification and review quarterly."
            )
            st.info(action)

        elif risk == "Low" and age >= 55:
            action = (
                f"{display_client} is nearing retirement with a conservative strategy. Suggested action: prioritize capital preservation and stable income."
            )
            st.success(action)

        else:
            action = (
                f"{display_client} has a stable portfolio profile. Suggested action: continue periodic portfolio reviews."
            )
            st.info(action)

        log_action(
            role,
            client,
            risk,
            action
        )

        if goal in ["Retirement", "Stable Income"]:
            st.info(
                "Additional note: align investment strategy with income stability and retirement readiness."
            )