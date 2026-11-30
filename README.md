# OG Game Justice

A python app helps Game Developers decide which old games deserve continued updates and developer support/ a remastered edition by sorting old games to find the most popular and profitable.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SamC-MIST4600/OG-Game-Justice/blob/main/OG_Game_Justice.ipynb)

## Streamlit Web App (Extra Credit)
Here is the link to my Streamlit Web App:

https://og-game-justice-ok4lvrgqkbjhurdijl3du6.streamlit.app/#comprehensive-score


## Problem
Many game developers suffer from scarcity. Studios only have so many engineers and storage capacity, because of this many old games, despite their popularity lose developer support.

OG Game Justice gives data insights that help game developers see which old games are still popular and profitable using the steam games data source. Without the insights from my app many game developers would be making operation decisions without concrete data.

**My app helps Game Developers decide which old games deserve continued updates and developer support/ a remastered edition by sorting the top games older than 10 years for a chosen developer by ratings using percentage of positive reviews, playtime, and average revenue.**

## What it does
My app answers three questions:

| # | Sub-question | How the app answers it |
|---|---|---|
| 1 | **Ratings:** Of games older than 10 years for a chosen developer, what are the top games sorted by rating? | Defines a function, creates new dataframe of games older than 10 years for select developer, and sorts that dataframe by pct_pos_total. (pandas) |
| 2 | **Average Playtime Hours:** Of games older than 10 years for a chosen developer, what are the top games sorted by average playtime hours? | Defines a function and sorts created dataframe by avg_playtime_hours. (pandas) |
| 3 | **Revenue:** Of the games that are older than 10 years for a game developer, what is the estimated revenue of the these games? | Defines a function, creates new column "revenue_est" from game sale price and number of owners, sorts by revenue_est. (pandas) |

With the insights from the three subquestions I answer 2 concluding sub-questions (for grading purposes treat these as just extra subquestions, I include my class __init__ and Gemini LLM API in these questions):

| # | Concluding Sub-Question | What it Asks? |
|---|---|---|
| 1 | **Comprehensive Score:** | Based on the results first 3 subquestions, what is a comprehensive score out of a 100 of whether a game developer should continue developer support/make a remastered version of an old game? (pandas) |
| 2 | **Qualitative Analysis:** | Uses Gemini LLM API to provide a qualitative pro and con to the top 3 games by comprehensive score for a chosen game developer. (pandas) (Gemini)|


## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and [pandas](https://pandas.pydata.org/), in Google Colab
- [Google Gemini API](https://ai.google.dev/) through the `google-genai` library

## How to run it
1. Click **Open in Colab** above, or open `OG_Game_Justice.ipynb` from this repository in [Google Colab](https://colab.research.google.com).
2. Put `steam_games.csv` (in this repository) in your Google Drive, in the same folder as the notebook.
3. Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com) (use a personal Gmail account). In Colab, click the key icon on the left (Secrets), add a secret named `GOOGLE_API_KEY` with your key as its value, and turn on **Notebook access**.
4. Choose **Runtime → Run all**. Allow access to Google Drive when Colab asks.
5. To change the game developer for the subquestions or concluding questions, simply type in the game developer name into the variable `game_developer`.

Never type your Gemini key into the notebook: this repository is public.

## Example output
For `game_developer = "Valve"`

*Subquestion 2:* Of games that are older than 10 years for a game developer, what are the top games by average playtime?

```
                       name developers  release_year  avg_playtime_hours
2                    Dota 2      Valve          2013               717.2
0          Counter-Strike 2      Valve          2012               553.2
131  Counter-Strike: Source      Valve          2004                84.1
5           Team Fortress 2      Valve          2007                 0.0
```
*Concluding Sub-Question 1:* Based on the results first 3 subquestions, what is a comprehensive score out of a 100 of whether a game developer should continue developer support/make a remastered version of an old game?
``` 
                       name  Game_Score
131  Counter-Strike: Source        80.0
0          Counter-Strike 2        60.0
2                    Dota 2        60.0
5           Team Fortress 2        50.0
```
*Concluding Sub-Question 2:* Using Gemini LLM to provide a qualitative pro and con to the top 3 games by comprehensive score for a chosen game developer.
``` 
**Counter-Strike: Source:** While updates could modernize its physics and graphics, doing so would alienate the purist community that cherishes its classic gameplay; Valve should leave the game as is.

**Counter-Strike 2:** Continual updates are essential to fix lingering performance bugs and optimize netcode, so Valve must actively support and refine it to maintain its competitive integrity.

**Dota 2:** Ongoing patches and hero reworks keep the meta fresh and the esports scene thriving, meaning continuous developer support is vital for its long-term survival.
```

## AI Use Disclosure
- **I used AI tools:** Yes
- **Tools:** ChatGBT, OpenAI's GPT-6 Luna
- **What I asked:** to draft the notebook's code, help with explanations of code, and to analysis the dataset for final recomendations. Used to write code and trouble-shoot errors for Streamlit Web App.
- **What I added, changed, or fixed in the AI's output:** You can see my explanation of AI usage more in depth in my AI Usage Word Doc:
https://docs.google.com/document/d/1Gy0MqdqLa_2N38BSAVqfkuGoQD4nj2_jy-tirxrR6-M/edit?usp=sharing
- **What I designed and wrote entirely myself:** The project idea and all the subquestions. AI mostly helped me with writing certain parts of code which I struggled to write on my own, explaining errors in code, and explaining the functionality of the code.
- **I understand every line of code I am submitting:** Yes

## Author
Sam C
