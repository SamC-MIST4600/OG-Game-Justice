import streamlit as st
import pandas as pd
from google import genai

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
    st.write(
        "The score is out of 100: ratings count for 40%, average playtime "
        "for 40%, and estimated revenue for 20%."
    )

    old_games["comprehensive_score"] = (
        old_games["pct_pos_total"].rank(pct=True) * 40
        + old_games["avg_playtime_hours"].rank(pct=True) * 40
        + old_games["revenue_est"].rank(pct=True) * 20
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

    st.subheader("Qualitative Analysis")
    st.write("Ask Gemini for pros, cons, and a recommendation for the top three games.")

    if st.button("Generate Gemini Analysis"):
        try:
            api_key = st.secrets["GOOGLE_API_KEY"]
        except (KeyError, FileNotFoundError):
            st.error(
                "Gemini API key not found. Add GOOGLE_API_KEY to "
                ".streamlit/secrets.toml, then restart the app."
            )
        else:
            top_games = scored_games.head(3)
            game_details = top_games[
                [
                    "name",
                    "release_year",
                    "comprehensive_score",
                    "pct_pos_total",
                    "avg_playtime_hours",
                    "revenue_est",
                ]
            ].to_string(index=False)

            prompt = f"""
            For these top games by {developer}, give one sentence per game,
            no more than 50 words. Include a pro and a con of continued developer
            support or a remaster, then give a final recommendation.

            Game data:
            {game_details}
            """

            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-flash-lite-latest",
                contents=prompt,
            )

            if response.text:
                st.markdown(response.text)
            else:
                st.warning("Gemini did not return an analysis. Please try again.")
