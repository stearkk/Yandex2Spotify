import spotipy
from spotipy.oauth2 import SpotifyOAuth

def authorisation(client_id, client_secret):
    try:
        sp =  spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri='http://127.0.0.1:8888/callback',
            scope="user-library-read playlist-modify-private",
        ))  
        
        user_info = sp.current_user()
        return sp, f'✅ Successful authorization to Spotify: {user_info["display_name"]}'
    
    except Exception as e:
        return None,   f'❌ Spotify Authoriztion error: {e}'
        
        
def find_track(sp, track_query):
    try:
        info = sp.search(q=track_query, type='track', limit=1)
        if info['tracks']['items']:
            return info['tracks']['items'][0]['uri'], None
        else:
            return None, f"❌ Track not found: '{track_query}'"
    except Exception as e:
        return None, f"❌ Search error '{track_query}': {e}"
    
def get_list_of_tracks(sp, tracks):
    spotify_uris = []
    for i, track_query in enumerate(tracks, 1):
        uri, message = find_track(sp, track_query)
        if uri:
            spotify_uris.append(uri)
        if message:
            print(message)
        if(i%50 == 0):
            print(f"Processed {i}/{len(tracks)}")
            
    return spotify_uris
    
    
def create_playlist(sp, tracks_uris, playlist_name='favss', inform=True):
    try:
        user_id = sp.current_user()['id']
        
        playlist = sp.user_playlist_create(
            user=user_id,
            name=playlist_name,
            public=False
        )
        
        for i in range(0, len(tracks_uris), 100):
            batch = tracks_uris[i:i+100]
            sp.playlist_add_items(playlist_id=playlist['id'], items=batch)
            if inform:
                print(f"Add {min(i+100, len(tracks_uris))}/{len(tracks_uris)} tracks")
            
        return playlist['external_urls']['spotify'], f"✅ Playlist succesfully created: {playlist['external_urls']['spotify']}"
    
    except Exception as e:
        return None, f"❌ Playlist creating error: {e}"
    