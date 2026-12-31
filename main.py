from relaunch import reopen_spotify
from config import config
import time
import asyncio
from spotify_session import check_current_playing, play_spotify, get_current_spotify_session

def main():

    #setup
    #config returns the found path on data.json for the spotify app
    spotify_path, spotify_should_reopen = config()



    #loop
    #testing loop 
    running=True
    while running:
        session = asyncio.run(get_current_spotify_session())
        reopen_spotify(spotify_should_reopen, spotify_path)
        if spotify_should_reopen: 
            while not (asyncio.run(play_spotify(spotify_session=session))):
                time.sleep(0.1)
            
            time.sleep(10) 
        else: break


if __name__=="__main__":
    main()