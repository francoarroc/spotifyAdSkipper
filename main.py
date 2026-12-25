from relaunch import reopenSpotify
from config import config
import time



def main():

    #setup
    #config returns the found path on data.json for the spotify app
    spotify_path = config()
    spotify_should_reopen = True


    #loop
    #testing loop 
    running=True
    while running:
        
        reopenSpotify(spotify_should_reopen, spotify_path)
        time.sleep(7.5)


if __name__=="__main__":
    main()