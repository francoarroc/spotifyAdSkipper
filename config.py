import pathlib
import json


def config() -> tuple[pathlib.Path, bool]:
    #returns spotify's path for main to use after config finishes

    data_path = pathlib.Path(__file__).resolve().parent / "data.json"
    if not pathlib.Path.exists(data_path):
        
        default_data = {
        "spotify_path": None,
        #"launch_on_startup": True,
        "spotify_should_reopen": True
        }

        data_path.write_text(json.dumps(default_data, indent=4), encoding="utf-8")

    data = json.loads(data_path.read_text(encoding="utf-8"))

    if data["spotify_path"] == None:
        update_spotify_path()
        data = json.loads(data_path.read_text(encoding="utf-8"))

    history_path = pathlib.Path(__file__).resolve().parent / "history.json"
    if not pathlib.Path.exists(history_path):
        
        history = [

        ]

        history_path.write_text(json.dumps(history, indent=4), encoding="utf-8")


    #User will later be able to manually select ads stored from history to be detected as ads next time they appear. Not yet implemented in spottify_session.py
    ad_list_path = pathlib.Path(__file__).resolve().parent / "ad_list.json"
    if not pathlib.Path.exists(ad_list_path):
        
        ad_list = [

        ]

        ad_list_path.write_text(json.dumps(ad_list, indent=4), encoding="utf-8")

    return (pathlib.Path(data["spotify_path"]),data["spotify_should_reopen"])



def update_spotify_path():    
    import os
    import sys



    # -Currently there's only support for windows.
    SPOTIFY_PATHS = {
        "win32": [
            pathlib.Path(os.environ.get("APPDATA", "")) / "Spotify" / "Spotify.exe",
            pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WindowsApps" / "Spotify.exe",
        ]
        # ,
        # "darwin": [
        #     pathlib.Path("/Applications/Spotify.app/Contents/MacOS/Spotify"),
        #     pathlib.Path.home() / "Applications" / "Spotify.app" / "Contents" / "MacOS" / "Spotify",
        # ]
        # ,
        # "linux": [
        #     pathlib.Path("/usr/bin/spotify"),
        #     pathlib.Path("/usr/share/spotify/spotify"),
        #     pathlib.Path("/opt/spotify/spotify"),
        #     pathlib.Path("/snap/bin/spotify"),
        #     pathlib.Path("/var/lib/flatpak/exports/bin/com.spotify.Client"),
        #     pathlib.Path.home() / ".local/share/flatpak/exports/bin/com.spotify.Client",
        # ]
    }

    #os_key = "linux" if sys.platform.startswith("linux") else sys.platform
    os_key=sys.platform
    if os_key=="win32":
        candidates = SPOTIFY_PATHS.get(os_key, [])
    else: raise NotImplementedError("There's currently only support for windows. Os type detected as not 'win32'")
    found_path = None
    for candidate in candidates:
        if candidate.exists():
            found_path = str(candidate)
            break
        #else:
            ##TODO: Function where the user inputs their own spotify path if path isnt automatically found
            #pass

    if found_path==None:
        raise TypeError("Path cannot be 'None'")
    parentPath = pathlib.Path(__file__).resolve().parent
    dataPath = parentPath / "data.json"

    data = json.loads(dataPath.read_text(encoding="utf-8"))

    data["spotify_path"] = str(found_path)

    dataPath.write_text(json.dumps(data, indent=4), encoding="utf-8")

if __name__=="__main__":
    config()