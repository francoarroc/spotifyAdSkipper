import asyncio
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSession as MediaSession,
    GlobalSystemMediaTransportControlsSessionManager as MediaManager
)
import pathlib
import time

async def get_current_spotify_session() -> MediaSession | None:
    timeout = time.monotonic()+10
    manager = await MediaManager.request_async()

    while time.monotonic()<timeout:
        sessions = manager.get_sessions()
        for s in sessions:
            if (s.source_app_user_model_id or "").lower().startswith("spotify"):
                return s
        await asyncio.sleep(0.1)

    
    return None


async def check_for_session_change(session: MediaSession, history_path: pathlib.Path):
    loop = asyncio.get_running_loop()
    
    pass

async def check_current_playing(spotify_session: MediaSession):
    return await spotify_session.try_get_media_properties_async()



def check_for_ad(info):
    return ( info.album_title=='' and info.track_number==0 )
    

async def play_spotify(spotify_session: MediaSession | None = None) -> bool | None:
    if not spotify_session:
        manager = await MediaManager.request_async()
        sessions = manager.get_sessions()
        for s in sessions:
            if (s.source_app_user_model_id or "").lower().startswith("spotify"):
                return await s.try_play_async()

    else: return await spotify_session.try_play_async()




def main():
    session = asyncio.run(get_current_spotify_session())
    vars = asyncio.run(check_current_playing(session))
    print(vars.album_artist)
    print(vars.album_title)
    print(vars.artist)
    print(vars.title)
    print(vars.track_number)

#ad tested (spanish)
#OUTPUT:
# Spotify
#
# Spotify
# Escucha música sin anuncios.
# 0



if __name__=="__main__":
    main()
    