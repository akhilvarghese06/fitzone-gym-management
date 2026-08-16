import streamlit as st

# Page settings
st.set_page_config(
    page_title="FitZone Gym Management",
    page_icon="🏋️",
    layout="centered"
)

# Main title
st.title("🏋️ FitZone Gym Management System")
st.subheader("Member Login Portal")
st.write("Manage your gym membership, workouts and fitness activities in one place.")

st.divider()

# Login section
st.header("🔐 Member Login")

member_id = st.text_input("Member ID", placeholder="Example: FIT1001")
email = st.text_input("Email ID", placeholder="Example: member@gmail.com")
password = st.text_input("Password", type="password")

remember = st.checkbox("Remember me")

login = st.button("🚀 Login")

if login:
    if member_id and email and password:
        st.success("Login successful! Welcome to FitZone Gym 💪")
    else:
        st.error("Please enter Member ID, Email ID and Password.")

st.divider()

# Membership section
st.header("💳 Membership Details")

membership = st.selectbox(
    "Select Membership Plan",
    ["Basic", "Premium", "Elite"]
)

st.write("Selected Plan:", membership)

if membership == "Basic":
    st.info("Basic Plan - Access to gym equipment and general workouts.")
elif membership == "Premium":
    st.info("Premium Plan - Gym access + personal training sessions.")
else:
    st.info("Elite Plan - Full gym access + personal trainer + diet guidance.")

st.divider()

# Member information
st.header("👤 Member Information")

name = st.text_input("Full Name")
age = st.number_input("Age", min_value=10, max_value=80, value=18)
goal = st.selectbox(
    "Fitness Goal",
    ["Muscle Gain", "Weight Loss", "General Fitness", "Strength Training"]
)

if st.button("Save Member Details"):
    if name:
        st.success("Member details saved successfully!")
    else:
        st.warning("Please enter the member name.")

st.divider()

st.header("📊 Gym Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Active Members", "250+")

with col2:
    st.metric("Trainers", "12")

with col3:
    st.metric("Workout Programs", "25")

st.divider()

st.header("🏆 Today's Fitness Tip")

st.write(
    "Stay consistent with your workouts, drink enough water, "
    "and give your body enough time to recover."
)

st.button("🔄 Check for Updates")

st.divider()

st.caption("FitZone Gym Management System | Streamlit Application")