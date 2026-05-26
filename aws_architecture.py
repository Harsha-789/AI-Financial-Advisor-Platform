import streamlit as st

def show_aws_architecture():

    st.header("AWS Cloud Architecture")

    st.markdown("---")

    st.subheader("AWS Services Used")

    st.write("""
    ### Amazon S3
    - Stores uploaded financial PDFs
    - Maintains portfolio reports
    - Secure document storage

    ### Amazon EC2
    - Hosts Streamlit application
    - Runs AI financial advisor platform

    ### Amazon Bedrock
    - Provides Generative AI capabilities
    - Financial advisory intelligence
    - NLP-based chatbot integration

    ### AWS Lambda
    - Serverless event processing
    - Automated financial workflows

    ### Amazon RDS
    - Stores client portfolio data
    - Risk analysis records
    - Investment information
    """)

    st.markdown("---")

    st.subheader("Cloud Benefits")

    st.success("""
    - Scalable Financial Platform
    - Secure Data Storage
    - AI-Powered Investment Insights
    - Real-Time Analytics
    - Cloud-Based Portfolio Management
    """)

    st.markdown("---")

    st.subheader("Future Enhancements")

    st.info("""
    - Real-time stock market integration
    - Live portfolio tracking
    - AWS SageMaker ML models
    - Multi-user authentication
    - Cloud deployment pipeline
    """)