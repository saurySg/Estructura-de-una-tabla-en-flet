import flet as ft
from app.components.popup import mostrar_popup
from app.components.error import mostrar_error
from app.styles.estilos import (
    TITULO_STYLE,
    SUBTITULO_STYLE,
    MENSAJE_STYLE,
    INPUT_STYLE,
)


def main(page: ft.Page):
    page.title = "Mensajes"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 40

    # Título
    titulo = ft.Text(value="Mensajes", **TITULO_STYLE)

    # Subtítulo
    subtitulo = ft.Text(
        value="Escribe tu nombre y presiona el botón", **SUBTITULO_STYLE
    )

    # Campo de texto para el nombre
    txt_nombre = ft.TextField(**INPUT_STYLE)

    # Texto donde se mostrará el saludo
    txt_saludo = ft.Text(value="", **MENSAJE_STYLE)

    # Función del botón
    def saludar(e):
        nombre = txt_nombre.value.strip()
        if nombre == "":
            mostrar_error(page, "Por favor, escribe tu nombre.")
            return
        txt_saludo.value = f"Hola {nombre}"
        mostrar_popup(page, "Saludo", f"Hola {nombre}")
        page.update()

    # Botón
    btn_saludar = ft.ElevatedButton(
        text="Saludar",
        on_click=saludar,
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.BLUE_700,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

    # Agregar componentes a la página
    page.add(
        ft.Column(
            [
                titulo,
                subtitulo,
                ft.Container(height=20),
                txt_nombre,
                ft.Container(height=10),
                btn_saludar,
                ft.Container(height=20),
                txt_saludo,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        )
    )

