import requests
import os

url = "https://zenodo.org/records/5807719/files/hERG_Dataset.csv?download=1"
output_path = "download/hERG_dataset.csv"

os.makedirs("download", exist_ok=True)

print(f"Downloading from {url}...")
response = requests.get(url, allow_redirects=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    f.write(response.content)

print(f"Downloaded to {output_path}")
