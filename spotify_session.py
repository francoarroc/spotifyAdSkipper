import asyncio
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSession as MediaSession,
    GlobalSystemMediaTransportControlsSessionManager as MediaManager,
)
import json
import pathlib

async def checkCurrentPlaying(spotify_session: MediaSession ,history_path: pathlib.path) -> bool:


#what i need to do
#start a loop
#have the loop subscribe to media manager to listen to spotify changes, using await, then take what is now being played and save it on history.json
#check if what was appended was an ad, if it was, return true, else false:
    adDetected = False
    loop = asyncio.Eventloop.get_running_loop()
    
    spotify_session.playback_info_changed()
    #logic to check for new data
    return adDetected



async def playSpotify(spotify_session: MediaSession | None = None):
    if not spotify_session:
        manager = await MediaManager.request_async()
        sessions = manager.get_sessions()
        for s in sessions:
            if (s.source_app_user_model_id or "").lower().startswith("spotify"):
                return await s.try_play_async()

    else: return await spotify_session.try_play_async()




async def main():
    manager = await MediaManager.request_async()
    sessions = manager.get_sessions()
    for s in sessions:
        if s.source_app_user_model_id.lower().startswith("spotify"):
            s.try_play_async()



if __name__=="__main__":
    asyncio.run(main())
    