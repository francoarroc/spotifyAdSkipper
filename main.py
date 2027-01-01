from relaunch import reopen_spotify
from config import config
import time
import asyncio
from spotify_session import check_current_playing, play_spotify, get_current_spotify_session, check_for_session_change, check_for_ad, store_song_info
import pathlib

def main():

    #setup
    #config returns data for user settings at runtime
    spotify_path, spotify_should_reopen = config()



    #loop
    running=True
    while running:
        session = asyncio.run(get_current_spotify_session())
        asyncio.run(check_for_session_change(session))
        info = asyncio.run(check_current_playing(spotify_session=session))
        ad_detected = check_for_ad(info)
        if ad_detected:
            reopen_spotify(spotify_should_reopen, spotify_path)
            if spotify_should_reopen:
                session = asyncio.run(get_current_spotify_session()) 
                while not (asyncio.run(play_spotify(spotify_session=session))):
                    time.sleep(0.1)
            else: break
        else: store_song_info(info,path = pathlib.Path(__file__).resolve().parent / "history.json")


if __name__=="__main__":
    main()