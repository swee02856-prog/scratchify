import flet as ft
import flet_audio as fta
import os
import requests

os.environ["FLET_DESKTOP_FLAVOR"] = "full"
def main(page: ft.Page):
    page.title = "scratchify"
    page.window.min_width = 400
    page.window.max_width = 400
    page.window.min_height = 600
    page.window.max_height = 600
    page.window.resizable = False

    page.window.bgcolor = ft.Colors.BLACK_54
    page.bgcolor = ft.Colors.BLACK_54
    page.theme_mode = ft.ThemeMode.DARK
    audio = fta.Audio()
    page.services.append(audio)

    music_bar = ft.ProgressBar(value=0, width=360, bar_height=3, border_radius=6)

    async def pause_song(event):
        pause_button.disabled = True
        resume_button.disabled = False
        page.update()
        await audio.pause()
    async def resume_song(event):
        pause_button.disabled = False
        resume_button.disabled = True
        page.update()
        await audio.resume()

    search_box = ft.TextField(label="Search for a song", expand=True)
    search_button = ft.Button("Search")
    now_playing = ft.Text("Nothing playing rn")
    results = ft.ListView(expand=True)

    pause_button = ft.Button("Pause", on_click=pause_song, disabled=True)
    resume_button = ft.Button("Resume", on_click=resume_song, disabled = True)

    page.add(
        ft.Row([search_box, search_button]), 
        now_playing, 
        music_bar,
        ft.Row([pause_button, resume_button]),
        results,
    )

    async def play_song(event):
        pause_button.disabled = False
        resume_button.disabled = True
        audio.src = event.control.data
        now_playing.value = (f"Now Playing: {event.control.title.value}")
        page.update()
        await audio.play()

    def reset_cover_audio(event):
        if event.state == fta.AudioState.COMPLETED:
            now_playing.value = "Nothing playing rn"
            pause_button.disabled = True
            resume_button.disabled = True
            page.update()
    audio.on_state_change = reset_cover_audio
    song_length = {"ms": 1}

    def on_duration(event):
        song_length["ms"] = event.duration.in_milliseconds or 1

    def on_position(event):
        music_bar.value = min(event.position / song_length["ms"], 1)
        page.update()

    audio.on_duration_change = on_duration
    audio.on_position_change = on_position

    def search(event):
        query = search_box.value
        url = "https://api.deezer.com/search"
        response = requests.get(url, params={"q": query})
        data = response.json()

        results.controls.clear()

        for song in data["data"]:
            results.controls.append(
                ft.ListTile(
                    title=ft.Text(song["title"]),
                    subtitle=ft.Text(song["artist"]["name"]),
                    leading=ft.Image(src=song["album"]["cover_xl"], width=50, height=50),
                    data=song['preview'],
                    on_click=play_song
                )
            )
        page.update()
    search_button.on_click = search
    search_box.on_submit = search
ft.run(main)