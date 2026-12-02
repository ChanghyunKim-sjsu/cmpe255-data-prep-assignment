"""Create the two small CSV files that are uploaded to the Colab Data Science Agent."""
import os

import kagglehub
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(OUT, exist_ok=True)

airbnb = kagglehub.dataset_download("dgomonov/new-york-city-airbnb-open-data")
df = pd.read_csv(os.path.join(airbnb, "AB_NYC_2019.csv"))
df.drop(columns=["host_id", "host_name"]).to_csv(os.path.join(OUT, "airbnb_for_agent.csv"), index=False)

power = kagglehub.dataset_download("uciml/electric-power-consumption-data-set")
raw = pd.read_csv(os.path.join(power, "household_power_consumption.txt"), sep=";", na_values=["?"], low_memory=False)
raw.index = pd.to_datetime(raw.pop("Date") + " " + raw.pop("Time"), format="%d/%m/%Y %H:%M:%S")
raw = raw.astype(float)
hourly = raw.resample("h").mean()
hourly[raw["Global_active_power"].notna().resample("h").sum() < 30] = float("nan")
hourly.rename_axis("datetime").to_csv(os.path.join(OUT, "power_hourly_for_agent.csv"))
print("written to", OUT)
