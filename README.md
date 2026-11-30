# OG Game Justice

A python app helps Game Developers decide which old games deserve continued updates and developer support/ a remastered edition by sorting old games to find the most popular and profitable.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eunsol-cho-uga/family-game-night-picker/blob/main/family_game_night_picker.ipynb)

## Problem
Many game developers suffer from scarcity. Studios only have so many engineers and storage capacity, because of this many old games, despite their popularity lose developer support.

OG Game Justice gives data insights that help game developers see which old games are still popular and profitable using the steam games data source. Without the insights from my app many game developers would be making operation decisions without concrete data.

**My app helps Game Developers decide which old games deserve continued updates and developer support/ a remastered edition by sorting the top 20 games older than 10 years by ratings using percentage of positive reviews, playtime, and average revenue.**

## What it does
My app answers three questions:

| # | Sub-question | How the app answers it |
|---|---|---|
| 1 | **Ratings:** Of games older than 10 years for a chosen developer, what are the top games sorted by rating? | Defines a function, creates new dataframe of games older than 10 years for select developer, and sorts that dataframe by pct_pos_total. (pandas) |
| 2 | **Average Playtime Hours:** Of games older than 10 years for a chosen developer, what are the top games sorted by average playtime hours? | Defines a function and sorts created dataframe by avg_playtime_hours. (pandas) |
| 3 | **Revenue:** Of the games that are older than 10 years for a game developer, what is the estimated revenue of the these games? | Defines a function, creates new column "revenue_est" from game sale price and number of owners, sorts by revenue_est. (pandas) |

With the insights from the three subquestions I answer 2 concluding questions (for grading purposes treat these as just extra subquestions, I include my class __init__ and Gemini LLM API in these questions):

| # | Concluding Question | What it Asks? |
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
5. To change the developer you wish to find information for simply 

Never type your Gemini key into the notebook: this repository is public.

## Example output
*Subquestion 2:* Of the games that are older than 10 years what are the top twenty by ratings?

```                                 name  release_year  pct_pos_total
6                            Terraria          2011             97
17             Euro Truck Simulator 2          2012             97
45      The Binding of Isaac: Rebirth          2014             97
48                       BeamNG.drive          2015             97
203                     Hotline Miami          2012             97
125            Mount & Blade: Warband          2010             97
278                    Papers, Please          2013             97
301                        Dishonored          2012             97
352              BattleBlock Theater®          2014             97
350  South Park™: The Stick of Truth™          2014             97
605                 The Wolf Among Us          2013             97
632                          The Room          2014             97
395                  The Walking Dead          2012             97
893                     Super Hexagon          2012             97
950                          Fran Bow          2015             97
967     Stronghold Crusader HD (2012)          2013             97
878                   The Expendabros          2014             97
677                         Duck Game          2015             97
388                          Broforce          2015             97
68                          Undertale          2015             96
```
*Class __init___:* Based upon the 3 subquestions what is a rating out of 10 to remaster/continue development of Arma 3?
``` 
8.4
```
## AI Use Disclosure
Coming soon

## Author
Sam C
