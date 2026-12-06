import os
import sys
import tempfile
import tkinter as tk
from contextlib import ExitStack
from pathlib import Path
from zipfile import ZipFile

from controlador import Controlador


def crear_ventana(recursos):
    try:
        return tk.Tk()
    except tk.TclError as error:
        if sys.platform != "win32" or "init.tcl" not in str(error):
            raise

        # Algunas instalaciones de Windows incluyen Tcl/Tk en archivos comprimidos.
        carpeta = Path(sys.base_prefix) / "tcl"
        archivos = list(carpeta.glob(f"libtcl{tk.TclVersion}.*.zip"))
        if len(archivos) != 1:
            raise
        tcl = archivos[0]
        tk_zip = tcl.with_name(tcl.name.replace("libtcl", "libtk", 1))
        if not tk_zip.is_file():
            raise

    temporal = Path(recursos.enter_context(tempfile.TemporaryDirectory()))
    for nombre, archivo in (("tcl", tcl), ("tk", tk_zip)):
        with ZipFile(archivo) as biblioteca:
            biblioteca.extractall(temporal)
        variable = f"{nombre.upper()}_LIBRARY"
        if variable in os.environ:
            recursos.callback(os.environ.__setitem__, variable, os.environ[variable])
        else:
            recursos.callback(os.environ.pop, variable, None)
        os.environ[variable] = str(temporal / f"{nombre}_library")
    return tk.Tk()


def main():
    with ExitStack() as recursos:
        ventana = crear_ventana(recursos)
        Controlador(ventana)
        ventana.mainloop()


if __name__ == "__main__":
    main()
