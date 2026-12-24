from pathlib import Path
import nflreadpy as nfl
from nflreadpy.config import update_config

def load_play_by_play(seasons):
    pbp = nfl.load_pbp(seasons)         # 1. load the seasons with nflreadpy
    pbp_pandas = pbp.to_pandas()   # 2. convert to pandas
    regular = pbp_pandas[pbp_pandas["season_type"] == "REG"]      # 3. keep only regular season rows
    return regular