"""
CERTIFICADOS EN UN SEGUNDO
==========================
Lee la lista de participantes de un evento (participantes.csv) y genera
un certificado personalizado para cada persona, usando plantilla.html.
Al final abre en el navegador una página con todos los certificados.

Cómo usarlo:
    python generar_certificados.py

(Si "python" no funciona en tu computador, usa "py").

Para imprimir o guardar en PDF: abre un certificado y presiona Ctrl + P.
No hay que instalar nada: solo usa módulos que ya vienen con Python.
"""

from pathlib import Path    # Para trabajar con carpetas y archivos
import csv                  # Para leer el archivo de participantes
import webbrowser           # Para abrir el resultado en el navegador
import time                 # Para medir cuánto se demora
from datetime import date   # Para poner la fecha de hoy en el certificado
import re                   # Para sanitizar caracteres no permitidos en archivos

# ------------------------------------------------------------------
# CONFIGURACIÓN: de dónde leer y dónde guardar
# ------------------------------------------------------------------
ARCHIVO_PARTICIPANTES = Path("participantes.csv")
PLANTILLA = Path("plantilla.html")
CARPETA_SALIDA = Path("certificados")
ARCHIVO_VERIFICACION = Path("verificacion.csv")

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fecha_bonita():
    """Devuelve la fecha de hoy en español, por ejemplo: 24 de noviembre de 2026."""
    hoy = date.today()
    return f"{hoy.day} de {MESES[hoy.month - 1]} de {hoy.year}"


def nombre_de_archivo(nombre):
    """Convierte un nombre en un archivo válido reemplazando caracteres inválidos (/, :, ?, etc.)."""
    nombre_limpio = re.sub(r'[\\/*?:"<>|]', '_', nombre.strip())
    nombre_limpio = re.sub(r'\s+', '_', nombre_limpio)
    return f"{nombre_limpio}.html"


def obtener_estilo_rol(rol):
    """Devuelve el color distintivo y el badge HTML según el rol de la persona."""
    rol_clean = rol.strip().lower()
    if "primer" in rol_clean:
        return "#d4af37", '<div class="badge-rol badge-oro">🥇 Primer Lugar · Oro</div>'
    elif "segundo" in rol_clean:
        return "#94a3b8", '<div class="badge-rol badge-plata">🥈 Segundo Lugar · Plata</div>'
    elif "tercer" in rol_clean:
        return "#cd7f32", '<div class="badge-rol badge-bronce">🥉 Tercer Lugar · Bronce</div>'
    elif "mentor" in rol_clean:
        return "#6366f1", '<div class="badge-rol badge-mentor">🎖️ Mentoría Técnica</div>'
    elif "jurado" in rol_clean:
        return "#9333ea", '<div class="badge-rol badge-jurado">⚖️ Jurado Calificador</div>'
    else:
        return "#0284c7", '<div class="badge-rol badge-participante">🎮 Participante</div>'


def llenar_plantilla(plantilla, persona, codigo):
    """Reemplaza cada {{campo}} de la plantilla por el dato de la persona y su código."""
    texto = plantilla
    color, badge = obtener_estilo_rol(persona.get("rol", ""))
    texto = texto.replace("{{color}}", color)
    texto = texto.replace("{{badge}}", badge)
    texto = texto.replace("{{codigo}}", codigo)
    for campo, valor in persona.items():
        texto = texto.replace("{{" + campo + "}}", valor)
    return texto.replace("{{fecha}}", fecha_bonita())


def generar():
    """Genera un certificado por cada persona del CSV, archivo de verificación y una página índice."""
    inicio = time.time()
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    CARPETA_SALIDA.mkdir(exist_ok=True)

    # 1. Leer los participantes
    with open(ARCHIVO_PARTICIPANTES, encoding="utf-8") as f:
        participantes = list(csv.DictReader(f))   # Cada fila es un diccionario

    # 2. Crear un certificado por persona y recolectar datos de verificación
    enlaces = []
    registros_verificacion = []
    for i, persona in enumerate(participantes):
        codigo = f"TGD-2026-{i+1:04d}"
        registros_verificacion.append([codigo, persona["nombre"], persona["rol"]])
        archivo = CARPETA_SALIDA / nombre_de_archivo(persona["nombre"])
        archivo.write_text(llenar_plantilla(plantilla, persona, codigo), encoding="utf-8")
        enlaces.append(f'<li><a href="{archivo.name}">{persona["nombre"]}</a> · <b>{persona["rol"]}</b> · <code>{codigo}</code></li>')
        print(f"  Certificado de {persona['nombre']} [{codigo}]")

    # 3. Guardar archivo verificacion.csv
    with open(ARCHIVO_VERIFICACION, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["codigo", "nombre", "rol"])
        writer.writerows(registros_verificacion)
    print(f"\nArchivo de verificación guardado en: '{ARCHIVO_VERIFICACION}' con {len(registros_verificacion)} registros.")

    # 4. Crear una página índice con el enlace a cada certificado
    indice = CARPETA_SALIDA / "index.html"
    indice.write_text(
        "<!DOCTYPE html><html lang='es'><head><meta charset='UTF-8'><title>Certificados</title></head>"
        "<body style='font-family:Arial;margin:40px'>"
        f"<h1>{len(participantes)} certificados generados</h1><ul>{''.join(enlaces)}</ul></body></html>",
        encoding="utf-8",
    )

    segundos = time.time() - inicio
    print(f"¡Listo! Generé {len(participantes)} certificados en {segundos:.3f} segundos.")
    print(f"Están en la carpeta '{CARPETA_SALIDA}'. Se abrirá el índice en el navegador.")
    webbrowser.open(indice.resolve().as_uri())    # Abre el índice en el navegador


if __name__ == "__main__":
    print("Generando certificados...\n")
    generar()
