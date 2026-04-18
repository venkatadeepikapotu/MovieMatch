import streamlit as st
from src.data_loader import load_data
from src.recommender import MovieRecommender

st.set_page_config(page_title="MovieMatch", layout="wide")

st.title("🎬 MovieMatch")
st.write("A movie recommendation system using collaborative filtering and matrix factorization.")

@st.cache_data
def get_data():
    return load_data()

@st.cache_resource
def train_model():
    ratings, movies = get_data()
    recommender = MovieRecommender()
    recommender.fit(ratings, movies)
    return recommender, ratings, movies

recommender, ratings, movies = train_model()

st.subheader("Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Ratings", f"{len(ratings):,}")
col2.metric("Movies", f"{len(movies):,}")
col3.metric("Users", f"{ratings['userId'].nunique():,}")

user_ids = recommender.get_valid_user_ids()
selected_user = st.selectbox("Select a User ID", user_ids)

top_n = st.slider("Number of Recommendations", min_value=5, max_value=20, value=10)

if st.button("Get Recommendations"):
    recommendations = recommender.recommend_for_user(selected_user, top_n=top_n)

    st.subheader(f"Top {top_n} Recommendations for User {selected_user}")
    st.dataframe(recommendations, use_container_width=True)

    st.subheader("Movies Already Rated by User")
    seen = ratings[ratings["userId"] == selected_user].merge(movies, on="movieId")
    st.dataframe(
        seen[["movieId", "title", "genres", "rating"]].sort_values(by="rating", ascending=False),
        use_container_width=True
    )