"""Generación de contraseñas a partir de las categorías elegidas."""

import secrets
import string

from validador import validar_configuracion


CARACTERES = {
    "mayusculas": string.ascii_uppercase,
    "minusculas": string.ascii_lowercase,
    "numeros": string.digits,
    "simbolos": string.punctuation,
}


def generar_contrasena(texto_longitud: str, categorias: tuple[str, ...]) -> str:
    longitud = validar_configuracion(texto_longitud, categorias)
    grupos = [caracteres for nombre, caracteres in CARACTERES.items() if nombre in categorias]
    alfabeto = "".join(grupos)

    # Cada intento tiene la misma probabilidad. Se acepta si cubre todos los grupos.
    while True:
        candidata = "".join(secrets.choice(alfabeto) for _ in range(longitud))
        if all(any(caracter in grupo for caracter in candidata) for grupo in grupos):
            return candidata
