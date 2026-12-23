import psutil
import pathlib

def reopenSpotify(should_open: bool, spotify_path: pathlib.Path | None = None):
    
    closeSpotify()
    if should_open and spotify_path:
        import time

        deadline = time.monotonic() + 10
        closedSpotify = False

        while not closedSpotify and time.monotonic() < deadline:
            spotify_running = any(
                proc.info["name"] == "Spotify.exe"
                for proc in psutil.process_iter(["name"])
            )
            if not spotify_running:
                closedSpotify = True
            else:
                time.sleep(0.05)
        if closedSpotify:
            openSpotify(spotify_path)
            deadline = time.monotonic() + 10
            spotifyMinimized = False
            while time.monotonic() < deadline:
                if minimize_spotify_windows():
                    spotifyMinimized = True
                    break
                time.sleep(0.1)
            #if not spotifyMinimized:
            #    pass
        else: raise TimeoutError("Spotify wasn't detected to be closed after 10 seconds.")
                    


#opens spotify (windows only)
def openSpotify(spotify_path):
    import subprocess
    subprocess.Popen(spotify_path)


#closes spotify (windows only)
def closeSpotify():
    for proc in psutil.process_iter(["pid", "name"]):
        if  proc.info["name"] and proc.info["name"].lower() == "spotify.exe":
            try:
                proc.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass


#minimizes spotify (windows only)
def minimize_spotify_windows():
    from pywinauto import Desktop
    desktop = Desktop(backend="win32")
    found_window = False

    for proc in psutil.process_iter(["pid", "name"]):
        if (proc.info["name"] or "").casefold() != "spotify.exe":
            continue

        for window in desktop.windows(process=proc.info["pid"]):
            if window.is_visible():
                window.minimize()
                found_window = True

    return found_window