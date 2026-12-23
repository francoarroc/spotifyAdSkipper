import psutil
import pathlib
import json
import subprocess
import time
from pywinauto import Desktop



#closes spotify (windows only)
def closeSpotify():
    for proc in psutil.process_iter(["pid", "name"]):
        if  proc.info["name"] and proc.info["name"].lower() == "spotify.exe":
            try:
                proc.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass



#opens spotify (windows only)
def openSpotify(spotify_path):
    subprocess.Popen(spotify_path)


def minimize_spotify_windows():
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



    

    

##############################################################
##############################################################

# MAIN
data_path = pathlib.Path(__file__).resolve().parent / "data.json"
if not pathlib.Path.exists(data_path):
    
    default_data = {
    "spotify_path": None,
    "launch_on_startup": True
    }

    data_path.write_text(json.dumps(default_data, indent=4), encoding="utf-8")

data = json.loads(data_path.read_text(encoding="utf-8"))

while data["spotify_path"] == None:
    from checkpath import update_spotify_path
    update_spotify_path()
    data = json.loads(data_path.read_text(encoding="utf-8"))
    time.sleep(0.5)


closeSpotify()
timeout = 10
deadline = time.monotonic() + timeout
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



openSpotify(data["spotify_path"])
deadline = time.monotonic() + 10
while time.monotonic() < deadline:
    if minimize_spotify_windows():
        break