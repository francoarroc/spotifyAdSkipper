def update_spotify_path():    
    import os
    import pathlib
    import sys
    import json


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

    os_key = "linux" if sys.platform.startswith("linux") else sys.platform
    candidates = SPOTIFY_PATHS.get(os_key, [])

    found_path = None
    for candidate in candidates:
        if candidate.exists():
            found_path = str(candidate)
            break


    parentPath = pathlib.Path(__file__).resolve().parent
    dataPath = parentPath / "data.json"

    data = json.loads(dataPath.read_text(encoding="utf-8"))

    data["spotify_path"] = str(found_path) if found_path else None

    dataPath.write_text(json.dumps(data, indent=4), encoding="utf-8")

