from pathlib import Path
import time
import nbformat

from nbconvert.preprocessors import ExecutePreprocessor

# Ruta principal del proyecto
PROYECTO = Path(__file__).resolve().parent
SCRIPTS = PROYECTO / "scripts"
RESULTADOS = PROYECTO / "executed"

RESULTADOS.mkdir(exist_ok=True)

# Notebooks en orden de ejecucion
notebooks = [
    "1_Crear_Carpetas.ipynb",
    "2_Crear_Estructura.ipynb",
    "3_Generar_Data_Turismo.ipynb",
    "4_Proceso_ETL.ipynb",
    "5_Loading_MongoDB.ipynb",
    "6_Reportes.ipynb"
]


def ejecutar_notebook(nombre):

    archivo = SCRIPTS / nombre

    print("\n" + "=" * 60)
    print(f"Ejecutando: {nombre}", flush=True)
    print("=" * 60)

    inicio = time.time()

    with archivo.open("r", encoding="utf-8") as f:
        notebook = nbformat.read(f, as_version=4)

    ejecutor = ExecutePreprocessor(
        timeout=1200,
        kernel_name="python3",
        allow_errors=False
    )

    ejecutor.preprocess(
        notebook,
        {"metadata": {"path": str(PROYECTO)}}
    )

    destino = RESULTADOS / nombre

    with destino.open("w", encoding="utf-8") as f:
        nbformat.write(notebook, f)

    duracion = time.time() - inicio

    print(f"[OK] {nombre}")
    print(f"Tiempo: {duracion:.2f} segundos")


def main():

    inicio = time.time()

    print("=" * 60)
    print("PROYECTO BIG DATA - SALUDDIGITAL_2026")
    print("Centro Medico Bienestar 2026")
    print("=" * 60)

    for notebook in notebooks:
        ejecutar_notebook(notebook)

    print("\n" + "=" * 60)
    print("TODAS LAS FASES EJECUTADAS CORRECTAMENTE")
    print(f"Tiempo total: {time.time() - inicio:.2f} segundos")
    print("=" * 60)


if __name__ == "__main__":
    main()