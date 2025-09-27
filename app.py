import streamlit as st
import pickle
import pandas as pd
import requests

st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("🎬 Movie Recommender System")

# Get poster from TMDB
def get_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=aceec9890245c2cd632a4fffe5317e46&language=en-US"
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path')
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    else:
        return "https://via.placeholder.com/500x750?text=No+Poster"

# Load data
with open("movies_dict.pkl", 'rb') as f:
    movies_dic = pickle.load(f)
    movie = pd.DataFrame(movies_dic)

with open("similarity.pkl","rb") as f:
    similarity = pickle.load(f)

# Recommendation function
def recommend(movie_title):
    movie_index = movie[movie["title"] == movie_title].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended, posters = [], []
    for i in movies_list:
        movie_id = movie.iloc[i[0]].movie_id
        recommended.append(movie.iloc[i[0]].title)
        posters.append(get_poster(movie_id))
    return recommended, posters

# UI
selected = st.selectbox("🎥 Choose a movie:", movie['title'].values)

if st.button("Recommend"):
    names, posters = recommend(selected)

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.image(posters[idx], use_container_width=True)  # Updated parameter
            st.markdown(f"<p style='text-align:center; font-weight:bold;'>{names[idx]}</p>", unsafe_allow_html=True)

