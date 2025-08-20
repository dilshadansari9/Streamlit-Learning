
import streamlit as st
import requests
import pandas as pd
# from streamlit_op

API_URL = "http://localhost:8000"

st.set_page_config(page_title="🏏 Cricket Analytics Dashboard", layout="wide")

st.title("🏏 Cricket Analytics Dashboard")

# Sidebar navigation
page = st.sidebar.radio("Navigate", ["⚡ Live Matches", "📊 Player Stats", "🔍 Analytics", "🛠️ Admin"])

# ⚡ Live Matches
if page == "⚡ Live Matches":
    st.header("⚡ Live Matches")
    resp = requests.get(f"{API_URL}/matches").json()
    if resp:
        for match in resp:
            with st.container():
                st.subheader(f"{match['team1']} vs {match['team2']}")
                st.write(f"Status: {match['status']}")
                st.write(f"Score: {match['score']}")
                st.divider()
    else:
        st.info("No live matches available right now.")

# 📊 Player Stats
elif page == "📊 Player Stats":
    st.header("📊 Player Statistics")
    players = requests.get(f"{API_URL}/players").json()
    df = pd.DataFrame(players)
    st.dataframe(df, use_container_width=True)

# 🔍 Analytics
elif page == "🔍 Analytics":
    st.header("🔍 SQL-Driven Analytics")
    top_batters = requests.get(f"{API_URL}/analytics/top-batters").json()
    top_bowlers = requests.get(f"{API_URL}/analytics/top-bowlers").json()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top Batters")
        df_bat = pd.DataFrame(top_batters)
        st.table(df_bat)
    with col2:
        st.subheader("Top Bowlers")
        df_bowl = pd.DataFrame(top_bowlers)
        st.table(df_bowl)

# 🛠️ Admin (CRUD)
elif page == "🛠️ Admin":
    st.header("🛠️ Data Management (CRUD)")

    crud_action = st.radio("Select Action", ["Add Player", "Update Player", "Delete Player"])

    if crud_action == "Add Player":
        name = st.text_input("Player Name")
        role = st.selectbox("Role", ["Batsman", "Bowler", "All-Rounder", "Wicket-Keeper"])
        if st.button("Add"):
            resp = requests.post(f"{API_URL}/players", json={"name": name, "role": role})
            if resp.status_code == 200:
                st.success("Player added successfully!")
            else:
                st.error("Failed to add player.")

    elif crud_action == "Update Player":
        player_id = st.number_input("Player ID", min_value=1, step=1)
        new_name = st.text_input("New Name")
        if st.button("Update"):
            resp = requests.put(f"{API_URL}/players/{player_id}", json={"name": new_name})
            if resp.status_code == 200:
                st.success("Player updated successfully!")
            else:
                st.error("Failed to update player.")

    elif crud_action == "Delete Player":
        player_id = st.number_input("Player ID to Delete", min_value=1, step=1)
        if st.button("Delete"):
            resp = requests.delete(f"{API_URL}/players/{player_id}")
            if resp.status_code == 200:
                st.success("Player deleted successfully!")
            else:
                st.error("Failed to delete player.")

