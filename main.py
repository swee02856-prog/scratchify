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

    audio = fta.Audio()
    page.services.append(audio)

    async def pause_song(event):
        await audio.pause()
    async def resume_song(event):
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
        ft.Row([pause_button, resume_button]),
        results,
    )

    async def play_song(event):
        audio.src = event.control.data
        now_playing.value = (f"Now Playing: {event.control.title.value}")
        page.update()
        await audio.play()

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
ft.run(main)