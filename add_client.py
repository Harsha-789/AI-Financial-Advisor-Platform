import streamlit as st
import pandas as pd
import os


def show_add_client():

    st.header("Add New Client")

    file_path = "data/clients.csv"

    client = st.text_input("Client Name")
    age = st.number_input("Age", min_value=18, max_value=100, value=30)
    income = st.number_input("Annual Income", min_value=0, value=500000)
    investment = st.number_input("Investment Amount", min_value=0, value=100000)

    risk = st.selectbox(
        "Risk Profile",
        ["Low", "Medium", "High"]
    )

    portfolio_return = st.number_input(
        "Portfolio Return (%)",
        min_value=-50.0,
        max_value=100.0,
        value=8.0
    )

    strategy = st.selectbox(
        "Investment Strategy",
        ["Conservative", "Balanced", "Aggressive"]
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
            "Wealth Creation"
        ]
    )

    if st.button("Add Client"):

        if client.strip() == "":
            st.error("Please enter client name.")
            return

        new_client = pd.DataFrame(
            [[
                client,
                age,
                income,
                investment,
                risk,
                portfolio_return,
                strategy,
                goal
            ]],
            columns=[
                "Client",
                "Age",
                "Income",
                "Investment",
                "Risk",
                "Portfolio_Return",
                "Strategy",
                "Goal"
            ]
        )

        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            df = pd.concat([df, new_client], ignore_index=True)
        else:
            df = new_client

        df.to_csv(file_path, index=False)

        st.success(f"{client} added successfully.")

        st.subheader("Updated Client Data")
        st.dataframe(df, use_container_width=True)