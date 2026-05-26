import streamlit as st

from login import login
from dashboard import show_dashboard
from add_client import show_add_client
from chatbot import show_chatbot
from rag import show_rag
from recommendation import show_recommendation
from stocks import show_stocks
from aws_architecture import show_aws_architecture
from architecture import show_architecture
from monitoring import show_monitoring

st.set_page_config(
    page_title="AI Financial Advisor",
    page_icon="💰",
    layout="wide"
)


# Global UI Styling and Animations
st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #0F172A,
            #111827,
            #1E293B
        );
        color: white;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #111827,
            #1E293B
        );
    }

    section[data-testid="stSidebar"] * {
        animation: fadeIn 1s ease-in-out;
    }

    div[data-testid="metric-container"] {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        padding: 15px;
        border-radius: 18px;
        backdrop-filter: blur(10px);
        transition: 0.3s;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    }

    div[data-testid="metric-container"]:hover {
        transform: scale(1.03);
        box-shadow: 0px 6px 25px rgba(59,130,246,0.5);
    }

    .stButton>button {
        border-radius: 12px;
        transition: 0.3s;
        background: linear-gradient(
            90deg,
            #2563EB,
            #3B82F6
        );
        color: white;
        border: none;
        font-weight: bold;
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0px 0px 15px #3B82F6;
    }

    .stTextInput>div>div>input {
        border-radius: 12px;
    }

    .stSelectbox>div>div {
        border-radius: 12px;
    }

    .block-container {
        animation: fadeIn 0.8s ease-in-out;
    }

    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


if not st.session_state.logged_in:
    login()
    st.stop()


st.title("AI Financial Advisor Platform")


st.sidebar.title("Navigation")

role = st.session_state.get(
    "user_role",
    "Advisor"
)


if role == "Advisor":

    page = st.sidebar.radio(
        "Go To",
        [
            "Dashboard",
            "Add Client",
            "AI Chatbot",
            "RAG PDF Analyzer",
            "Portfolio Recommendation",
            "Stock Market Tracker",
            "AWS Architecture",
            "System Architecture",
            "System Monitoring"
        ]
    )

elif role == "Compliance":

    page = st.sidebar.radio(
        "Go To",
        [
            "Dashboard",
            "RAG PDF Analyzer",
            "Stock Market Tracker",
            "AWS Architecture",
            "System Architecture",
            "System Monitoring"
        ]
    )

else:

    page = st.sidebar.radio(
        "Go To",
        [
            "My Dashboard",
            "Stock Market Tracker",
            "Portfolio Recommendation"
        ]
    )


st.sidebar.markdown("---")

st.sidebar.success(
    f"Logged in as: {role}"
)

if role == "Client":

    st.sidebar.info(
        f"Client: {st.session_state.client_name}"
    )


if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.client_name = None

    st.rerun()


if page == "Dashboard":

    show_dashboard()


elif page == "My Dashboard":

    show_dashboard()


elif page == "Add Client":

    show_add_client()


elif page == "AI Chatbot":

    show_chatbot()


elif page == "RAG PDF Analyzer":

    show_rag()


elif page == "Portfolio Recommendation":

    show_recommendation()


elif page == "Stock Market Tracker":

    show_stocks()


elif page == "AWS Architecture":

    show_aws_architecture()


elif page == "System Architecture":

    show_architecture()
elif page == "System Monitoring":

    show_monitoring()