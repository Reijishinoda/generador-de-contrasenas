# Generador de contraseñas

Aplicación de escritorio en Python y Tkinter. Genera las contraseñas en el equipo usando `secrets`. No necesita conexión, no registra las claves y no crea archivos con los resultados.

## Ejecución

Con Python 3.9 o posterior y Tkinter instalado, abre una terminal en la carpeta del proyecto y ejecuta:

```console
python main.py
```

## Uso

1. Elige una longitud de 12 a 64 y marca al menos una categoría.
2. Pulsa **Generar contraseña**. El resultado incluirá al menos un carácter de cada categoría marcada.
3. Si quieres copiarla, pulsa **Copiar contraseña** y confirma el aviso. Puedes cancelar y seguir viendo el resultado.
4. Pulsa **Generar otra contraseña** para reemplazarla con la misma configuración, cambia las opciones o cierra la ventana. Al editar una opción se retira el resultado anterior.

## Componentes

| Archivo | Función |
| --- | --- |
| `main.py` | Inicia la aplicación. |
| `interfaz.py` | Presenta los controles y el resultado en Tkinter. |
| `controlador.py` | Atiende las acciones de generar y copiar y muestra los errores. |
| `validador.py` | Comprueba la longitud y las categorías. Admite una prueba independiente en consola. |
| `generador.py` | Valida los parámetros y elige caracteres con aleatoriedad criptográfica hasta cubrir las categorías seleccionadas. |
| `portapapeles.py` | Muestra la advertencia y realiza la copia cuando el usuario la confirma. |
