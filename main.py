import spotify_functions as spf
import YM_functions as ymf
import asyncio


async def main():
    #   Geting user's information
    print('============Hello< Please enter information about your accaunt============')
    print()
    print('for Yandex Music token click this link and copy your token from searchbar')
    print('https://www.icloud.com/shortcuts/a712ce8beb1744bdba51330ed42b2e43')
    #YANDEX_TOKEN =      input('YANDEX-MUSIC TOKEN:    ')
    YANDEX_TOKEN = 'y0__xCf1eOlBhje-AYgoKaA-xJ-7xeMPNN3N29-mobtkBo0F2cLMw'
    print()
    print('for get informatino about your spotify go to their website and press "create app"')
    print('https://developer.spotify.com/dashboard')
    #SPOTIFY_CLIENT_ID = input('SPOTIFY CLIENT-ID:     ')
    SPOTIFY_CLIENT_ID = 'ec2257c532514d2d90c340af7a4c504a'
    #SPOTIFY_SECRET =    input('SPOTIFY CLIENT-SECRET: ')
    SPOTIFY_SECRET = '7b38c57eaadc470887f58a9ace54210e'
    print('thank you 3>>')
    print('\n')
    
    
    #   Yandex Music
    
    #Yandex Music authorisation | getting client of yandex music
    print('===================== Authorization to Yandex Music =====================')
    client, message = await ymf.get_authorized_client(YANDEX_TOKEN)
    print(message)
    if not client:
        return
    
    #Getting liked tracks from YM
    print('=======================Getting liked tracks from YM=======================')
    liked_tracks = await client.users_likes_tracks() 
    
    #Processe liked tracks
    print('=============================Processing tracks============================')
    ym_tracks, message = await ymf.process_tracks(liked_tracks)
    print(message)
    
    
    #   Spotify
    
    #Spotify authorisation
    print('=========================Authorization to Spotify=========================')
    sp, message = spf.authorisation(SPOTIFY_CLIENT_ID, SPOTIFY_SECRET)
    print(message)
    if not sp: 
        return
    
    #Searching tracks in Spotify
    print('========================Searchng tracks in Spotify========================')
    spotify_uris = spf.get_list_of_tracks(sp, ym_tracks)
    
    #Creating spotify playlist
    print('Criating Your Playlist...')
    spf.create_playlist(sp, spotify_uris)
    
    
if __name__ == '__main__':
    asyncio.run(main())