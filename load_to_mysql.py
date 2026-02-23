import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

print("Reading CSV...")
df = pd.read_csv("videos.csv")

# ✅ FIX — convert YouTube timestamp → MySQL datetime
df["published"] = pd.to_datetime(df["published"])

print("Connecting to MySQL...")
db_user = os.getenv("MYSQL_USER")
db_password = os.getenv("MYSQL_PASSWORD")
db_host = os.getenv("MYSQL_HOST")
db_name = os.getenv("MYSQL_DATABASE")

engine = create_engine(
    f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}"
)

print("Loading into table...")
df.to_sql(
    "youtube_videos",
    engine,
    if_exists="append",
    index=False
)

print("✅ Done — data loaded")

