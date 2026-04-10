import flet as ft
from tkinter import Tk, filedialog

# create the Tk root only once (global)
_root = Tk()
_root.withdraw()

def project_selector(page: ft.Page) -> ft.Column:
    """
    Component per selezionare la cartella progetto ESP32 su Desktop usando Tkinter.
    Funziona su Linux, Windows e Mac.
    """

    project_field = ft.TextField(
        label="ESP32 Project folder:",
        expand=True,
        read_only=True,
    )

    def select_project(e):
        path = filedialog.askdirectory(parent=_root)
        if path:
            project_field.value = path
            page.update()

    select_project_btn = ft.FilledButton(
        "Select Project Folder",
        icon=ft.Icons.FOLDER_OPEN,
        on_click=select_project,
    )

    return ft.Column(
        [
            project_field,
            select_project_btn,
        ],
        spacing=10,
    )