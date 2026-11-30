import streamlit as st
import pandas as pd

st.set_page_title = "OG Game Justice"

games = pd.read_csv("steam_games (1).csv")

developers = sorted(games["developers"].dropna().unique())
developer = st.selectbox("Choose a game developer", developers)

old_games = games[
    (games["developers"] == developer) &
    (games["release_year"] < 2016)
].copy()

old_games["revenue_est"] = old_games["price"] * old_games["owners_low"]

st.title("OG Game Justice")
st.subheader(f"Old Games by {developer}")

tab1, tab2, tab3 = st.tabs(["Top Ratings", "Most Playtime", "Revenue"])

with tab1:
    result = old_games.sort_values("pct_pos_total", ascending=False).head(20)
    st.dataframe(
        result[["name", "release_year", "pct_pos_total"]],
        hide_index=True
    )

with tab2:
    result = old_games.sort_values("avg_playtime_hours", ascending=False).head(20)
    st.dataframe(
        result[["name", "release_year", "avg_playtime_hours"]],
        hide_index=True
    )

with tab3:
    result = old_games.sort_values("revenue_est", ascending=False).head(20)
    st.dataframe(
        result[["name", "release_year", "price", "owners_low", "revenue_est"]],
        hide_index=True
    )
