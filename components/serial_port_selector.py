import flet as ft
import serial.tools.list_ports

def serial_port_selector(page: ft.Page) -> ft.Column:
    """
    Component for detecting ESP32/Arduino serial port.
    """

    port_field = ft.TextField(
        label="Detected port",
        value="Detecting...",
        width=200,
        read_only=True,
    )

    def detect_port():
        ports = serial.tools.list_ports.comports()
        for p in ports:
            desc = p.description.lower()
            if any(x in desc for x in ["usb", "uart", "cp210", "ch340"]):
                return p.device
        return None

    def update_port(e=None):
        port_field.value = detect_port() or "Not found"
        page.update()

    update_port_btn = ft.FilledButton(
        "Detect port",
        on_click=update_port,
    )

    # detect port on init
    update_port()

    # Layout: Row con TextField + bottone affiancati
    row = ft.Row(
        [port_field, update_port_btn],
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Column(
        [row],
        spacing=10,
    )