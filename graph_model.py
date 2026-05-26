import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt


def show_client_graph(client_data):

    st.subheader("Graph Model: Client Relationship Insights")

    client = client_data["Client"]
    risk = client_data["Risk"]
    strategy = client_data["Strategy"]
    goal = client_data["Goal"]

    if risk == "High":
        products = [
            "Equity Funds",
            "Growth Stocks",
            "Sector Funds"
        ]

    elif risk == "Medium":
        products = [
            "Balanced Funds",
            "Index Funds",
            "Hybrid Funds"
        ]

    else:
        products = [
            "Bonds",
            "Debt Funds",
            "Fixed Income"
        ]

    graph = nx.Graph()

    graph.add_node(client)
    graph.add_node(risk)
    graph.add_node(strategy)
    graph.add_node(goal)

    graph.add_edge(client, risk)
    graph.add_edge(client, strategy)
    graph.add_edge(client, goal)

    for product in products:
        graph.add_node(product)
        graph.add_edge(strategy, product)

    fig, ax = plt.subplots(figsize=(10, 6))

    pos = nx.spring_layout(
        graph,
        seed=42
    )

    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_size=2500,
        font_size=9,
        ax=ax
    )

    st.pyplot(fig)

    st.info(
        "This graph shows relationship insights between the client, risk profile, "
        "investment strategy, financial goal, and suitable investment products."
    )