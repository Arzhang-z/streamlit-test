import streamlit as st

# Login
login_option = st.sidebar.radio("Login/Signup",("Login","Signup"))
if login_option == "Login":
    with st.sidebar.form("Login"):
        st.write("Login here")
        username = st.text_input("Username")
        password = st.text_input("Password")

        # every form must have a subject button
        submitted = st.form_submit_button("Login")
        if submitted:
            pass
else:
    with st.sidebar.form("Signup"):
        st.write("Signup here")
        email = st.text_input("Email")
        username = st.text_input("Username")
        password = st.text_input("Password")

        # every form must have a subject button
        submitted = st.form_submit_button("Signup")
        if submitted:
            pass

# Title
st.title(":zap: :wolf: Arzhang Dashboard")
st.text("HI")
st.code("x = 11")
st.code("x += 1")

# User Photo
with st.expander("User Profile:"):
    col1, col2 = st.columns(2)
    st.text_input("Name: ")
    st.camera_input("Camera Input", key="camera_input") 

# Metrics
col1, col2 , col3 = st.columns(3)
col1.metric(label="XAUUSD",value="4479$",delta="+24.30$")
col2.metric(label="EURUSD",value="1.34102",delta="+0.00010$")
col3.metric(label="GBPUSD",value="2.7946",delta="+0.00230$")