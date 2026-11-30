import streamlit as st
import pandas as pd

st.title("OG Game Justice")
st.write("Discover older Steam games that deserve continued support or a remaster.")

# Load your Steam dataset
games = pd.read_csv("games.csv")

# Add your app functionality below
