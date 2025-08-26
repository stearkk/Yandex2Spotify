from yandex_music import ClientAsync
import asyncio

async def get_authorized_client(token):
    try:
        client = ClientAsync(token)
        await client.init()
        return client, '✅ Successful Authorization'
    
    except Exception as e:
        return None, f'❌ Error while authorization to YM: {e}'
    

async def process_tracks(liked_tracks):
    try:
        tracks = []
        tasks  = []
        
        for track in liked_tracks:
            task = track.fetch_track_async()
            tasks.append(task)
        
        fetched_tracks = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, track in enumerate(fetched_tracks, 1):
            if isinstance(track, Exception):
                print(f"❌ Error while geting tracks {i}: {track}")
            else:
                artists = ', '.join(artist.name for artist in track.artists)
                tracks.append(f"{artists} {track.title}")
                
        tracks.reverse()
                
        return tracks, f"✅ {len(tracks)} tracks successfuly processed"
                
    except Exception as e:
        return None, f"❌ Error while processing tracks: {e}"
    

