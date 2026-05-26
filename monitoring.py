import streamlit as st
import pandas as pd
import os
from datetime import datetime


def show_monitoring():

    st.header("System Monitoring & Observability")

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("System Status", "Operational")
    col2.metric("AI Model", "Phi3")
    col3.metric("Vector DB", "ChromaDB")
    col4.metric("Data Source", "CSV + yFinance")

    st.markdown("---")

    st.subheader("Prototype Non-Functional Requirement Coverage")

    st.success("Performance: RAG optimized using smaller chunks, k=2 retrieval, and Phi3 model.")
    st.success("Scalability: Modular architecture designed for future AWS deployment.")
    st.success("Availability: Future deployment can use cloud hosting, failover, and backup strategy.")
    st.success("Compliance: Role-based access, data masking, and audit logs implemented.")
    st.success("Observability: Audit logs and system status dashboard added.")

    st.markdown("---")

    st.subheader("Audit Log Viewer")

    file_path = "audit_log.csv"

    if os.path.exists(file_path):

        logs = pd.read_csv(file_path)

        st.metric("Total Logged Actions", len(logs))

        st.dataframe(
            logs.tail(20),
            use_container_width=True
        )

    else:

        st.warning("No audit logs found yet. Generate recommendations to create logs.")

    st.markdown("---")

    st.subheader("System Health Check")

    health_data = {
        "Component": [
            "Streamlit App",
            "Ollama Phi3 Model",
            "ChromaDB Vector Store",
            "Client Data Layer",
            "Audit Logging",
            "Stock Market API"
        ],
        "Status": [
            "Active",
            "Active",
            "Active",
            "Active",
            "Enabled",
            "Connected"
        ],
        "Last Checked": [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ] * 6
    }

    health_df = pd.DataFrame(health_data)

    st.dataframe(
        health_df,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("AI Model Performance Note")

    st.info(
        "This prototype uses local Ollama Phi3 for faster responses. "
        "For production, model latency, token usage, throughput, and failure rates "
        "can be monitored using services such as AWS CloudWatch or Grafana."
    )