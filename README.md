# spotifyAdSkipper

A Windows Python script that monitors the Spotify desktop client and automatically restarts it whenever an ad is detected, skipping the ad and resuming playback.

> **Disclaimer:** For educational/personal automation use only. Automating or bypassing ads may violate Spotify's Terms of Service.

---

## Requirements

- **OS:** Windows only (relies on Windows Media Transport Controls and `pywinauto`)
- **Python:** 3.10 or higher
- **Spotify:** Desktop client (standard installer or Microsoft Store version)
- **Dependencies:** Listed in `requirements.txt`

---

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/francoarroc/spotifyAdSkipper
   cd spotifyRelauncher
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Spotify**, then run the script:
   ```bash
   python main.py
   ```

---

## How It Works

1. **Session Monitoring:** Connects to Windows' Global System Media Transport Controls (GSMTC) to listen for track changes in Spotify.
2. **Ad Detection:** Flags an ad if either:
   - The media metadata has an empty album title, track number `0`, and a non-empty title, **or**
   - The track matches an entry in `ad_list.json`.
3. **Restart & Resume:** When an ad is detected, the script closes `Spotify.exe`. If auto-reopen is enabled, it waits for Spotify to exit, relaunches it, minimizes the window, and automatically resumes playback.
4. **History Logging:** Non-ad tracks are appended to `history.json`.

---

## Configuration & Good to Know

On the first run, the script automatically creates three JSON files in the project folder:

### `data.json` (Settings)
```json
{
    "spotify_path": "C:\\Path\\To\\Spotify.exe",
    "spotify_should_reopen": true
}
```
- **`spotify_should_reopen`** (`true` / `false`):
  - `true` (default): Closes Spotify on an ad, reopens it, minimizes the window, and resumes playback.
  - `false`: Closes Spotify when an ad plays and stops the script (does not reopen Spotify).
- **`spotify_path`**: Auto-detected on first run (checks both the standard `%APPDATA%\Spotify\Spotify.exe` and Microsoft Store `%LOCALAPPDATA%\Microsoft\WindowsApps\Spotify.exe` locations). If Spotify is installed elsewhere, you can set the path manually here.

### `history.json` & `ad_list.json` (Custom Ad List)
- **`history.json`** logs the metadata of tracks played while the script is running.
- **`ad_list.json`** lets you manually add ads that slipped past automatic detection. Just copy the track's JSON object from `history.json` and paste it into the list in `ad_list.json` so it gets detected next time.

### Things to Keep in Mind
- **Open Spotify first:** Spotify needs to be running when you start `main.py`, otherwise the script won't find an active Spotify session.
- **Stop the script:** Press `Ctrl + C` in the terminal to stop monitoring.