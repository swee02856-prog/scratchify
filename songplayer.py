import flet as ft
import asyncio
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

    disc = ft.Image(src='record.png', width=150, height=150)
    spinning = False

    file_picker = ft.FilePicker()
    song_name = ft.Text("No song playing rn")

    page.theme_mode = ft.ThemeMode.LIGHT

    def song_looping(event):
        if event.control.value:
            audio.release_mode = fta.ReleaseMode.LOOP
        else:
            audio.release_mode = fta.ReleaseMode.RELEASE
        page.update()

    loop_toggle = ft.Switch(label="Loop Song", value=False, on_change=song_looping)

    def toggle_theme(event):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            theme_button.content="Dark"
        else:
            page.theme_mode = ft.ThemeMode.DARK
            theme_button.content="Light"
        page.update()

    theme_button = ft.Button("Light", on_click=toggle_theme)

    def close_setting(event):
        page.pop_dialog()

    settings_dialog = ft.AlertDialog(
        title=ft.Text("Settings"), 
        actions=ft.Column([ft.Text("Theme"), theme_button], tight=True),
        content=ft.Column([ft.Text("Theme"), theme_button, loop_toggle], tight=True)
    )

    def open_setting(event):
        page.show_dialog(settings_dialog)

    settings_button = ft.IconButton(icon=ft.Icons.SETTINGS, on_click=open_setting)

    async def disc_rotation():
        angle = 0
        while True:
            if spinning == True:
                angle += 0.01
                disc.rotate = angle 
                page.update()
            await asyncio.sleep(0.03)

    async def choose_song(event):
        nonlocal spinning
        files = await file_picker.pick_files(
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["mp3"]
        )
        if files:
            song_name.value = files[0].name
            audio.src = files[0].path
            pause_button.disabled=False
            choose_song_button.content="Change MP3"
            spinning = True
            page.update()
            await audio.play()

    async def pause(event):
        nonlocal spinning
        spinning = False
        pause_button.disabled=True
        resume_button.disabled=False
        page.update()
        await audio.pause()
    async def resume(event):
        nonlocal spinning
        spinning = True
        pause_button.disabled=False
        resume_button.disabled=True
        page.update()
        await audio.resume()

    pause_button=ft.Button("Pause", on_click=pause, disabled=True)
    resume_button=ft.Button("Resume", on_click=resume, disabled=True)
    choose_song_button=ft.Button("Choose MP3", on_click=choose_song)
    
    page.add(
            disc,
            song_name, 
            choose_song_button,
            pause_button,
            resume_button,
            settings_button
            )
    page.run_task(disc_rotation)
ft.run(main, assets_dir="assets")