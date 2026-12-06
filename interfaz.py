"""Ventana de configuración y resultado."""

import tkinter as tk
from tkinter import font, ttk

from validador import CATEGORIAS, LONGITUD_MAXIMA, LONGITUD_MINIMA


ETIQUETAS = {
    "mayusculas": "Mayúsculas (A–Z)",
    "minusculas": "Minúsculas (a–z)",
    "numeros": "Números (0–9)",
    "simbolos": "Símbolos (!, #, %…)",
}


class Interfaz:
    def __init__(self, ventana, generar, copiar):
        self.ventana = ventana
        ventana.title("Generador de contraseñas")
        ventana.columnconfigure(0, weight=1)

        panel = ttk.Frame(ventana, padding=(24, 16, 24, 16))
        panel.grid(sticky="nsew")
        panel.columnconfigure(0, weight=1)
        self.fuente_titulo = font.nametofont("TkDefaultFont", root=ventana).copy()
        self.fuente_titulo.configure(size=15, weight="bold")
        ttk.Label(panel, text="Generador de contraseñas", font=self.fuente_titulo).grid(
            row=0, column=0, sticky="w", pady=(0, 16)
        )

        opciones = ttk.LabelFrame(panel, text="Configuración", padding=12)
        opciones.grid(row=1, column=0, sticky="ew")
        opciones.columnconfigure((0, 1), weight=1)
        self.longitud = tk.StringVar(ventana, value="20")
        ttk.Label(
            opciones, text=f"Longitud ({LONGITUD_MINIMA} a {LONGITUD_MAXIMA})"
        ).grid(row=0, column=0, sticky="w")
        self.entrada = ttk.Spinbox(
            opciones, from_=LONGITUD_MINIMA, to=LONGITUD_MAXIMA,
            width=6, textvariable=self.longitud,
        )
        self.entrada.grid(row=0, column=1, sticky="w")

        self.categorias = {}
        for indice, categoria in enumerate(CATEGORIAS):
            variable = tk.BooleanVar(ventana, value=True)
            self.categorias[categoria] = variable
            ttk.Checkbutton(opciones, text=ETIQUETAS[categoria], variable=variable).grid(
                row=1 + indice // 2, column=indice % 2, sticky="w", padx=(0, 10), pady=(8, 0)
            )

        self.boton_generar = ttk.Button(panel, text="Generar contraseña", command=generar)
        self.boton_generar.grid(row=2, column=0, sticky="ew", pady=12)
        self.entrada.bind("<Return>", lambda evento: generar())

        resultado = ttk.LabelFrame(panel, text="Contraseña generada", padding=12)
        resultado.grid(row=3, column=0, sticky="ew")
        resultado.columnconfigure(0, weight=1, minsize=ventana.winfo_pixels("250p"))
        self.resultado = tk.StringVar(ventana)
        ttk.Label(
            resultado, textvariable=self.resultado, font="TkFixedFont",
            wraplength="250p", justify="left", anchor="w",
        ).grid(row=0, column=0, sticky="ew", pady=(2, 12))
        self.boton_copiar = ttk.Button(resultado, text="Copiar contraseña", command=copiar)
        self.boton_copiar.grid(row=1, column=0, sticky="w")

        self.estado = ttk.Label(panel, wraplength="250p", justify="left")
        self.estado.grid(row=4, column=0, sticky="w", pady=(10, 0))
        ttk.Button(panel, text="Cerrar", command=ventana.destroy).grid(
            row=5, column=0, sticky="e", pady=(6, 0)
        )

        self.limpiar()
        self.longitud.trace_add("write", self.limpiar)
        for variable in self.categorias.values():
            variable.trace_add("write", self.limpiar)
        self.entrada.focus_set()
        ventana.update_idletasks()
        ventana.minsize(ventana.winfo_reqwidth(), ventana.winfo_reqheight())

    def seleccion(self):
        return tuple(nombre for nombre, variable in self.categorias.items() if variable.get())

    def limpiar(self, *_):
        self.resultado.set("")
        self.boton_copiar.state(["disabled"])
        self.boton_generar.configure(text="Generar contraseña")
        self.avisar("")

    def mostrar(self, contrasena):
        self.resultado.set(contrasena)
        self.boton_copiar.state(["!disabled"])
        self.boton_generar.configure(text="Generar otra contraseña")

    def avisar(self, mensaje, error=False):
        self.estado.configure(text=mensaje, foreground="#9b2424" if error else "")
