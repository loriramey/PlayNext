# EXPLANATION OF DATA STRUCTURES

## Raw data 

### Source

The raw data in the games database comes from Kaggle, drawn originally from the BGG API. (Board Game Geek)

I used this 2025 data pull in .csv format for v1.0 of the app in spring 2025:
https://www.kaggle.com/datasets/jvanelteren/boardgamegeek-reviews?select=games_detailed_info2025.csv

---

## 🎲 Board Game Data Dictionary

This table documents the data fields used in the board game recommendation app. It includes both raw fields from the BGG dataset and calculated/cleaned fields added during preprocessing.

| Column Name         | Type              | Notes / Transformation Rules               |
|---------------------|-------------------|--------------------------------------------|
| `id`                | `int`             | BGG game ID (unique)                       |
| `name`              | `str`             | Game title                                 |
| `thumbnail`         | `str`             | 150x150px image URL from BGG               |
| `image`             | `str`             | Full-size image URL from BGG               |
| `description`       | `str`             | Raw game description (HTML may be present) |
| `yearpublished`     | `Optional[int]`   | Set to `0` if missing                      |
| `minplayers`        | `int`             | Minimum players; default `1` if missing    |
| `maxplayers`        | `int`             | Max players; estimated if missing          |
| `playingtime`       | `int`             | In minutes; extreme values capped at `720` |
| `minage`            | `int`             | Set to `14` if missing                     |
| `boardgamecategory` | `Optional[str]`   | Raw list from BGG; often user-generated    |
| `boardgamemechanic` | `Optional[str]`   | Raw list from BGG                          |
| `boardgamefamily`   | `Optional[str]`   | Irregular BGG-assigned family tags         |
| `boardgamedesigner` | `Optional[str]`   | Comma-separated list of designers          |
| `usersrated`        | `int`             | Total user rating count                    |
| `average`           | `float`           | Raw average user score (1–10)              |
| `bayesaverage`      | `float`           | Bayesian adjusted score (1–10)             |
| `Board Game Rank`   | `Optional[int]`   | BGG official ranking                       |
| `averageweight`     | `Optional[float]` | User-rated complexity (1–5)                |

### ➕ Calculated Fields

| Column Name            | Type        | Notes / Transformation Rules                                    |
|------------------------|-------------|-----------------------------------------------------------------|
| `tags`                 | `List[str]` | Developer-defined topic tags (assigned per game)                |
| `category_list`        | `List[str]` | Normalized from `boardgamecategory`; kebab-case                 |
| `mech_list`            | `List[str]` | Normalized from `boardgamemechanic`; kebab-case                 |
| `tags_str`             | `str`       | Stringified version of `tags` for UI/filtering                  |
| `categories_str`       | `str`       | Stringified version of `category_list`                          |
| `mechanics_str`        | `str`       | Stringified version of `mech_list`                              |
| `minplayers_scaled`    | `float`     | Scaled 0–1 based on observed min/max values                     |
| `maxplayers_scaled`    | `float`     | Scaled 0–1                                                      |
| `playingtime_scaled`   | `float`     | Scaled 0–1                                                      |
| `averageweight_scaled` | `float`     | Scaled 0–1                                                      |
| `description_clean`    | `str`       | Cleaned version of `description` (stripped HTML, fixed symbols) |


### Data Columns Explained

**The data is organized by the following fields from the BGG API:**

- id = an integer number assigned to the game by BGG.com
- name = the title of the game
- thumbnail = a 150x150px image URL from BGG.com
- image = a 1200x1200px image at URL from BGG.com 
- description = text field which contains the game description provided by the publisher, designer, or BGG community
- yearpublished = the year the game was published; data quality here is very uneven
- minplayers = minimum player count for the game; often blank and data quality seems uneven; minimum = 1
- maxplayers = maximum player count for the game; when missing it's replaced with functional max of 4 or 8 or 99 depending on game type
- playingtime = in minutes, expected play length; extreme outliers common in wargames and TTRPGs - these have been cleaned from the dataset and replaced with 720 minutes
- minage = minimum suggested player age; set to 14 if it was blank
- boardgamecategory = assigned by BGG users or game publisher; see below for handling blanks
- boardgamemechanic = assigned by BGG; see below for handling blanks
- boardgamefamily = provided occasionally by BGG and contains a wide variety of information that's hard to standardize
- boardgamedesigner = provided occasionally by BGG when the designer's name is known
- usersrated = how many users have provided a rating on the game
- average = the 1-10 average ranking for the game (raw average of all provided ratings by BGG members)
- bayesaverage = the 1-10 average with a Bayesean correction to pull games with lower review counts toward the center (5.5)
- Board Game Rank = the 1-10 "Geek Rating" officially applied by BGG to games using their own mix of math techniques
- averageweight = the complexity / feel of the game as rated by players on BGG, from 1-10

There are other fields in the data set which the app does not use, so they are not listed here. 

**These categories have been calculated and added to the raw data set for the app to use:** 

- tags = developer's proprietary tagging system to assist with game recommendations
- category_list = Python-friendly normalized with dashes versions of the ~190 categories extracted from the BGG data 'boardgamecategory'
- mech_list = Python-friendly normalized with dashes versions of the ~90 mechanics extracted from the BGG data 'boardgamemechanic'
- tags_str = stringified versions of tag column used by internal processes
- categories_str = stringified versions of category_list column used by internal processes
- mechanics_str = stringified versions of mech_list column used by internal processes
- minplayers_scaled = 'minplayers' column converted to scaled number between 0-1
- maxplayers_scaled = 'maxplayers' column converted to scaled number between 0-1
- playingtime_scaled = 'playingtime' column converted to scaled number between 0-1
- averageweight_scaled = 'averageweight' column converted to scaled number between 0-1
- description_clean = the updated 'description' information with text errors and artifacts scrubbed

**Sample row of data, comma delimited:**

38,224517,Brass: Birmingham,https://cf.geekdo-images.com/x3zxjr-Vw5iU4yDPg70Jgw__thumb/img/o18rjEemoWaVru9Y2TyPwuIaRfE=/fit-in/200x150/filters:strip_icc()/pic3490053.jpg, https://cf.geekdo-images.com/x3zxjr-Vw5iU4yDPg70Jgw__original/img/FpyxH41Y6_ROoePAilPNEhXnzO8=/0x0/filters:format(jpeg)/pic3490053.jpg, "Brass: Birmingham is an economic strategy game sequel to Martin Wallace's 2007 masterpiece, Brass. Brass: Birmingham tells the story of competing entrepreneurs in Birmingham during the industrial revolution between the years of 1770 and 1870.  It offers a very different story arc and experience from its predecessor. As in its predecessor, you must develop, build and establish your industries and network in an effort to exploit low or high market demands. The game is played over two halves: the canal era (years 1770-1830) and the rail era (years 1830-1870). To win the game, score the most VPs. VPs are counted at the end of each half for the canals, rails and established (flipped) industry tiles.  Each round, players take turns according to the turn order track, receiving two actions to perform any of the following actions (found in the original game):  1) Build - Pay required resources and place an industry tile. 2) Network - Add a rail / canal link, expanding your network. 3) Develop - Increase the VP value of an industry. 4) Sell - Sell your cotton, manufactured goods and pottery. 5) Loan - Take a &pound;30 loan and reduce your income.  Brass: Birmingham also features a new sixth action:  6) Scout - Discard three cards and take a wild location and wild industry card. (This action replaces Double Action Build in original Brass.)  ",2018,2,4,120,14,"['Economy &  Systems', 'Historic Setting', 'War Gaming']","['Age of Reason', 'Economic', 'Industry / Manufacturing', 'Post-Napoleonic', 'Trains', 'Transportation']","['Hand Management', 'Income', 'Loans', 'Market', 'Multi-Use Cards', 'Network and Route Building', 'Tags', 'Tech Trees / Tech Tracks', 'Turn Order: Stat-Based', 'Variable Set-up']","['Cities: Birmingham (England)', 'Components: Map (Regional scale)', 'Components: Multi-Use Cards', 'Country: England', 'Crowdfunding: Kickstarter', 'Crowdfunding: Spieleschmiede', 'Digital Implementations: Steam', 'Digital Implementations: Tabletopia', 'Digital Implementations: VASSAL', 'Food & Drink: Beer', 'Game: Brass', 'History: Industrial Revolution', 'Misc: LongPack Games', 'Misc: Watch It Played How To Videos', 'Occupation: Engineer', 'Organizations: The Game Artisans of Canada', 'Theme: Canals']","['Gavan Brown', 'Matt Tolman', 'Martin Wallace']",49988,8.58506,8.40871,1,1,,1.41723,3.8703,"['Age of Reason', 'Economic', 'Industry / Manufacturing', 'Post-Napoleonic', 'Trains', 'Transportation']","['Hand Management', 'Income', 'Loans', 'Market', 'Multi-Use Cards', 'Network and Route Building', 'Tags', 'Tech Trees / Tech Tracks', 'Turn Order: Stat-Based', 'Variable Set-up']",Economy_&_Systems Historic_Setting War_Gaming,Age_of_Reason Economic Industry_/_Manufacturing Post-Napoleonic Trains Transportation,Hand_Management Income Loans Market Multi-Use_Cards Network_and_Route_Building Tags Tech_Trees_/_Tech_Tracks Turn_Order:_Stat-Based Variable_Set-up,0.111111111,0.030612245,0.16550765,0.77406,"Brass: Birmingham is an economic strategy game sequel to Martin Wallace's 2007 masterpiece, Brass. Brass: Birmingham tells the story of competing entrepreneurs in Birmingham during the industrial revolution between the years of 1770 and 1870. It offers a very different story arc and experience from its predecessor. As in its predecessor, you must develop, build and establish your industries and network in an effort to exploit low or high market demands. The game is played over two halves: the canal era (years 1770-1830) and the rail era (years 1830-1870). To win the game, score the most VPs. VPs are counted at the end of each half for the canals, rails and established (flipped) industry tiles. Each round, players take turns according to the turn order track, receiving two actions to perform any of the following actions (found in the original game): 1) Build - Pay required resources and place an industry tile. 2) Network - Add a rail / canal link, expanding your network. 3) Develop - Increase the VP value of an industry. 4) Sell - Sell your cotton, manufactured goods and pottery. 5) Loan - Take a £30 loan and reduce your income. Brass: Birmingham also features a new sixth action: 6) Scout - Discard three cards and take a wild location and wild industry card. (This action replaces Double Action Build in original Brass.)"

---
## Types of Files

This app makes use of

- .csv files for raw data transfer and simple cleaning; 
- .npy files occasionnally for internal calculations
- .parquet files for storing flat DataFrames for other applications to use
- .pkl files for some internal calculations

