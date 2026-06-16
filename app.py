import streamlit as st
import pandas as pd
from database import *

create_table()


st.set_page_config(
    page_title="FreshTrack",
    page_icon="🥗",
    layout="wide"
)

st.title("🥗 FreshTrack")
st.subheader("AI Smart Food Waste Reduction System")
from datetime import date, datetime

def show_dashboard(username):
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.header(f"Welcome {username} 👋")
    df = pd.read_csv("projcsv.csv")

    st.subheader("📊 Food Inventory")
    st.dataframe(df, use_container_width=True)

    fresh = (df["Status"] == "Fresh").sum()
    expiring = (df["Status"] == "Expiring").sum()
    spoiled = (df["Status"] == "Spoiled").sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("🟢 Fresh", fresh)
    c2.metric("🟡 Expiring", expiring)
    c3.metric("🔴 Spoiled", spoiled)

    st.subheader("💰 Sustainability")

    total_money = df["Money Saved"].sum()
    total_co2 = df["CO2 Reduced"].sum()

    c4, c5 = st.columns(2)

    c4.metric("Money Saved", f"₹{total_money}")
    c5.metric("CO₂ Reduced", f"{total_co2} kg")

    st.subheader("⚠ Expiry Alerts")

    for i in range(len(df)):
        if df.loc[i, "Expiry Days Left"] <= 1:
            st.warning(
                f"{df.loc[i,'Food']} will expire in "
                f"{df.loc[i,'Expiry Days Left']} day(s)!"
            )

    st.subheader("🤖 AI Freshness Prediction")

    food = st.selectbox(
        "Select Food",
        df["Food"]
    )

    row = df[df["Food"] == food].iloc[0]

    score = 100

    score -= row["Days Stored"] * 10

    if row["Temperature"] > 20:
        score -= 20

    if row["Humidity"] > 70:
        score -= 10

    score = max(0, score)

    st.progress(score / 100)

    st.metric(
        "Freshness Score",
        f"{score}%"
    )

    if score >= 70:
        st.success("Food is Fresh ✅")
    elif score >= 40:
        st.warning("Consume Soon ⚠️")
    else:
        st.error("Food Spoiled ❌")

    st.subheader("🍲 Recipe Suggestion")

    recipes = {
        "Milk": "Milkshake",
        "Apple": "Apple Pie",
        "Bread": "Sandwich",
        "Tomato": "Tomato Soup",
        "Cheese": "Pizza",
        "Egg": "Omelette",
        "Banana": "Banana Smoothie",
        "Carrot": "Carrot Salad",
        "Yogurt": "Fruit Yogurt",
        "Chicken": "Grilled Chicken"
    }

    st.info(recipes[food])

menu = ["Login", "Register"]

choice = st.sidebar.selectbox(
    "Menu",
    menu
)

# ---------------- REGISTER ----------------

if choice == "Register":

    st.header("Create Account")

    new_user = st.text_input(
        "Username"
    )

    new_password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Register"):

        success = add_user(
            new_user,
            new_password
        )

        if success:

            st.success(
                "Account created successfully!"
            )

        else:

            st.error(
                "Username already exists!"
            )

# ---------------- LOGIN ----------------

else:

    st.header("Login")

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if "username" not in st.session_state:
        st.session_state.username = ""

    if st.button("Login"):

        result = login_user(
            username,
            password
        )

        if result:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.success(
                f"Welcome {username}!"
            )

            st.balloons()

        else:

            st.error(
                "Invalid username or password."
            )

    if st.session_state.logged_in:
        show_dashboard(
            st.session_state.username
        )
            
