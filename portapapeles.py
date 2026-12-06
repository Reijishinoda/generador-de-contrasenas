"""Copia voluntaria al portapapeles del sistema."""

import tkinter as tk
from tkinter import messagebox


def copiar_con_advertencia(ventana: tk.Tk, contrasena: str) -> bool:
    confirmar = messagebox.askokcancel(
        "Copiar contraseña",
        "Otras aplicaciones pueden leer el portapapeles. Si tienes activado su "
        "historial, la contraseña podría quedar guardada allí.\n\n"
        "¿Quieres copiarla?",
        parent=ventana,
        icon=messagebox.WARNING,
        default=messagebox.CANCEL,
    )
    if confirmar:
        ventana.clipboard_clear()
        ventana.clipboard_append(contrasena)
    return confirmar
