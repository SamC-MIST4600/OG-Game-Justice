import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="OG Game Justice",
    page_icon="🎮",
    layout="wide",
)

st.markdown(
    """
    <style>
    .hero {
        padding: 1.5rem 2rem;
        border-radius: 18px;
        color: white;
        background: linear-gradient(115deg, #253b80, #4876d1);
        margin-bottom: 1.5rem;
    }
    .hero h1 {
        color: white;
        margin: 0;
    }
    .hero p {
        color: #edf2ff;
        margin: 0.5rem 0 0;
        font-size: 1.05rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>🎮 OG Game Justice</h1>
        <p>Helping great older games get the support they deserve.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write(
    "Explore older games by developer and compare their ratings, average "
    "playtime, and estimated revenue to help decide which may deserve a remaster."
)

games = pd.read_csv("steam_games (1).csv")

cutoff_year = pd.Timestamp.today().year - 10
eligible_games = games[games["release_year"] < cutoff_year]
developers = sorted(eligible_games["developers"].dropna().unique())

if not developers:
    st.info("No developers have games older than 10 years.")
else:
    developer = st.selectbox("Choose a game developer", developers)

    old_games = eligible_games[
        eligible_games["developers"] == developer
    ].copy()

    old_games["revenue_est"] = old_games["price"] * old_games["owners_low"]

    st.subheader(f"🕹️ Older Games by {developer}")
    st.caption(f"Comparing {len(old_games)} eligible games.")

    ratings_tab, playtime_tab, revenue_tab = st.tabs(
        ["⭐ Highest Ratings", "⏱️ Average Playtime Hours", "💰 Estimated Revenue"]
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
            use_container_width=True,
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
            use_container_width=True,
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
            use_container_width=True,
        )

    st.divider()
    st.subheader("🏆 Comprehensive Score")

    st.info(
        "The score recommends how strongly a game may deserve a remaster, "
        "based on these three criteria. A score closer to 100 means a stronger "
        "case; a score closer to 0 means a weaker case. Positive reviews count "
        "for 40 points, average playtime for 40 points, and estimated revenue "
        "for 20 points. Scores compare games by the selected developer and are "
        "not a guarantee of success."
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
        use_container_width=True,
    )

    st.divider()
    st.subheader("🗳️ Remaster Vote")

    game_to_vote_for = st.selectbox(
        "Which game should be remastered?",
        scored_games["name"].tolist(),
    )

    vote_key = f"remaster_votes_{developer}_{game_to_vote_for}"

    if vote_key not in st.session_state:
        st.session_state[vote_key] = 0

    if st.button("👍 Vote for a remaster"):
        st.session_state[vote_key] += 1

    st.metric("Votes for this game in your session", st.session_state[vote_key])

    st.divider()
    st.subheader("🔎 Search for Your Favorite Game")
    st.caption("Search for any game in the Steam dataset, regardless of developer.")

    search_term = st.text_input("Game name")

    if search_term:
        matching_games = games[
            games["name"].str.casefold()
            == search_term.strip().casefold()
        ].copy()

        if matching_games.empty:
            st.info("Game not found in the Steam dataset.")

        else:
            matching_games["release_year"] = pd.to_numeric(
                matching_games["release_year"], errors="coerce"
            )

            matching_games["revenue_est"] = (
                matching_games["price"] * matching_games["owners_low"]
            )

            matching_games = matching_games[
                matching_games["release_year"].notna()
            ]

            old_matching_games = matching_games[
                matching_games["release_year"] < cutoff_year
            ].copy()

            if old_matching_games.empty:
                st.info(
                    "This game isn't old enough to make the cut for OG Game Justice yet!"
                )

            else:
                old_matching_games["comprehensive_score"] = (
                    normalized_rank(old_matching_games["pct_pos_total"]) * 40
                    + normalized_rank(old_matching_games["avg_playtime_hours"]) * 40
                    + normalized_rank(old_matching_games["revenue_est"]) * 20
                )

                st.success("This game is old enough to make the cut!")

                st.dataframe(
                    old_matching_games[
                        ["name", "developers", "release_year", "comprehensive_score"]
                    ].rename(
                        columns={
                            "name": "Game Name",
                            "developers": "Developer",
                            "release_year": "Release Year",
                            "comprehensive_score": "Comprehensive Score (out of 100)",
                        }
                    ),
                    hide_index=True,
                    use_container_width=True,
                )

st.divider()
st.subheader("Thanks for visiting! 👋")
st.write("Thanks for checking out OG Game Justice and my project!")
