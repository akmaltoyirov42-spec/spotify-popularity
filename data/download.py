"""
Downloads the Spotify tracks dataset.
Source: tidytuesday / spotify — no API key needed.
~30k songs with audio features.
"""
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent / "spotify_tracks.csv"
URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-21/spotify_songs.csv"

if OUT.exists():
    print(f"already have it: {OUT}")
else:
    print("downloading...")
    urllib.request.urlretrieve(URL, OUT)
    print(f"saved -> {OUT}  ({OUT.stat().st_size / 1024:.0f} KB)")
