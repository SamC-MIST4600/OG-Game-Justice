import streamlit as st
import pandas as pd

st.set_page_config(page_title="OG Game Justice")
st.title("OG Game Justice")

games = pd.read_csv("steam_games (1).csv")

cutoff_year = pd.Timestamp.today().year - 10
eligible_games = games[games["release_year"] < cutoff_year]

developers = sorted(eligible_games["developers"].dropna().unique())

if not developers:
    st.write("No developers have games older than 10 years.")
else:
    developer = st.selectbox("Choose a game developer", developers)

    old_games = eligible_games[
        eligible_games["developers"] == developer
    ].copy()

    old_games["revenue_est"] = old_games["price"] * old_games["owners_low"]

    st.subheader(f"Old Games by {developer}")

    ratings_tab, playtime_tab, revenue_tab = st.tabs(
        ["Top Ratings", "Most Playtime", "Revenue"]
    )

    with ratings_tab:
        result = old_games.sort_values(
            "pct_pos_total", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "pct_pos_total"]],
            hide_index=True,
        )

    with playtime_tab:
        result = old_games.sort_values(
            "avg_playtime_hours", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "avg_playtime_hours"]],
            hide_index=True,
        )

    with revenue_tab:
        result = old_games.sort_values(
            "revenue_est", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "price", "owners_low", "revenue_est"]],
            hide_index=True,
        )
