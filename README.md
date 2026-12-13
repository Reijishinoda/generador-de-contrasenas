# Generador de contraseñas seguras

**Proyecto integrador de Lógica de Programación · Universidad Internacional del Ecuador (UIDE)**

| Datos del proyecto | Detalle |
| --- | --- |
| Integrante | Juan David Imbacuan Ortega |
| Fecha de entrega | 13 de diciembre de 2026 |
| Lenguaje e interfaz | Python y Tkinter |

## Introducción y objetivo

Al crear una cuenta, el usuario puede necesitar una contraseña con una longitud concreta y una combinación específica de caracteres. El objetivo de esta aplicación es facilitar la creación de contraseñas aleatorias que cumplan esas condiciones sin tener que elegir cada carácter a mano ni enviar datos a un servicio externo.

## Funcionalidades

- Configurar una longitud de 12 a 64 caracteres y elegir entre mayúsculas, minúsculas, números y símbolos.
- Detectar entradas inválidas y explicar cómo corregirlas.
- Generar una contraseña con al menos un carácter de cada categoría elegida y excluir las categorías desmarcadas.
- Generar otra contraseña con los mismos parámetros o cambiar la configuración.
- Copiar el resultado al portapapeles después de confirmar una advertencia.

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

## Diseño del sistema

- [Diagrama de casos de uso](diagrama%20de%20casos%20de%20uso.drawio.png)
- [Diagrama de actividades](diagrama%20de%20actividades.drawio.png)
- [Diagrama de flujo del validador en RAPTOR](Validador.rap)

### Arquitectura modular

Las flechas indican qué módulo utiliza a otro. El controlador coordina las acciones de la ventana y delega la generación y la copia en módulos separados.

```mermaid
flowchart TD
    A["main.py"] --> B["controlador.py"]
    B --> C["interfaz.py"]
    B --> D["generador.py"]
    B --> E["portapapeles.py"]
    C -->|Consulta límites y categorías| F["validador.py"]
    D -->|Valida la configuración| F
```

### Responsabilidad de cada módulo

| Archivo | Función |
| --- | --- |
| `main.py` | Inicia la aplicación. |
| `interfaz.py` | Presenta los controles y el resultado en Tkinter. |
| `controlador.py` | Atiende las acciones de generar y copiar y muestra los errores. |
| `validador.py` | Comprueba la longitud y las categorías. Admite una prueba independiente en consola. |
| `generador.py` | Valida los parámetros y elige caracteres con aleatoriedad criptográfica hasta cubrir las categorías seleccionadas. |
| `portapapeles.py` | Muestra la advertencia y realiza la copia cuando el usuario la confirma. |


## Lógica de generación

El programa usa un diccionario para asociar cada categoría con sus caracteres. Tras validar la longitud y las opciones, reúne los grupos seleccionados en una lista y forma el conjunto de caracteres permitidos. Con `secrets.choice` elige un carácter por posición. Si falta alguna categoría seleccionada, el bucle `while` repite el proceso hasta obtener un resultado válido.

## Alcance y privacidad

La aplicación funciona sin conexión y no guarda un historial de contraseñas. Al copiar una clave, otras aplicaciones podrían leerla y el sistema operativo podría conservarla en el historial del portapapeles. El usuario puede cancelar la copia sin perder el resultado en pantalla.
