import requests
import pandas as pd
import os

schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

os.makedirs("data/raw/live_nav", exist_ok=True)

for name, code in schemes.items():

    print(f"\nFetching {name} ({code})")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        print("Scheme Name:", data["meta"]["scheme_name"])

        df = pd.DataFrame(data["data"])

        df.to_csv(
            f"data/raw/live_nav/{name}.csv",
            index=False
        )

        print("Saved")

    else:
        print("Failed")