import asyncio
from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSession as MediaSession,
    GlobalSystemMediaTransportControlsSessionManager as MediaManager
)
import pathlib
import time
import json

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


async def check_for_session_change(session: MediaSession):
    loop = asyncio.get_running_loop()
    changed = asyncio.Event()

    def on_change(sender, args):
        if not loop.is_closed():
            loop.call_soon_threadsafe(changed.set)

    token = session.add_media_properties_changed(on_change)
    try:
        await changed.wait()
    finally:
        session.remove_media_properties_changed(token)

async def check_current_playing(spotify_session: MediaSession):
    return await spotify_session.try_get_media_properties_async()



def check_for_ad(info):
    if ( info.album_title=='' and info.track_number==0 ) and (info.title != ''):
        return True
    
    return {
        "album_artist": info.album_artist,
        "album_name": info.album_title,
        "artist": info.artist,
        "title": info.title,
        "track_number": info.track_number
        } in json.loads((pathlib.Path(__file__).resolve().parent / "ad_list.json").read_text(encoding="utf-8"))
    
    

async def play_spotify(spotify_session: MediaSession | None = None) -> bool | None:
    if not spotify_session:
        manager = await MediaManager.request_async()
        sessions = manager.get_sessions()
        for s in sessions:
            if (s.source_app_user_model_id or "").lower().startswith("spotify"):
                return await s.try_play_async()

    else: return await spotify_session.try_play_async()

def store_song_info(info, path: pathlib.Path):
    song={
        "album_artist": info.album_artist,
        "album_name": info.album_title,
        "artist": info.artist,
        "title": info.title,
        "track_number": info.track_number
    }
    songs = json.loads(path.read_text(encoding="utf-8"))
    songs.append(song)
    path.write_text(json.dumps(songs, indent=4), encoding="utf-8")


def main():
    session = asyncio.run(get_current_spotify_session())
    vars = asyncio.run(check_current_playing(session))
    print(vars.album_artist)
    print(vars.album_title)
    print(vars.artist)
    print(vars.title)
    print(vars.track_number)


if __name__=="__main__":
    main()
    