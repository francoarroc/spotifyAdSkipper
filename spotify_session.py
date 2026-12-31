import asyncio
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSession as MediaSession,
    GlobalSystemMediaTransportControlsSessionManager as MediaManager,
)
import json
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
async def check_for_session_change(session: MediaSession, history_path: pathlib.Path) -> list:

    pass

async def check_current_playing(spotify_session: MediaSession) -> None:

    pass



def check_for_ad(current_session):
    pass

async def play_spotify(spotify_session: MediaSession | None = None) -> bool | None:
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
    