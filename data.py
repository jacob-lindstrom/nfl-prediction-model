from pathlib import Path
import nflreadpy as nfl
from nflreadpy.config import update_config

update_config(
    cache_mode="filesystem",
    cache_dir=Path(__file__).parent / "Cache",
    cache_duration=86400,
)

columns = ["season", "week", "game_id", "season_type", "rusher_player_id",
           "receiver_player_id", "passer_player_id", "rusher_player_name",
           "passer_player_name", "receiver_player_name", "rushing_yards", 
           "receiving_yards", "passing_yards", "complete_pass", "pass_attempt",
           "sack", "posteam", "defteam", "yards_gained"]

def load_play_by_play(seasons):
    pbp = nfl.load_pbp(seasons) 
    pbp = pbp.select(columns)      
    pbp_pandas = pbp.to_pandas()  
    regular = pbp_pandas[pbp_pandas["season_type"] == "REG"]     
    return regular

def load_games(seasons):
    games = nfl.load_schedules(seasons)
    games = games.select(["game_id", "season", "week", "game_type",
                              "home_team", "away_team", "home_score",
                              "away_score", "spread_line", "total_line"])
    games_pandas = games.to_pandas()
    regular = games_pandas[games_pandas["game_type"] == "REG"]

    regular["margin"] = regular["home_score"] - regular["away_score"]
    regular["total"] = regular["home_score"] + regular["away_score"]

    moved_teams = {"OAK": "LV", "SD": "LAC"}
    regular["home_team"] = regular["home_team"].replace(moved_teams)
    regular["away_team"] = regular["away_team"].replace(moved_teams)

    return regular
