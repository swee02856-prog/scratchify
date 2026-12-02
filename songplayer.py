import flet as ft
import os
import flet_audio as fta

os.environ["FLET_DESKTOP_FLAVOR"] = "full"
async def main(page: ft.Page):
    audio = fta.Audio()
    page.services.append(audio)
    page.window.min_width=300
    page.window.max_width=300
    page.window.min_height=400
    page.window.max_height=400
    page.window.maximized = False
    page.window.always_on_top=True
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    file_picker = ft.FilePicker()
    song_name = ft.Text("No song playing rn")

    async def choose_song(event):
        files = await file_picker.pick_files(
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["mp3"]
        )
        if files:
            song_name.value = files[0].name
            audio.src = files[0].path
            pause_button.disabled=False
            choose_song_button.content="Change MP3"
            page.update()
            await audio.play()

    async def pause(event):
        pause_button.disabled = True
        resume_button.disabled=False
        page.update()
        await audio.pause()
    async def resume(event):
        pause_button.disabled=False
        resume_button.disabled=True
        page.update()
        await audio.resume()

    pause_button=ft.Button("Pause", on_click=pause, disabled=True)
    resume_button=ft.Button("Resume", on_click=resume, disabled=True)
    choose_song_button=ft.Button("Choose MP3", on_click=choose_song)
    
    page.add(
            song_name, 
            choose_song_button,
            pause_button,
            resume_button
            )
ft.run(main)