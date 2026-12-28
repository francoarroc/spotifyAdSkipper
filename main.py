from relaunch import reopen_spotify
from config import config
import time



def main():

    #setup
    #config returns the found path on data.json for the spotify app
    spotify_path, spotify_should_reopen = config()



    #loop
    #testing loop 
    running=True
    while running:
        
        reopen_spotify(spotify_should_reopen, spotify_path)
        if spotify_should_reopen: time.sleep(7.5) 
        else: break


if __name__=="__main__":
    main()