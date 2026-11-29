# Certificados para un Evento

Generador automatizado de certificados desarrollado en Python. Lee la lista de participantes de un evento (`participantes.csv`) y produce **un certificado web personalizado para cada persona** en cuestión de segundos, desplegando un índice interactivo en el navegador listo para imprimir o exportar a PDF (Ctrl + P).

### 🏆 Evento: Torneo Gamer & Dev ADSO 2026
El evento configurado corresponde al torneo intergrupos de desarrollo de videojuegos y deportes electrónicos del SENA (**Torneo Gamer & Dev ADSO 2026**). Cuenta con más de 15 participantes categorizados en equipos de desarrollo (*Pixel Warriors*, *Cyber Knights*, *Glitch Hunters*, *Byte Titans*, *Neon Raiders*, etc.), roles de premiación (*Primer lugar*, *Segundo lugar*, *Tercer lugar*, *Participante*) y cuerpo técnico (*Mentores* y *Jurados*).

---

## 👥 Equipo de Desarrollo (ADSO)

| Integrante | Rol / Responsabilidad | GitHub |
|---|---|---|
| **Miguelangel Reyes** | Integrante 1 (Líder del proyecto) | [@mreyesparra56-star](https://github.com/mreyesparra56-star) |
| **Samuel Lopombis** | Integrante 2 (Diseño y estilos) | [@samu1643182-ctrl](https://github.com/samu1643182-ctrl) |
| **Jetbe Suárez** | Integrante 3 (Validación y robustez) | [@jelbersuarez5-atm](https://github.com/jelbersuarez5-atm) |
| **Miguel Arenas** | Integrante 4 (Automatización y entrega) | [@arenasusmamiguel26-NET](https://github.com/arenasusmamiguel26-NET) |

---

## 🚀 Cómo usarlo

Solo necesitas Python 3 instalado en tu equipo. No requiere instalar librerías externas ni configurar entornos virtuales.

```bash
python generar_certificados.py
```

*(Si `python` no funciona directamente en tu terminal, usa `py generar_certificados.py`).*

Los certificados se guardan automáticamente en la carpeta `certificados/`.
- Para imprimir o guardar un certificado en PDF: abre el certificado en tu navegador y presiona **Ctrl + P**.

---

## 📸 Vista Previa del Certificado

![Ejemplo de certificado generado](certificado-ejemplo.png)

### 🎨 Diseño y Tipografía de la Plantilla
- **Tipografías Google Fonts:** Incorporación de *Cinzel* (elegancia institucional para títulos y nombres) y *Montserrat* (legibilidad moderna para cuerpo y detalles).
- **Estética Gamer & Dev:** Marco exterior en azul oscuro (`#0f172a`), doble filete dorado (`#d4af37`), micro-patrón tecnológico de fondo y distintivo visual del evento.
- **Soporte para Impresión (Ctrl + P):** Reglas CSS `@media print` para garantizar que el certificado mantenga proporciones exactas de hoja completa sin márgenes indeseados ni elementos cortados.

### 🎖️ Distinción de Colores y Medallas por Rol
El script asigna automáticamente esquemas cromáticos y medallas según el rol asignado en `participantes.csv`:
- **🥇 Primer Lugar:** Borde y filete de Oro (`#d4af37`) con insignia dorada.
- **🥈 Segundo Lugar:** Borde y filete de Plata (`#94a3b8`) con insignia plateada.
- **🥉 Tercer Lugar:** Borde y filete de Bronce (`#cd7f32`) con insignia cobriza.
- **🎖️ Mentores:** Esquema Índigo (`#6366f1`) con medalla de mentoría técnica.
- **⚖️ Jurados:** Esquema Violeta (`#9333ea`) con medalla de jurado calificador.
- **🎮 Participantes:** Azul tecnológico institucional (`#0284c7`).

### 🔒 Sistema de Códigos de Verificación
Para garantizar la autenticidad de los certificados:
- Cada certificado incluye un identificador único correlativo bajo el formato oficial `TGD-2026-XXXX` (ej. `TGD-2026-0001`).
- Durante la generación, el script exporta automáticamente el archivo `verificacion.csv` con las columnas `codigo`, `nombre` y `rol`, sirviendo como libro maestro de registro y validación.

### 🛡️ Robustez y Sanitización de Nombres de Archivo
Se solucionó una vulnerabilidad de fallo en la creación de archivos cuando los nombres de participantes contienen caracteres especiales reservados por el sistema operativo (`/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`):
- La función `nombre_de_archivo()` utiliza expresiones regulares (`re.sub`) para sanear el nombre del archivo en disco (ej. `Kevin Ospina / K-Dev` se convierte en `Kevin_Ospina___K-Dev.html`).
- El nombre visual dentro del certificado y en `index.html` se preserva intacto sin alteraciones.

### 📦 Empaquetado ZIP y Panel Estadístico Interactivo
Para facilitar el respaldo y la entrega de los diplomas generados:
- El script empaqueta automáticamente todos los certificados HTML y el archivo maestro `verificacion.csv` dentro de un único archivo comprimido `certificados_evento.zip` usando el módulo nativo `zipfile`.
- Se genera una página `index.html` renovada con diseño tipo *dashboard gamer*, incluyendo tarjetas métricas de conteo por rol (Primer lugar, Segundo lugar, Tercer lugar, Mentores, Jurados y Participantes), botón de descarga directa del archivo ZIP y tabla navegable de participantes con sus códigos de validación.

---

## 📁 Archivos del Proyecto

| Archivo | Qué es | Quién lo administra |
|---|---|---|
| `participantes.csv` | Listado de asistentes, roles, equipos y proyectos | Organizadores del evento |
| `plantilla.html` | Plantilla visual con etiquetas dinámicas `{{ campo }}` | Diseñador / Frontend |
| `generar_certificados.py` | Script que automatiza la lectura, formateo y generación de archivos | Programador / Backend |
| `verificacion.csv` | Registro maestro generado con códigos únicos de validación | Sistema automatizado |
| `certificados_evento.zip` | Paquete comprimido con todos los diplomas e índices | Sistema automatizado |

Así trabajan las automatizaciones reales: **los datos, el diseño y el código van completamente desacoplados**.

---

## 🧠 Conceptos clave de Python aplicados

| Concepto | Dónde está en el código | Qué hace |
|---|---|---|
| **Manejo de rutas** | `PLANTILLA = Path("plantilla.html")` | `pathlib.Path` para rutas multiplataforma |
| **Listas** | `MESES = ["enero", "febrero", ...]` | Almacena los nombres de los meses en orden |
| **Diccionarios** | `persona["nombre"]` | Cada fila del CSV se lee como clave → valor |
| **Funciones** | `def llenar_plantilla(...)` | Bloques modulares y reutilizables |
| **Ciclo `for`** | `for persona in participantes:` | Itera sobre cada registro del archivo CSV |
| **Reemplazo de cadenas** | `texto.replace("{{nombre}}", valor)` | Inyecta datos dinámicos en la plantilla HTML |
| **Compresión de archivos** | `zipfile.ZipFile(...)` | Empaqueta todos los certificados en un archivo ZIP |
| **Conteo y estadísticas** | `Counter(p["rol"] for p in ...)` | Métricas de participantes agrupadas por categoría |
| **Librería estándar** | `csv`, `webbrowser`, `time`, `pathlib`, `re`, `zipfile` | Herramientas nativas de Python sin dependencias |

---

## ⚙️ Estructura del Script

1. **Configuración:** Definición de rutas de entrada y salida (`participantes.csv`, `plantilla.html`, `certificados/`, `certificados_evento.zip`).
2. **`fecha_bonita()`:** Formatea la fecha actual en español natural (ej. *28 de noviembre de 2026*).
3. **`nombre_de_archivo()`:** Transforma y sanitiza el nombre de cada persona en un nombre de archivo seguro.
4. **`obtener_estilo_rol()`:** Determina la paleta de colores y la insignia HTML de acuerdo al rol del participante.
5. **`llenar_plantilla()`:** Inyecta datos, códigos de validación y estilos en la plantilla HTML.
6. **`generar()`:** Procesa la lista completa, escribe los certificados, genera `verificacion.csv`, empaqueta en ZIP y genera el panel de control interactivo.

---

## 💡 ¿Qué más automatizaríamos?

Como cierre del proyecto, cada integrante propone una idea aplicable a su vida académica, profesional o proyecto formativo:

1. **Miguel Arenas:**
   > *"Envío masivo y automatizado de certificados por correo electrónico utilizando `smtplib` y plantillas de correo personalizadas, adjuntando directamente el certificado de cada persona a su correo registrado sin intervención manual."*

2. **Miguelangel Reyes:**
   > *"Generación dinámica de códigos QR únicos incrustados en cada certificado (mediante formato SVG ligero), que al escanearse con cualquier teléfono redirijan a un endpoint web de verificación de validez académica."*

3. **Samuel Lopombis:**
   > *"Conversión automática y en segundo plano de cada certificado HTML a documento PDF vectorial en tamaño A4 apaisado listo para imprenta, garantizando fidelidad gráfica independiente del navegador."*

4. **Jetbe Suárez:**
   > *"Desarrollo de un portal web interactivo para organizadores con drag-and-drop para subir nuevos archivos CSV de eventos, previsualización en vivo del certificado y descarga selectiva por lotes o equipos."*

