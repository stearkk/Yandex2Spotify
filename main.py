from yandex_music import ClientAsync
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import asyncio


print('==========Hello< Please enter information about your accaunt==========')
print('for Yandex Music token click this link and copy your token from searchbar')
print('https://www.icloud.com/shortcuts/a712ce8beb1744bdba51330ed42b2e43')
YANDEX_TOKEN =      input('YANDEX-MUSIC TOKEN:    ')
print('for get informatino about your spotify go to their website and press "create app"')
print('https://developer.spotify.com/dashboard')
SPOTIFY_CLIENT_ID = input('SPOTIFY CLIENT-ID:     ')
SPOTIFY_SECRET =    input('SPOTIFY CLIENT-SECRET: ')

async def get_ym_authorized_client():
    try:
        print('====================Authorization to Yandex Music====================')
        client = ClientAsync(YANDEX_TOKEN)
        await client.init()
        print('✅ Successful Authorization')
        return client
    
    except Exception as e:
        print(f'❌ Error while authorization to YM: {e}')
        return None

def initialize_spotify():
    print('=======================Authorization to Spotify=======================')
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_SECRET,
            redirect_uri='http://127.0.0.1:8888/callback',
            scope="user-library-read playlist-modify-private",
            cache_path=".spotify_cache"  
        ))

        user_info = sp.current_user()
        print(f'✅ Successful authorization to Spotify: {user_info["display_name"]}')
        return sp
    
    except Exception as e:
        print(f'❌ Spotify Authoriztion error: {e}')
        return None
    


def search_spotify_track(sp, track_query):
    try:
        results = sp.search(q=track_query, type='track', limit=1)
        if results['tracks']['items']:
            return results['tracks']['items'][0]['uri']
    except Exception as e:
        print(f"❌ Search error '{track_query}': {e}")
        return None

def create_spotify_playlist(sp, track_uris, playlist_name='favs'):
    try:
        user_id = sp.current_user()['id']
        print(f'🆔 User ID: {user_id}')
        
        playlist = sp.user_playlist_create(
            user=user_id,
            name=playlist_name,
            public=False,
            description='my fav music from Yandex'
        )
        
        if track_uris:
            for i in range(0, len(track_uris), 100):
                batch = track_uris[i:i+100]
                sp.playlist_add_items(playlist_id=playlist['id'], items=batch)
                print(f"Add {min(i+100, len(track_uris))}/{len(track_uris)} tracks")
            
        print(f"✅ Playlist succesfully created: {playlist['external_urls']['spotify']}")
        return playlist['external_urls']['spotify']
        
    except Exception as e:
        print(f"❌ Playlist creating error: {e}")
        return None


async def main():
    client = await get_ym_authorized_client()
    if not client:
        return
    
    try:
        print('======================Gettin leked tracks=======================')
        likes_tracks = await client.users_likes_tracks()
        print('==========================Processing tracks==========================')
        
        tracks = []
        tasks = []
        
        for track_short in likes_tracks:
            task = track_short.fetch_track_async()
            tasks.append(task)

        fetched_tracks = await asyncio.gather(*tasks, return_exceptions=True)

        for i, track in enumerate(fetched_tracks, 1):
            if isinstance(track, Exception):
                print(f"❌ Error while geting tracks {i}: {track}")
            else:
                artists = ', '.join(artist.name for artist in track.artists)
                track_info = f"{artists} {track.title}"
                #print(f"{i:4d}. {track_info}")
                tracks.append(track_info)
        
        print(f'====================Ready! Processed {len(tracks)} tracks====================')
        
            
    except Exception as e:
        print(f"Error while processing tracks: {e}")
    
    tracks.reverse()
    

    sp = initialize_spotify()
    print('====================Searchng tracks in Spotify====================')
    spotify_uris = []
    
    for i, track_query in enumerate(tracks, 1):
            spotify_uri = search_spotify_track(sp, track_query)
            if spotify_uri:
                spotify_uris.append(spotify_uri)
            if i % 50 == 0:
                print(f"Processed {i}/{len(tracks)}")
    
    print(f'✅ Found {len(spotify_uris)} tracks in Spotify')
    
    if spotify_uris:
            playlist_url = create_spotify_playlist(sp, spotify_uris)
    

if __name__ == '__main__':
    asyncio.run(main())