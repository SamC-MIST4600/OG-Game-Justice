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
| 1 | **Ratings:** Of games older than 10 years for a chosen developer, what are the top games sorted by rating? | Defines a function top_old_games_ratings, creates old_developer_games dataframe of games older than 10 years for select developer, and sorts old_developer_games by pct_pos_total. (pandas) |
| 2 | **Average Playtime Hours:** Of games older than 10 years for a chosen developer, what are the top games sorted by average playtime hours? | Defines a function top_old_games_playtime and sorts old_developer_games by avg_playtime_hours. (pandas) |
| 3 | **Revenue:** Of games older than 10 years for a chosen developer, what are the top games sorted by average playtime hours? | Defines a function top_old_games_playtime, creates new column "revenue_est" from game sale price and number of owners, sorts by revenue_est. (pandas) |

With the insights from the three subquestions I answer 2 concluding questions (for grading purposes treat these as just extra subquestions, I include my class __init__ and Gemini LLM API in these questions):
| # | Concluding Question | How the app answers it |
|---|---|---|
| 1 | **Comprehensive Score:** Of games older than 10 years for a chosen developer, what are the top games sorted by rating? | Defines a function top_old_games_ratings, creates old_developer_games dataframe of games older than 10 years for select developer, and sorts old_developer_games by pct_pos_total. (pandas) |
| 2 | **Qualitative Analysis:** Of games older than 10 years for a chosen developer, what are the top games sorted by average playtime hours? | Defines a function top_old_games_playtime and sorts old_developer_games by avg_playtime_hours. (pandas) |


## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas, in Google Colab
- Coming soon: my outside tool

## How to run it
Coming soon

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
