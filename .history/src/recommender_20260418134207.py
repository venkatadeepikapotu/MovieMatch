import pandas as pd
from surprise import Dataset, Reader, SVD
from surprise.model_selection import train_test_split


class MovieRecommender:
    def __init__(self):
        self.model = SVD()
        self.movies = None
        self.ratings = None
        self.trainset = None

    def fit(self, ratings: pd.DataFrame, movies: pd.DataFrame) -> None:
        self.ratings = ratings
        self.movies = movies

        reader = Reader(rating_scale=(0.5, 5.0))
        data = Dataset.load_from_df(ratings[["userId", "movieId", "rating"]], reader)
        trainset = data.build_full_trainset()

        self.model.fit(trainset)
        self.trainset = trainset

    def get_user_seen_movies(self, user_id: int):
        user_ratings = self.ratings[self.ratings["userId"] == user_id]
        return set(user_ratings["movieId"].tolist())

    def recommend_for_user(self, user_id: int, top_n: int = 10) -> pd.DataFrame:
        seen_movies = self.get_user_seen_movies(user_id)
        all_movie_ids = self.movies["movieId"].tolist()

        unseen_movies = [movie_id for movie_id in all_movie_ids if movie_id not in seen_movies]

        predictions = []
        for movie_id in unseen_movies:
            pred = self.model.predict(user_id, movie_id)
            predictions.append((movie_id, pred.est))

        predictions.sort(key=lambda x: x[1], reverse=True)
        top_predictions = predictions[:top_n]

        recommended_ids = [movie_id for movie_id, _ in top_predictions]
        scores = {movie_id: score for movie_id, score in top_predictions}

        recommended_movies = self.movies[self.movies["movieId"].isin(recommended_ids)].copy()
        recommended_movies["predicted_rating"] = recommended_movies["movieId"].map(scores)

        return recommended_movies.sort_values(by="predicted_rating", ascending=False)[
            ["movieId", "title", "genres", "predicted_rating"]
        ]

    def get_valid_user_ids(self):
        return sorted(self.ratings["userId"].unique().tolist())