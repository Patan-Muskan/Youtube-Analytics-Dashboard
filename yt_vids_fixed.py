import sys
from googleapiclient.discovery import build
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("YOUTUBE_CHANNEL_ID")

sys.stdout.write("Starting...\n")
sys.stdout.flush()

youtube = build("youtube", "v3", developerKey=API_KEY)

sys.stdout.write("Fetching channel info...\n")
sys.stdout.flush()

# get uploads playlist id
res = youtube.channels().list(
    part="contentDetails",
    id=CHANNEL_ID
).execute()

uploads_playlist = res["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
sys.stdout.write(f"Found uploads playlist: {uploads_playlist}\n")
sys.stdout.flush()

videos = []
next_page = None

while True:
    sys.stdout.write(f"Fetching page... (total so far: {len(videos)})\n")
    sys.stdout.flush()
    
    pl = youtube.playlistItems().list(
        part="snippet",
        playlistId=uploads_playlist,
        maxResults=50,
        pageToken=next_page
    ).execute()

    for item in pl["items"]:
        videos.append({
            "video_id": item["snippet"]["resourceId"]["videoId"],
            "title": item["snippet"]["title"],
            "published": item["snippet"]["publishedAt"]
        })

    next_page = pl.get("nextPageToken")
    if not next_page:
        break

df = pd.DataFrame(videos)

sys.stdout.write(f"\nVideos fetched: {len(df)}\n")
sys.stdout.write("\nFirst 5 videos:\n")
sys.stdout.write(str(df.head()) + "\n")
sys.stdout.flush()

df.to_csv("videos.csv", index=False)
sys.stdout.write("\nSaved to videos.csv\n")
sys.stdout.flush()
