import streamlit as st


def login():

    st.markdown(
        """
        <style>
        .login-title {
            text-align: center;
            font-size: 42px;
            font-weight: bold;
            animation: fadeIn 1.5s ease-in-out;
        }

        .login-subtitle {
            text-align: center;
            font-size: 18px;
            color: #94A3B8;
            animation: slideUp 1.2s ease-in-out;
        }

        @keyframes fadeIn {
            from {opacity: 0;}
            to {opacity: 1;}
        }

        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        </style>

        <div class="login-title">AI Financial Advisor</div>
        <div class="login-subtitle">Secure Role-Based Wealth Management Platform</div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    role = st.selectbox(
        "Select Role",
        ["Advisor", "Compliance", "Client"]
    )

    if st.button("Login"):

        if role == "Advisor" and username.strip() == "admin" and password.strip() == "admin123":

            st.session_state.logged_in = True
            st.session_state.user_role = "Advisor"
            st.session_state.client_name = None

            st.success("Login Successful as Advisor")

            st.rerun()

        elif role == "Compliance" and username.strip() == "admin" and password.strip() == "admin123":

            st.session_state.logged_in = True
            st.session_state.user_role = "Compliance"
            st.session_state.client_name = None

            st.success("Login Successful as Compliance")

            st.rerun()

        elif role == "Client" and password.strip() == "client123":

            st.session_state.logged_in = True
            st.session_state.user_role = "Client"
            st.session_state.client_name = username.strip()

            st.success(f"Login Successful as Client: {username}")

            st.rerun()

        else:

            st.error("Invalid Username or Password")