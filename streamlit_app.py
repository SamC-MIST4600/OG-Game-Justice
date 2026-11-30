import streamlit as st
import pandas as pd

st.title("OG Game Justice")
st.write("Discover older Steam games that deserve continued support or a remaster.")

# Load your Steam dataset
games = pd.read_csv("games.csv")

# Add your app functionality below

developer = st.selectbox(
    "Choose a game developer",
    sorted(games["developers"].dropna().unique())
)

score = ComprehensiveScore(games, developer)

st.subheader("Top Games")
st.dataframe(score.calculate_score().head(10))
