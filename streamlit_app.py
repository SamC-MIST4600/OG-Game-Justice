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
        ["Highest Ratings", "Average Playtime Hours", "Estimated Revenue"]
    )

    with ratings_tab:
        result = old_games.sort_values(
            "pct_pos_total", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "pct_pos_total"]].rename(
                columns={
                    "name": "Game Name",
                    "release_year": "Release Year",
                    "pct_pos_total": "Positive Reviews (%)",
                }
            ),
            hide_index=True,
        )

    with playtime_tab:
        result = old_games.sort_values(
            "avg_playtime_hours", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "avg_playtime_hours"]].rename(
                columns={
                    "name": "Game Name",
                    "release_year": "Release Year",
                    "avg_playtime_hours": "Average Playtime Hours",
                }
            ),
            hide_index=True,
        )

    with revenue_tab:
        result = old_games.sort_values(
            "revenue_est", ascending=False
        ).head(20)
        st.dataframe(
            result[["name", "release_year", "revenue_est"]].rename(
                columns={
                    "name": "Game Name",
                    "release_year": "Release Year",
                    "revenue_est": "Estimated Revenue ($)",
                }
            ),
            hide_index=True,
        )
