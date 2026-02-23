import sys
from googleapiclient.discovery import build
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("YOUTUBE_CHANNEL_ID")

sys.stdout.write("Starting...\n")
sys.stdout.flush()

youtube = build("youtube", "v3", developerKey=API_KEY)
sys.stdout.write("Client built\n")
sys.stdout.flush()

request = youtube.channels().list(part="snippet,statistics", id=CHANNEL_ID)
sys.stdout.write("Request created\n")
sys.stdout.flush()

response = request.execute()
sys.stdout.write("Response received\n")
sys.stdout.flush()

ch = response["items"][0]
sys.stdout.write(f"Channel: {ch['snippet']['title']}\n")
sys.stdout.write(f"Subscribers: {ch['statistics'].get('subscriberCount')}\n")
sys.stdout.flush()
