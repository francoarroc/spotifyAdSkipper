import pathlib
import json
import time
import threading

from relaunch import reopenSpotify


    

    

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



spotify_should_reopen = True



reopenSpotify(spotify_should_reopen, data["spotify_path"])
