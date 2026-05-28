from pathlib import Path

import pandas as pd


DATASET_PATH = Path("matches.csv")
SAMPLE_DATASET_PATH = Path("sample_matches.csv")
SPECIFIC_VENUE = "M Chinnaswamy Stadium"


SAMPLE_MATCHES = [
    {
        "id": 1,
        "season": 2017,
        "city": "Hyderabad",
        "date": "2017-04-05",
        "team1": "Sunrisers Hyderabad",
        "team2": "Royal Challengers Bangalore",
        "toss_winner": "Royal Challengers Bangalore",
        "toss_decision": "field",
        "winner": "Sunrisers Hyderabad",
        "player_of_match": "Yuvraj Singh",
        "venue": "Rajiv Gandhi International Stadium",
    },
    {
        "id": 2,
        "season": 2017,
        "city": "Pune",
        "date": "2017-04-06",
        "team1": "Mumbai Indians",
        "team2": "Rising Pune Supergiant",
        "toss_winner": "Rising Pune Supergiant",
        "toss_decision": "field",
        "winner": "Rising Pune Supergiant",
        "player_of_match": "SPD Smith",
        "venue": "Maharashtra Cricket Association Stadium",
    },
    {
        "id": 3,
        "season": 2017,
        "city": "Rajkot",
        "date": "2017-04-07",
        "team1": "Gujarat Lions",
        "team2": "Kolkata Knight Riders",
        "toss_winner": "Kolkata Knight Riders",
        "toss_decision": "field",
        "winner": "Kolkata Knight Riders",
        "player_of_match": "CA Lynn",
        "venue": "Saurashtra Cricket Association Stadium",
    },
    {
        "id": 4,
        "season": 2017,
        "city": "Indore",
        "date": "2017-04-08",
        "team1": "Rising Pune Supergiant",
        "team2": "Kings XI Punjab",
        "toss_winner": "Kings XI Punjab",
        "toss_decision": "field",
        "winner": "Kings XI Punjab",
        "player_of_match": "GJ Maxwell",
        "venue": "Holkar Cricket Stadium",
    },
    {
        "id": 5,
        "season": 2017,
        "city": "Bangalore",
        "date": "2017-04-08",
        "team1": "Royal Challengers Bangalore",
        "team2": "Delhi Daredevils",
        "toss_winner": "Royal Challengers Bangalore",
        "toss_decision": "bat",
        "winner": "Royal Challengers Bangalore",
        "player_of_match": "KM Jadhav",
        "venue": "M Chinnaswamy Stadium",
    },
    {
        "id": 6,
        "season": 2018,
        "city": "Mumbai",
        "date": "2018-04-07",
        "team1": "Mumbai Indians",
        "team2": "Chennai Super Kings",
        "toss_winner": "Chennai Super Kings",
        "toss_decision": "field",
        "winner": "Chennai Super Kings",
        "player_of_match": "DJ Bravo",
        "venue": "Wankhede Stadium",
    },
    {
        "id": 7,
        "season": 2018,
        "city": "Bangalore",
        "date": "2018-04-13",
        "team1": "Royal Challengers Bangalore",
        "team2": "Kings XI Punjab",
        "toss_winner": "Royal Challengers Bangalore",
        "toss_decision": "field",
        "winner": "Royal Challengers Bangalore",
        "player_of_match": "UT Yadav",
        "venue": "M Chinnaswamy Stadium",
    },
    {
        "id": 8,
        "season": 2018,
        "city": "Kolkata",
        "date": "2018-04-14",
        "team1": "Kolkata Knight Riders",
        "team2": "Sunrisers Hyderabad",
        "toss_winner": "Sunrisers Hyderabad",
        "toss_decision": "field",
        "winner": "Sunrisers Hyderabad",
        "player_of_match": "B Kumar",
        "venue": "Eden Gardens",
    },
    {
        "id": 9,
        "season": 2019,
        "city": "Chennai",
        "date": "2019-03-23",
        "team1": "Royal Challengers Bangalore",
        "team2": "Chennai Super Kings",
        "toss_winner": "Chennai Super Kings",
        "toss_decision": "field",
        "winner": "Chennai Super Kings",
        "player_of_match": "Harbhajan Singh",
        "venue": "MA Chidambaram Stadium",
    },
    {
        "id": 10,
        "season": 2019,
        "city": None,
        "date": "2019-03-24",
        "team1": "Kolkata Knight Riders",
        "team2": "Sunrisers Hyderabad",
        "toss_winner": "Kolkata Knight Riders",
        "toss_decision": "field",
        "winner": "Kolkata Knight Riders",
        "player_of_match": "AD Russell",
        "venue": "Eden Gardens",
    },
]


def print_section(title):
    print(f"\n{title}")
    print("-" * len(title))


def create_sample_dataset():
    pd.DataFrame(SAMPLE_MATCHES).to_csv(SAMPLE_DATASET_PATH, index=False)
    return SAMPLE_DATASET_PATH


def get_dataset_path():
    if DATASET_PATH.exists():
        return DATASET_PATH

    print("matches.csv not found, so a small sample dataset is being used.")
    print("To use Kaggle data, place the real file as matches.csv in this folder.")
    return create_sample_dataset()


dataset_path = get_dataset_path()
matches = pd.read_csv(dataset_path)

print_section("Dataset Loaded")
print(f"File used: {dataset_path}")
print(f"Rows and columns: {matches.shape}")

print_section("First 5 Rows")
print(matches.head())

print_section("Dataset Info")
matches.info()

print_section("Statistical Summary")
print(matches.describe(include="all"))

print_section("Null Values Before Drop")
print(matches.isnull().sum())

clean_matches = matches.dropna()

print_section("Rows After Dropping Incomplete Rows")
print(f"Before dropna: {len(matches)}")
print(f"After dropna: {len(clean_matches)}")

print_section("Total Matches Played Each Season")
matches_per_season = clean_matches["season"].value_counts().sort_index()
print(matches_per_season)

print_section("Team With Most Match Wins Overall")
team_wins = clean_matches["winner"].value_counts()
print(team_wins)
print(f"\nTop team: {team_wins.index[0]} with {team_wins.iloc[0]} wins")

print_section(f"Matches Played At {SPECIFIC_VENUE}")
venue_matches = clean_matches[clean_matches["venue"] == SPECIFIC_VENUE]
print(venue_matches[["season", "date", "team1", "team2", "winner", "venue"]])

print_section("Top 5 Player of the Match Award Winners")
top_players = clean_matches["player_of_match"].value_counts().head(5)
print(top_players)

print_section("Bonus: Win Percentage When Batting First vs Fielding First")
matches_with_batting_team = clean_matches.copy()
matches_with_batting_team["batting_first_team"] = matches_with_batting_team.apply(
    lambda row: row["toss_winner"]
    if row["toss_decision"] == "bat"
    else row["team2"]
    if row["toss_winner"] == row["team1"]
    else row["team1"],
    axis=1,
)
matches_with_batting_team["fielding_first_team"] = matches_with_batting_team.apply(
    lambda row: row["team2"]
    if row["batting_first_team"] == row["team1"]
    else row["team1"],
    axis=1,
)
matches_with_batting_team["batting_first_won"] = (
    matches_with_batting_team["winner"]
    == matches_with_batting_team["batting_first_team"]
)
matches_with_batting_team["fielding_first_won"] = (
    matches_with_batting_team["winner"]
    == matches_with_batting_team["fielding_first_team"]
)

batting_first_summary = (
    matches_with_batting_team.groupby("batting_first_team")
    .agg(
        matches_batting_first=("id", "count"),
        wins_batting_first=("batting_first_won", "sum"),
    )
    .reset_index()
)
batting_first_summary["batting_first_win_percentage"] = (
    batting_first_summary["wins_batting_first"]
    / batting_first_summary["matches_batting_first"]
    * 100
).round(2)

fielding_first_summary = (
    matches_with_batting_team.groupby("fielding_first_team")
    .agg(
        matches_fielding_first=("id", "count"),
        wins_fielding_first=("fielding_first_won", "sum"),
    )
    .reset_index()
)
fielding_first_summary["fielding_first_win_percentage"] = (
    fielding_first_summary["wins_fielding_first"]
    / fielding_first_summary["matches_fielding_first"]
    * 100
).round(2)

win_percentage = batting_first_summary.merge(
    fielding_first_summary,
    left_on="batting_first_team",
    right_on="fielding_first_team",
    how="outer",
)
win_percentage["team"] = win_percentage["batting_first_team"].fillna(
    win_percentage["fielding_first_team"]
)
win_percentage = win_percentage[
    [
        "team",
        "matches_batting_first",
        "wins_batting_first",
        "batting_first_win_percentage",
        "matches_fielding_first",
        "wins_fielding_first",
        "fielding_first_win_percentage",
    ]
].fillna(0)

print(win_percentage.sort_values("team").to_string(index=False))
