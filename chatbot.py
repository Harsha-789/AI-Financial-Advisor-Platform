import streamlit as st
import ollama


def show_chatbot():

    st.header("Advisor AI Chat Assistant")

    # Store chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input(
        "Ask about investments, portfolios, or financial risks..."
    )

    if prompt:

        # Store user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate AI response
        with st.spinner("Advisor AI is analyzing..."):

            response = ollama.chat(
                model="llama3",
                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are an intelligent financial advisor AI assistant.

                        Your responsibilities:
                        - Analyze investment portfolios
                        - Explain financial risks
                        - Suggest diversification strategies
                        - Provide compliance-aware recommendations
                        - Help advisors make better financial decisions

                        Keep responses professional, clear, and concise.
                        """
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            ai_response = response["message"]["content"]

        # Store AI response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": ai_response
            }
        )

        # Display AI response
        with st.chat_message("assistant"):
            st.markdown(ai_response)