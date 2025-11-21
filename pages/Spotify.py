import streamlit as st
import plotly.express as px
import pandas as pd

df = pd.read_csv('spotify.csv')
st.title("Explore the insights of Spotify Dataset here🎵")
st.dataframe(df)
st.write(df.columns)


artist_counts = (
    df.groupby("artists")
    .size()
    .reset_index(name="track_count")
    .sort_values("track_count", ascending=False)
    .head(10)
)

fig = px.bar(
    artist_counts,
    x="artists",
    y="track_count",
    title="Top 10 Artists by Number of Tracks",
)

st.plotly_chart(fig, use_container_width=True)



genre_counts = (
    df["track_genre"]
    .value_counts()
    .reset_index()
)

genre_counts.columns = ["genre", "count"]
fig2 = px.bar(
    genre_counts.head(15),
    x="genre",
    y="count",
    title="Top 15 Genres by Number of Tracks"
)

st.plotly_chart(fig2, use_container_width=True)


fig3 = px.scatter(
    df,
    x="energy",
    y="danceability",
    color="popularity",
    title="Energy vs Danceability"
)
st.plotly_chart(fig3, use_container_width=True)


top_songs = df.nlargest(10, "popularity")[["track_name", "popularity"]]

fig4 = px.bar(
    top_songs,
    x="track_name",
    y="popularity",
    title="Top 10 Most Popular Songs"
)

fig4.update_layout(xaxis_tickangle=45)
st.plotly_chart(fig4, use_container_width=True)



