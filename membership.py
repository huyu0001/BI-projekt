import requests
import pandas as pd

url = "https://alicecph.com/wp-json/memberships/v1/count"

headers = {
    "x-api-key": "14drs63hf6d7"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()

    rows = []

    for tier_name, member_count in data["tiers"].items():
        rows.append({
            "membership_type": tier_name,
            "member_count": member_count,
            "total_members": data["count"],
            "fetched_at": data["fetched_at"]
        })

    df = pd.DataFrame(rows)

    # OVERSKRIVER filen 
    df.to_csv("membership_data.csv", index=False)

    print("Data hentet og gemt korrekt")

else:
    print("Fejl:", response.status_code)