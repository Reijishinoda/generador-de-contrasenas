"""Primer componente del generador de contraseñas: validación de parámetros."""

LONGITUD_MINIMA = 12
LONGITUD_MAXIMA = 64
CATEGORIAS = ("mayusculas", "minusculas", "numeros", "simbolos")


def validar_configuracion(texto_longitud: str, categorias: tuple[str, ...]) -> int:
    """Devuelve la longitud validada o lanza ValueError con un mensaje para la interfaz."""
    texto = texto_longitud.strip()
    if not texto.isascii() or not texto.isdecimal():
        raise ValueError("Escribe la longitud como un número entero.")

    # Quitar ceros iniciales permite comprobar el rango antes de convertir entradas largas.
    cifras = texto.lstrip("0") or "0"
    mensaje_rango = f"Elige una longitud de {LONGITUD_MINIMA} a {LONGITUD_MAXIMA} caracteres."
    if len(cifras) > len(str(LONGITUD_MAXIMA)):
        raise ValueError(mensaje_rango)
    longitud = int(cifras)
    if not LONGITUD_MINIMA <= longitud <= LONGITUD_MAXIMA:
        raise ValueError(mensaje_rango)

    if not categorias:
        raise ValueError("Selecciona al menos una categoría.")
    if any(categoria not in CATEGORIAS for categoria in categorias):
        raise ValueError("La configuración incluye una categoría desconocida.")
    return longitud


if __name__ == "__main__":
    print("Prueba del validador. Deja la longitud en blanco para salir.")
    while True:
        entrada = input("Longitud (12 a 64): ")
        if not entrada.strip():
            break
        print("Categorías disponibles:", ", ".join(CATEGORIAS))
        seleccion = input("Escribe tus categorías separadas por comas: ")
        categorias = tuple(nombre.strip() for nombre in seleccion.lower().split(",") if nombre.strip())
        try:
            longitud = validar_configuracion(entrada, categorias)
        except ValueError as error:
            print(f"ERROR: {error}")
        else:
            print(f"Configuración válida: {longitud} caracteres. Categorías: {', '.join(categorias)}.")
