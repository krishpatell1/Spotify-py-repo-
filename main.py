import spotipy 
from spotipy.oauth2 import SpotifyOAuth
import streamlit as st
import pandas as pd
import os 

ClIENT_ID = os.environ.get ('CLIENT_ID')
CLIENT_SECRET = os.environ.get( 'CLIENT_SECRET')
REDIRECT_URI = 'https://localhost:5000'

sp = spotipy.Spotify (
    auth_manager=SpotifyOAuth(
        client_id=ClIENT_ID,
        client_sercet=CLIENT_SECRET,
        redorect_uri = REDIRECT_URI
        scope= 'user-top-read'

    )
)

st.set_page_config(page_title='Spotify Analysis', page_icon= ':musical_note:')
st.title('Analysis For Your Top Songs')
st.write ("Discover insights about your Spotify listening habits before the spotify wrappeed")

top_tracks = sp.current_user_top_tracks(limit=25, time_range='medium_term')
track_ids = [track ['id'] for track in top_tracks['items']]
audio_features = sp.audio_features(track_ids)

df = pd.DataFrame(audio_features)
df['track_name'] = [track ['name'] for track in top_tracks ['items']]
df = df[['track_name', 'danceability', 'energy', 'valence']]
df.set_index('track_name', inplace=True)

st.subheader ('Audio Analysis for Top Tracks')
st.bar_chart(df, hieght=500)