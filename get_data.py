import requests
import pandas as pd

url = "https://alicecph.com/wp-json/memberships/v1/count"

headers = {
    "x-api-key": "14drs63hf6d7"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()

    df = pd.DataFrame([data])

    df.to_csv("data.csv", index=False)

    print("Data hentet og gemt som data.csv")
else:
    print("Fejl:", response.status_code, response.text)