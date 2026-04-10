import flet as ft
from components.project_selector import project_selector
from components.serial_port_selector import serial_port_selector

def main(page: ft.Page):
    # --- App configuration ---
    page.title = "Node-Esp32 Utility"
    page.window_width = 1100
    page.window_height = 700
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE)

    # --- Content area ---
    content = ft.Container(expand=True, padding=20)

    def change_view(index):
        titles = [
            "Settings",
            "Firmware Update",
            "Serial Monitor",
            "Info",
        ]

        if index >= len(titles):
            return

        # Always show project selector at the top
        controls = [
            ft.Text(f"{titles[index]}", size=26, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            serial_port_selector(page),  # <--- aggiungi qui
            ft.Divider(),
        ]

        if index == 1:
            controls.extend([
                project_selector(page),
                ft.Divider(),
            ])

        content.content = ft.Column(controls)
        page.update()

    # --- VS Code style sidebar (icon-only) ---
    def sidebar_icon(icon, index=None, on_click=None):
        return ft.Container(
            content=ft.IconButton(
                icon=icon,
                icon_size=22,
                on_click=on_click if on_click else (lambda e: change_view(index)),
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                ),
            ),
            padding=5,
        )

    def toggle_theme(e):
        page.theme_mode = (
            ft.ThemeMode.LIGHT
            if page.theme_mode == ft.ThemeMode.DARK
            else ft.ThemeMode.DARK
        )
        page.update()

    sidebar = ft.Container(
        width=60,
        bgcolor="#1e1e1e",
        padding=10,
        content=ft.Column(
            [
                sidebar_icon(ft.Icons.SETTINGS, 0),
                sidebar_icon(ft.Icons.SYSTEM_UPDATE_ALT, 1),
                sidebar_icon(ft.Icons.TERMINAL, 2),
                sidebar_icon(ft.Icons.INFO, 3),
                ft.Container(expand=True),
                sidebar_icon(ft.Icons.DARK_MODE, on_click=toggle_theme),
            ],
            alignment=ft.MainAxisAlignment.START,
            spacing=10,
        ),
    )

    # Init first view
    change_view(0)

    # --- Layout ---
    layout = ft.Row(
        [
            sidebar,
            ft.VerticalDivider(width=1),
            content,
        ],
        expand=True,
        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    page.add(ft.SafeArea(layout))


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.FLET_APP)
