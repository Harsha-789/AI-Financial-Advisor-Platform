def detect_anomalies(df):

    anomalies = []

    avg_investment = df["Investment"].mean()

    for _, row in df.iterrows():

        client = row["Client"]
        risk = row["Risk"]
        investment = row["Investment"]
        portfolio_return = row["Portfolio_Return"]

        if portfolio_return < 3:

            anomalies.append({
                "Client": client,
                "Anomaly Type": "Low Portfolio Return",
                "Details": "Portfolio return is below 3%.",
                "Suggested Action": "Review allocation and underperforming assets."
            })

        if risk == "High" and portfolio_return < 8:

            anomalies.append({
                "Client": client,
                "Anomaly Type": "High Risk with Low Return",
                "Details": "Client has high risk but low return.",
                "Suggested Action": "Rebalance portfolio and reduce volatile exposure."
            })

        if investment > avg_investment * 2:

            anomalies.append({
                "Client": client,
                "Anomaly Type": "Unusually Large Investment",
                "Details": "Investment is significantly above average.",
                "Suggested Action": "Monitor concentration risk and ensure diversification."
            })

        if risk == "Low" and portfolio_return > 18:

            anomalies.append({
                "Client": client,
                "Anomaly Type": "Conservative Client with High Return",
                "Details": "Low-risk client has unusually high return.",
                "Suggested Action": "Verify portfolio allocation and risk classification."
            })

    return anomalies