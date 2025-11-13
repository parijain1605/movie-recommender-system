import streamlit as st
import pickle
import pandas as pd
import requests

# --- Function to safely fetch poster ---
def fetch_poster(movie_id):
    response = requests.get(
        f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=9db7ce40dda18458aefa7029032a1f14&language=en-US'
    )
    data = response.json()
    print(data)  # optional, for debugging

    # ✅ Prevent KeyError
    if 'poster_path' in data and data['poster_path']:
        return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    else:
        # Return placeholder if poster missing
        return "https://via.placeholder.com/500x750?text=No+Poster+Available"


# --- Recommend function ---
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id  # ✅ must exist in your dataset
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# --- Load data ---
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
import gzip, pickle

with gzip.open('similarity.pkl.gz', 'rb') as f:
    similarity = pickle.load(f)


# --- Streamlit App ---
st.title('🎬 Movie Recommender System')

selected_movie_name = st.selectbox(
    'Select a movie to get recommendations:',
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    st.subheader("🎥 Top 5 Recommended Movies:")
    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i])


