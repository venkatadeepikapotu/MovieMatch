import os
import zipfile
import requests
import pandas as pd

DATA_URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
DATA_DIR = "data"
ZIP_PATH = os.path.join(DATA_DIR, "ml-latest-small.zip")
EXTRACTED_DIR = os.path.join(DATA_DIR, "ml-latest-small")


def download_dataset() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)

    if os.path.exists(EXTRACTED_DIR):
        return

    if not os.path.exists(ZIP_PATH):
        print("Downloading dataset...")
        response = requests.get(DATA_URL, timeout=60)
        response.raise_for_status()
        with open(ZIP_PATH, "wb") as f:
            f.write(response.content)

    print("Extracting dataset...")
    with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
        zip_ref.extractall(DATA_DIR)


def load_data():
    download_dataset()

    ratings_path = os.path.join(EXTRACTED_DIR, "ratings.csv")
    movies_path = os.path.join(EXTRACTED_DIR, "movies.csv")

    ratings = pd.read_csv(ratings_path)
    movies = pd.read_csv(movies_path)

    return ratings, movies