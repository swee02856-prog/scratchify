# Scratchify

<img width="100" height="100" alt="record" src="https://github.com/user-attachments/assets/d529a9b1-eadf-4596-a49b-e8e7f9e7ae69" />

*A small collection of Music apps created with python + FLET*

- Scratchify: search for songs & get 30-50 second previews
- Scratchify player: A local MP3 player that saves, playlists, and can be a little tweaked
- Visualizer: A real time audio visualizer that reacts to the current audio playing

<img width="282" height="530" alt="Screenshot_2026-12-05_10-04-45" src="https://github.com/user-attachments/assets/50dad161-3b4a-40de-91b5-26be9fc1bd5f" />

 # Features

 **scratchify (Main)** 

 - Search songs by title or artist using the Deezer API (no api key needed)
 - Play the cover of any song (as long as it is registered within spotify)
 - click a song to get the 30 second preview
 - pause and resume buttons to control the current playing preview
 - resets itself when a cover finishes playing

**scratchify Player**

- pick one or more local MP3 files on your device
- Playlist support with the Next Button, automatically plays the next song when one finishes
- Progress bar & elapsed time / total time
- Pause and Resume buttons
- saves the current song upon exit and lets you replay it on the next launch
- **Settings**
  - Light/Dark theme toggle
  - Loop the current playing song
  - Volume slider (0 - 1)
  - Mute switch
  - Window opacity/transparency slider
- **Visualizer** button that opens the visualizer with its own window

**Visualizer**

- Draws live frequency audio bars using pygame Rectangles
- Uses your system's audio output rather than a file
- Can be opened more than once

# Requirements
- Python 3.10 or newer
- Linux operating system (Visualizer only works on Linux)
- Python Packages;
  - flet
  - flet-audio
  - requests
  - pygame
  - numpy
  - sounddevice

# Installation

**OPTION A:**

Go to releases and install the Linux Executable files to run the programs.

https://github.com/swee02856-prog/scratchify/releases/tag/v1

Instructions are inside the releases

**OPTION B:**

```bash
git clone https://github.com/swee02856-prog/scratchify.git
cd scratchify

python3 -m venv .venv
source .venv/bin/activate

pip install flet flet-audio requests pygame numpy sounddevice
```

# system packages (LINUX ONLY)

```bash
sudo apt install -y libportaudio2 pulseaudio-utils \
  libgstreamer1.0-0 gstreamer1.0-plugins-base gstreamer1.0-plugins-good \
  gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly gstreamer1.0-libav gstreamer1.0-tools
```

# Launching the Visualizer

1) Start the Scratchify Player App
2) Press the **Visualizer** button in the player
3) The bars follow and capture whatever audio you are playing

# Project structure

- main.py:	Song search and preview player (using Deezer API)
- songplayer.py:	Local MP3 player with playlist, settings and the record animation
- visualizer.py:	pygame + FFT audio visualizer
- assets/	Images: used by the apps, such as the record sprite
- changelog.md:	History of changes

# Credits
- Flet for the UI and App system
- Deezer API for song search and cover playing
- pygame and numpy libraries for the visualizer
