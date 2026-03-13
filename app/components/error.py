from __future__ import annotations
import flet as ft
from typing import Any

class ApiError(Exception):
    """
    Excepción estándar para errores al consumir la API.
    - message: texto base del error
    - status_code: código HTTP (int). Usa 0 para errores de red/conexión.
    - payload: dict opcional con detalle estructurado devuelto por la API
    """
    def __init__(self, message: str, status_code: int, payload: Any = None):
        super().__init__(message)
        self.status_code = status_code  # <-- sin coma
        self.payload = payload or {}

def api_error_to_text(ex: ApiError) -> str:
    """
    Convierte ApiError a un texto amigable para UI (SnackBar/Toast/Dialog).
    Soporta payloads tipo:
      - {"error": "...", "detalles": [...]}
      - {"detail": "..."}
      - {"error": "..."}
    """
    payload = getattr(ex, "payload", None) or {}

    if isinstance(payload, dict):
        detalles = payload.get("detalles")
        if isinstance(detalles, list) and detalles:
            return "\n".join(str(x) for x in detalles)
            
        if "detail" in payload:
            return str(payload["detail"])
        if "error" in payload:
            return str(payload["error"])

    return str(ex)


def mostrar_error(page: ft.Page, mensaje: str):
    """Muestra un diálogo de error con un mensaje descriptivo."""

    def cerrar_dialogo(e):
        dialogo.open = False
        page.update()

    dialogo = ft.AlertDialog(
        modal=True,
        title=ft.Row(
            [
                ft.Icon(ft.Icons.ERROR_OUTLINE, color=ft.Colors.RED_700, size=28),
                ft.Text("Error", weight=ft.FontWeight.BOLD, color=ft.Colors.RED_700),
            ]
        ),
        content=ft.Text(mensaje, size=16),
        actions=[
            ft.TextButton("Aceptar", on_click=cerrar_dialogo),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    page.overlay.append(dialogo)
    dialogo.open = True
    page.update()
