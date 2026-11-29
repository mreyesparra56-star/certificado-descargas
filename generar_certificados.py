"""
CERTIFICADOS EN UN SEGUNDO - TORNEO GAMER & DEV ADSO 2026
=========================================================
Lee la lista de participantes de un evento (participantes.csv) y genera
un certificado personalizado para cada persona, usando plantilla.html.
Al final genera un paquete comprimido ZIP, exporta el libro de verificación
y abre en el navegador un panel interactivo con métricas y enlaces.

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
import zipfile              # Para empaquetar los certificados en un archivo comprimido
from collections import Counter  # Para el conteo estadístico de roles

# ------------------------------------------------------------------
# CONFIGURACIÓN: de dónde leer y dónde guardar
# ------------------------------------------------------------------
ARCHIVO_PARTICIPANTES = Path("participantes.csv")
PLANTILLA = Path("plantilla.html")
CARPETA_SALIDA = Path("certificados")
ARCHIVO_VERIFICACION = Path("verificacion.csv")
ARCHIVO_ZIP = Path("certificados_evento.zip")

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fecha_bonita():
    """Devuelve la fecha de hoy en español, por ejemplo: 28 de noviembre de 2026."""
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
    """Genera certificados, registro de verificación, empaquetado ZIP y panel índice."""
    inicio = time.time()
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    CARPETA_SALIDA.mkdir(exist_ok=True)

    # 1. Leer los participantes
    with open(ARCHIVO_PARTICIPANTES, encoding="utf-8") as f:
        participantes = list(csv.DictReader(f))   # Cada fila es un diccionario

    conteo_roles = Counter(p["rol"] for p in participantes)

    # 2. Crear un certificado por persona y recolectar datos de verificación
    enlaces = []
    registros_verificacion = []
    archivos_generados = []

    for i, persona in enumerate(participantes):
        codigo = f"TGD-2026-{i+1:04d}"
        registros_verificacion.append([codigo, persona["nombre"], persona["rol"]])
        archivo = CARPETA_SALIDA / nombre_de_archivo(persona["nombre"])
        archivo.write_text(llenar_plantilla(plantilla, persona, codigo), encoding="utf-8")
        archivos_generados.append(archivo)
        
        _, badge_html = obtener_estilo_rol(persona["rol"])
        enlaces.append(
            f'<tr>'
            f'<td><code>{codigo}</code></td>'
            f'<td><a href="{archivo.name}" target="_blank"><strong>{persona["nombre"]}</strong></a></td>'
            f'<td>{badge_html}</td>'
            f'<td>{persona.get("equipo", "N/A")}</td>'
            f'<td><i>{persona.get("proyecto", "N/A")}</i></td>'
            f'</tr>'
        )
        print(f"  Certificado de {persona['nombre']} [{codigo}]")

    # 3. Guardar archivo verificacion.csv
    with open(ARCHIVO_VERIFICACION, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["codigo", "nombre", "rol"])
        writer.writerows(registros_verificacion)
    print(f"\nArchivo de verificación guardado en: '{ARCHIVO_VERIFICACION}' con {len(registros_verificacion)} registros.")

    # 4. Empaquetar certificados en archivo comprimido ZIP
    with zipfile.ZipFile(ARCHIVO_ZIP, "w", zipfile.ZIP_DEFLATED) as zipf:
        for arch in archivos_generados:
            zipf.write(arch, arcname=f"certificados/{arch.name}")
        if ARCHIVO_VERIFICACION.exists():
            zipf.write(ARCHIVO_VERIFICACION, arcname="verificacion.csv")
    print(f"Paquete ZIP generado exitosamente en: '{ARCHIVO_ZIP}' ({ARCHIVO_ZIP.stat().st_size / 1024:.1f} KB)")

    # 5. Crear página índice con panel interactivo y métricas
    segundos = time.time() - inicio
    
    tarjetas_metricas = "".join([
        f'<div class="metric-card"><div class="metric-num">{count}</div><div class="metric-label">{rol}</div></div>'
        for rol, count in conteo_roles.items()
    ])

    indice = CARPETA_SALIDA / "index.html"
    indice.write_text(
        f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Panel de Certificados · Torneo Gamer & Dev ADSO 2026</title>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    * {{ box-sizing: border-box; }}
    body {{ font-family: 'Montserrat', sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 40px 20px; }}
    .container {{ max-width: 1100px; margin: 0 auto; background: #1e293b; border-radius: 12px; padding: 30px; box-shadow: 0 15px 30px rgba(0,0,0,0.5); border: 1px solid #334155; }}
    h1 {{ margin-top: 0; color: #f8fafc; font-size: 28px; }}
    p.sub {{ color: #94a3b8; margin-bottom: 25px; }}
    .metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 15px; margin-bottom: 30px; }}
    .metric-card {{ background: #0f172a; border: 1px solid #334155; border-radius: 8px; padding: 15px; text-align: center; }}
    .metric-num {{ font-size: 26px; font-weight: 700; color: #38bdf8; }}
    .metric-label {{ font-size: 11px; text-transform: uppercase; color: #94a3b8; letter-spacing: 1px; margin-top: 4px; }}
    .download-banner {{ background: #0369a1; border-radius: 8px; padding: 15px 20px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 25px; }}
    .download-btn {{ background: #38bdf8; color: #0f172a; text-decoration: none; font-weight: 700; padding: 10px 18px; border-radius: 6px; font-size: 13px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 15px; font-size: 14px; }}
    th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #334155; }}
    th {{ background: #0f172a; color: #94a3b8; font-weight: 600; text-transform: uppercase; font-size: 12px; }}
    tr:hover {{ background: #24324a; }}
    a {{ color: #38bdf8; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    code {{ background: #0f172a; padding: 3px 6px; border-radius: 4px; color: #facc15; font-size: 12px; }}
    .badge-rol {{ display: inline-block; padding: 3px 10px; border-radius: 20px; font-size: 11px; font-weight: 700; text-transform: uppercase; }}
    .badge-oro {{ background: #fef3c7; color: #92400e; }}
    .badge-plata {{ background: #f1f5f9; color: #334155; }}
    .badge-bronce {{ background: #ffedd5; color: #9a3412; }}
    .badge-mentor {{ background: #e0e7ff; color: #3730a3; }}
    .badge-jurado {{ background: #f3e8ff; color: #6b21a8; }}
    .badge-participante {{ background: #e0f2fe; color: #0369a1; }}
    .footer {{ margin-top: 25px; text-align: center; color: #64748b; font-size: 12px; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>🎮 Torneo Gamer & Dev ADSO 2026</h1>
    <p class="sub">Panel centralizado de emisión de certificados oficiales. Total generados: <strong>{len(participantes)}</strong> en {segundos:.3f} segundos.</p>
    
    <div class="metrics-grid">
      <div class="metric-card"><div class="metric-num">{len(participantes)}</div><div class="metric-label">Total Emisiones</div></div>
      {tarjetas_metricas}
    </div>

    <div class="download-banner">
      <div>
        <strong>📦 Paquete Comprimido ZIP Disponible</strong><br>
        <span style="font-size: 12px; opacity: 0.9;">Incluye los {len(participantes)} certificados HTML y verificacion.csv</span>
      </div>
      <a class="download-btn" href="../{ARCHIVO_ZIP.name}">Descargar {ARCHIVO_ZIP.name}</a>
    </div>

    <table>
      <thead>
        <tr>
          <th>Código</th>
          <th>Participante</th>
          <th>Distinción</th>
          <th>Equipo</th>
          <th>Proyecto</th>
        </tr>
      </thead>
      <tbody>
        {''.join(enlaces)}
      </tbody>
    </table>
    
    <div class="footer">
      Generado automáticamente por el equipo de desarrollo ADSO · Centro de Servicios SENA
    </div>
  </div>
</body>
</html>""",
        encoding="utf-8",
    )

    # 6. Reporte en consola
    print("\n" + "=" * 50)
    print("RESUMEN ESTADÍSTICO DEL EVENTO")
    print("=" * 50)
    print(f"Total certificados procesados: {len(participantes)}")
    for rol, total in conteo_roles.items():
        print(f"  • {rol}: {total}")
    print(f"Tiempo de ejecución: {segundos:.3f} segundos")
    print("=" * 50)
    print(f"\n¡Listo! Panel disponible en: '{indice}'. Se abrirá en el navegador.")
    webbrowser.open(indice.resolve().as_uri())    # Abre el índice en el navegador


if __name__ == "__main__":
    print("Generando certificados...\n")
    generar()
