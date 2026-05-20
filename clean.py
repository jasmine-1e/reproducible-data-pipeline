import os
import pandas as pd

valid_types = ['click', 'login', 'purchase', 'scroll', 'view']

df = pd.read_csv("data/raw/events.csv")

df = df.dropna()

df['duration_seconds'] = pd.to_numeric(df["duration_seconds"], errors='coerce').astype(int)

df = df[df["duration_seconds"]>0]

df = df[df["event_type"].astype(str).str.strip().isin(valid_types)]

df['timestamp'] = pd.to_datetime(df["timestamp"], format='mixed').dt.strftime("%Y-%m-%dT%H:%M:%S")

os.makedirs("data/clean", exist_ok=True)
df.to_csv("data/clean/events.csv")
