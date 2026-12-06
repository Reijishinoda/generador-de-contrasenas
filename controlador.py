"""Coordinación de las acciones de la ventana."""

from tkinter import TclError

from generador import generar_contrasena
from interfaz import Interfaz
from portapapeles import copiar_con_advertencia


class Controlador:
    def __init__(self, ventana):
        self.vista = Interfaz(ventana, self.generar, self.copiar)

    def generar(self):
        self.vista.limpiar()
        try:
            contrasena = generar_contrasena(self.vista.longitud.get(), self.vista.seleccion())
        except ValueError as error:
            self.vista.avisar(str(error), error=True)
        except OSError:
            self.vista.avisar("No se pudo generar la contraseña. Vuelve a intentarlo.", error=True)
        else:
            self.vista.mostrar(contrasena)

    def copiar(self):
        contrasena = self.vista.resultado.get()
        if not contrasena:
            return
        try:
            copiada = copiar_con_advertencia(self.vista.ventana, contrasena)
        except TclError:
            self.vista.avisar("El portapapeles no está disponible. Inténtalo de nuevo.", error=True)
        else:
            self.vista.avisar("Contraseña copiada." if copiada else "Copia cancelada.")
