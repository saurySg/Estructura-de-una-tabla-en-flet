import flet as ft

# Estilos para la aplicación "Mensajes"

TITULO_STYLE = {
    "size": 30,
    "weight": ft.FontWeight.BOLD,
    "color": ft.Colors.BLUE_700,
    "text_align": ft.TextAlign.CENTER,
}

SUBTITULO_STYLE = {
    "size": 18,
    "weight": ft.FontWeight.W_400,
    "color": ft.Colors.GREY_700,
    "text_align": ft.TextAlign.CENTER,
}

MENSAJE_STYLE = {
    "size": 22,
    "weight": ft.FontWeight.W_500,
    "color": ft.Colors.GREEN_700,
    "text_align": ft.TextAlign.CENTER,
}

BOTON_STYLE = {
    "color": ft.Colors.WHITE,
    "bgcolor": ft.Colors.BLUE_700,
    "style": ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=8),
    ),
}

INPUT_STYLE = {
    "label": "Escribe tu nombre",
    "border_color": ft.Colors.BLUE_400,
    "focused_border_color": ft.Colors.BLUE_700,
    "width": 350,
    "text_align": ft.TextAlign.CENTER,
}

class Colors:
    BG = ft.Colors.BLUE_50

class Textos_estilos:
    H4 = ft.TextStyle(size=14, weight=ft.FontWeight.W_500)

class Card:
    pass
