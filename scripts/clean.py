from pathlib import Path
import pandas as pd

VALID_EVENT_TYPES = {
    "click",
    "view",
    "purchase",
    "signup",
    "login",
    "logout",
}

df = pd.read_csv("data/raw/events.csv")

df = df.dropna()

df = df[df["event_type"].isin(VALID_EVENT_TYPES)]
df = df[df["duration_seconds"] > 0]

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    format="mixed",
    errors="coerce",
).dt.strftime("%Y-%m-%dT%H:%M:%S")

df = df.dropna()
Path("data/clean").mkdir(parents=True, exist_ok=True)
df.to_csv("data/clean/events.csv", index=False)