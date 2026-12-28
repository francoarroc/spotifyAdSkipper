import psutil
import pathlib
import time
import subprocess
from pywinauto import Desktop

def reopen_spotify(should_open: bool, spotify_path: pathlib.Path | None = None):
    
    close_spotify()

    if should_open==True and spotify_path!=None:
        
        deadline = time.monotonic() + 10
        closedSpotify = False

        while not closedSpotify and time.monotonic() < deadline:
            spotify_running = any(
                proc.info["name"].lower() == "spotify.exe"
                for proc in psutil.process_iter(["name"])
            )
            if not spotify_running:
                closedSpotify = True
            else:
                time.sleep(0.05)

        if closedSpotify:
            open_spotify(spotify_path)
            deadline = time.monotonic() + 10
            #spotifyMinimized = False
            while time.monotonic() < deadline:
                if minimize_spotify_windows():
                    #spotifyMinimized = True
                    break
                time.sleep(0.1)
            #if not spotifyMinimized:
            #    pass
        else: raise TimeoutError("Spotify wasn't detected to be closed after 10 seconds.")
    elif should_open==True and spotify_path==None: raise ValueError("should_open can not be True without passing an argument for spotify_path")
                    


#opens spotify (windows only)
def open_spotify(spotify_path):
    subprocess.Popen(spotify_path)


#closes spotify (windows only)
def close_spotify() -> None:
    for proc in psutil.process_iter(["pid", "name"]):
        if  proc.info["name"] and proc.info["name"].lower() == "spotify.exe":
            try:
                proc.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass


#minimizes spotify (windows only)
def minimize_spotify_windows() -> bool:
    desktop = Desktop(backend="win32")
    found_window = False

    for proc in psutil.process_iter(attrs=["pid", "name"]):
        if (proc.info["name"] or "").casefold() != "spotify.exe":
            continue

        for window in desktop.windows(process=proc.info["pid"]):
            if window.is_visible():
                window.minimize()
                found_window = True

    return found_window