import streamlit as st
import pandas as pd

st.set_page_config(page_title="OG Game Justice")
st.title("OG Game Justice")

st.write(
    "OG Game Justice helps game developers decide which older games may deserve "
    "continued support or a remaster. It compares games using positive review "
    "percentage, average playtime, and estimated revenue."
)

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

    st.subheader("Comprehensive Score")

    st.info(
        "This score is a recommendation based on the three criteria. A score "
        "closer to 100 means a stronger case for a remaster; a score closer to "
        "0 means a weaker case. Ratings make up 40 points, average playtime "
        "40 points, and estimated revenue 20 points. The score compares this "
        "developer's older games and is not a guarantee of success."
    )

    def normalized_rank(series):
        ranks = series.rank()
        rank_range = ranks.max() - ranks.min()

        if rank_range == 0:
            return pd.Series(0.5, index=series.index)

        return (ranks - ranks.min()) / rank_range

    old_games["comprehensive_score"] = (
        normalized_rank(old_games["pct_pos_total"]) * 40
        + normalized_rank(old_games["avg_playtime_hours"]) * 40
        + normalized_rank(old_games["revenue_est"]) * 20
    )

    scored_games = old_games.sort_values(
        "comprehensive_score", ascending=False
    )

    st.dataframe(
        scored_games[["name", "release_year", "comprehensive_score"]].rename(
            columns={
                "name": "Game Name",
                "release_year": "Release Year",
                "comprehensive_score": "Comprehensive Score (out of 100)",
            }
        ),
        hide_index=True,
    )

    st.subheader("Remaster Vote")

    game_to_vote_for = st.selectbox(
        "Which game should be remastered?",
        scored_games["name"].tolist(),
    )

    vote_key = f"remaster_votes_{developer}_{game_to_vote_for}"

    if vote_key not in st.session_state:
        st.session_state[vote_key] = 0

    if st.button("Vote for a remaster"):
        st.session_state[vote_key] += 1

    st.metric("Votes for this game", st.session_state[vote_key])

    st.subheader("Search for Your Favorite Game")
    st.caption("Enter the game's full name as it appears on Steam.")

    search_term = st.text_input("Full game name")

    if search_term:
        matching_games = scored_games[
            scored_games["name"].str.casefold()
            == search_term.strip().casefold()
        ]

        if matching_games.empty:
            st.info(
                f"No exact match found for {developer}. Check the full Steam "
                "name and make sure the game is in the selected developer's list."
            )
        else:
            st.dataframe(
                matching_games[
                    ["name", "release_year", "comprehensive_score"]
                ].rename(
                    columns={
                        "name": "Game Name",
                        "release_year": "Release Year",
                        "comprehensive_score": "Comprehensive Score (out of 100)",
                    }
                ),
                hide_index=True,
            )

st.markdown("---")
st.subheader("Thank You!")
st.write("Thank you for visiting OG Game Justice and checking out my project!")
