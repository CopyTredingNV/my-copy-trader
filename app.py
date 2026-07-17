import streamlit as st
import json
import os

# API Keys ko save karne ke liye file name
DB_FILE = "user_apis.json"

def load_db():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_to_db(name, api_key, secret_key):
    db = load_db()
    db[name] = {"api_key": api_key, "secret_key": secret_key}
    with open(DB_FILE, "w") as f:
        json.dump(db, f)

st.set_page_config(page_title="Free Copy Trader", page_icon="📈")
st.title("📈 Private Copy Trading Dashboard")
st.write("Apne Binance API details niche daalein taaki trade copy ho sake.")

# Admin Panel for Master Trader in Sidebar
st.sidebar.header("👑 Master Trader Settings")
master_api = st.sidebar.text_input("Master API Key", type="password")
master_secret = st.sidebar.text_input("Master Secret Key", type="password")

if st.sidebar.button("Save Master Trader"):
    if master_api and master_secret:
        save_to_db("MASTER", master_api, master_secret)
        st.sidebar.success("Master Trader Configured!")
    else:
        st.sidebar.error("Dono keys daalein.")

# Form for Friends
st.header("👥 Register Copier API")
with st.form("copier_form"):
    friend_name = st.text_input("Apna Naam (e.g., Rahul)")
    friend_api = st.text_input("Binance API Key", type="password")
    friend_secret = st.text_input("Binance Secret Key", type="password")
    
    submitted = st.form_submit_button("Start Copying")
    if submitted:
        if friend_name and friend_api and friend_secret:
            save_to_db(friend_name, friend_api, friend_secret)
            st.success(f"Badhai ho {friend_name}! Aapka account connect ho gaya hai.")
        else:
            st.error("Kripya saari details sahi se bharein.")

# List of Connected Users
st.write("---")
st.subheader("Connected Friends:")
db = load_db()
for user in db:
    if user != "MASTER":
        st.write(f"✅ {user} (Account Connected)")
