import flet as ft
import asyncio
import os
import flet_audio as fta
import json
import subprocess
import sys

SAVE_FILE = "Save.json"

os.environ["FLET_DESKTOP_FLAVOR"] = "full"
async def main(page: ft.Page):
    audio = fta.Audio()
    page.services.append(audio)
    page.title = "scratchify player"
    page.window.min_width=300
    page.window.max_width=300
    page.window.min_height=570
    page.window.max_height=570
    page.window.maximized=False
    page.window.always_on_top=True
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def save_data():
        '''When this function is called it will save the current
        song's path/audio.src, and name'''
        json.dump({"song_path": audio.src, "song_name": song_name.value}, open(SAVE_FILE, "w"))

    def load_data():
        '''when this function is called it will call the json file'''
        if os.path.exists(SAVE_FILE):
            return json.load(open(SAVE_FILE))
        return {}

    disc = ft.Image(src='record.png', width=150, height=150)
    spinning = False

    playlist = {"files": [], "index": 0}

    file_picker = ft.FilePicker()
    song_name = ft.Text("No song playing rn")

    page.theme_mode = ft.ThemeMode.LIGHT

    def song_looping(event):
        '''when this function is called it will infinitely
        loop the current playing song'''
        if event.control.value:
            audio.release_mode = fta.ReleaseMode.LOOP
        else:
            audio.release_mode = fta.ReleaseMode.RELEASE
        page.update()

    loop_toggle = ft.Switch(label="Loop Song", value=False, on_change=song_looping)

    def toggle_mute(event):
        if event.control.value:
            audio.volume = 0
        else:
            audio.volume = volume_slider.value
        page.update()

    def change_volume(event):
        audio.volume = event.control.value
        page.update()

    volume_slider = ft.Slider(min=0, max=1, value=1, on_change=change_volume)

    def change_transparency(event):
        page.window.opacity = event.control.value
        page.update()

    transparency_slider = ft.Slider(min=0.3, max=1, value=1, on_change=change_transparency)

    def toggle_theme(event):
        '''when this function is called it will either change the
        current theme from Dark -> Light or Light -> Dark'''
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            theme_button.content= "Dark"
        else:
            page.theme_mode = ft.ThemeMode.DARK
            theme_button.content= "Light"
        page.update()

    theme_button = ft.Button("Dark", on_click=toggle_theme)

    mute_toggle = ft.Switch(label="mute", value=False, on_change=toggle_mute)

    def close_setting(event):
        '''when this function is called it will remove
        the settings dialogue'''
        page.pop_dialog()

    settings_dialog = ft.AlertDialog(
        title=ft.Text("Settings"),
        content=ft.Column([ft.Text("Theme"), theme_button, loop_toggle, mute_toggle,ft.Text("Volume"), volume_slider, ft.Text("Transparency"), transparency_slider], tight=True),
        actions=[ft.TextButton("Close", on_click=close_setting)]
    )

    def open_setting(event):
        '''when this function is called it will open
        the settings dialogue'''
        page.show_dialog(settings_dialog)

    settings_button = ft.IconButton(icon=ft.Icons.SETTINGS, on_click=open_setting)

    async def disc_rotation():
        '''This function defines if disc should rotate or not if spinning, if spinning == True, 
        the record image moves at a 0.01 angle every tick and stops if spinning == False.'''
        angle = 0
        while True:
            if spinning == True:
                angle += 0.01
                disc.rotate = angle
                page.update()
            await asyncio.sleep(0.03)

    async def play_index(i):
        nonlocal spinning
        file = playlist["files"][i]
        playlist["index"] = i
        song_name.value = file.name
        audio.src = file.path
        save_data()
        pause_button.disabled = False
        resume_button.disabled = True
        spinning = True
        page.update()
        await audio.play()

    async def choose_song(event):
        '''
        when this function is called the app will
        make the user choose an mp3 file from a 
        file manager popup, if true it will play
        the chosen song automatically'''
        nonlocal spinning
        files = await file_picker.pick_files(
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["mp3"],
            allow_multiple=True
        )
        if files:
            playlist["files"] = files
            choose_song_button.content = "Change MP3"
            await play_index(0)

    async def next_song(event):
        next_index = playlist["index"] + 1
        if next_index < len(playlist["files"]):
            await play_index(next_index)

    next_button = ft.Button("Next Song", on_click=next_song)
    
    async def on_audio_state(event):
        if event.state == fta.AudioState.COMPLETED and not loop_toggle.value:
            await next_song(None)
    audio.on_state_change = on_audio_state

    song_length = {"ms": 1}

    def on_duration(event):
        song_length["ms"] = event.duration.in_milliseconds or 1

    def on_position(event):
        duration_bar.value = min(event.position / song_length["ms"], 1)
        timetext.value = f"{ms_to_sec(event.position)} / {ms_to_sec(song_length['ms'])}"
        page.update()

    audio.on_duration_change = on_duration
    audio.on_position_change = on_position

    duration_bar = ft.ProgressBar(value=0)

    async def pause(event):
        '''when this function is called the current playing audio will be stopped'''
        nonlocal spinning
        spinning = False
        pause_button.disabled=True
        resume_button.disabled=False
        page.update()
        await audio.pause()
    async def resume(event):
        '''when this function is called the current paused audio will be played'''
        nonlocal spinning
        spinning = True
        pause_button.disabled=False
        resume_button.disabled=True
        page.update()
        await audio.resume()
    
    async def play_last_song(event):
        '''when this function is called it will call the json file and automatically play
        the last song selected before the program was closed'''
        nonlocal spinning
        audio.src = saved["song_path"]
        pause_button.disabled=False
        resume_button.disabled=True
        spinning=True
        page.update()
        play_last_button.disabled=True
        await audio.play()

    def ms_to_sec(ms):
        total_seconds = int(ms) // 1000
        return f"{total_seconds // 60}:{total_seconds % 60:02d}"

    timetext = ft.Text("0:00 / 0:00")

    saved = load_data()
    if saved.get("song_path") and os.path.exists(saved["song_path"]):
        song_name.value = "Last song: " + saved["song_name"]

    play_last_button = ft.Button("Play last song", on_click = play_last_song, visible=bool(saved.get("song_path")))

    pause_button = ft.Button("Pause", on_click=pause, disabled=True)
    resume_button=ft.Button("Resume", on_click=resume, disabled=True)
    choose_song_button=ft.Button("Choose MP3", on_click=choose_song)

    def open_visualizer(event):
        subprocess.Popen([sys.executable, "visualizer.py"])

    visualizer_button = ft.Button("Visualizer", on_click=open_visualizer)

    page.add(
        disc, song_name,
        duration_bar,
        timetext,
        play_last_button,
        choose_song_button,
        pause_button,
        resume_button,
        next_button,
        visualizer_button,
        settings_button
    )
    page.run_task(disc_rotation)

ft.run(main, assets_dir="assets")