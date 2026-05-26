import streamlit as st


def show_architecture():

    st.header("System Architecture")

    st.markdown("---")

    st.subheader("AI Financial Advisor Workflow")

    st.code("""

        User Interaction
                ↓
        Streamlit Frontend
                ↓
        AI Financial Modules
        ├── AI Chatbot
        ├── Recommendation Engine
        ├── Risk Analyzer
        ├── Dashboard Analytics
        └── RAG PDF Analyzer
                ↓
        Ollama LLM Processing
                ↓
        Vector Database (ChromaDB)
                ↓
        Financial Insights Generation
                ↓
        AWS Cloud Services
        ├── Amazon S3
        ├── Amazon EC2
        ├── AWS Lambda
        ├── Amazon RDS
        └── Amazon Bedrock

    """)

    st.markdown("---")

    st.subheader("Project Modules")

    st.success("""
    ✔ AI Chatbot

    ✔ Portfolio Recommendation System

    ✔ Risk Analysis Engine

    ✔ Financial Dashboard

    ✔ RAG-based PDF Intelligence

    ✔ AWS Cloud Architecture

    ✔ Data Visualization & Analytics
    """)

    st.markdown("---")

    st.subheader("Technology Stack")

    st.info("""
    Frontend:
    - Streamlit

    Backend:
    - Python

    AI/ML:
    - Ollama
    - LangChain
    - ChromaDB

    Visualization:
    - Matplotlib
    - Pandas

    Cloud:
    - AWS Services
    """)