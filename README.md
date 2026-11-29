# Certificados para un Evento

Automatización hecha en Python para generar diplomas y certificados en segundos. Lee la lista de participantes de un archivo (`participantes.csv`), llena una plantilla HTML con los datos de cada persona y abre en el navegador una página con todos los certificados listos para imprimir o guardar en PDF con **Ctrl + P**.

---

### 🏆 Nuestro Evento: Torneo Gamer & Dev ADSO 2026
Para el taller escogimos el **Torneo Gamer & Dev ADSO 2026**, una competencia de desarrollo de videojuegos y torneos gamer entre compañeros del SENA. En la lista pusimos 21 participantes organizados por equipos (*Pixel Warriors*, *Cyber Knights*, *Glitch Hunters*, *Byte Titans*, etc.), con puestos de premiación (*Primer lugar*, *Segundo lugar*, *Tercer lugar*, *Participante*) y también los profes y jurados (*Mentores* y *Jurados*).

---

## 👥 Equipo de Desarrollo (ADSO)

| Integrante | Rol en el taller | Usuario de GitHub |
|---|---|---|
| **Miguelangel Reyes** | Integrante 1 (Líder del equipo) | [@mreyesparra56-star](https://github.com/mreyesparra56-star) |
| **Samuel Lopombis** | Integrante 2 (Diseño de la plantilla) | [@samu1643182-ctrl](https://github.com/samu1643182-ctrl) |
| **Jetbe Suárez** | Integrante 3 (Validación y fix del bug) | [@jelbersuarez5-atm](https://github.com/jelbersuarez5-atm) |
| **Miguel Arenas** | Integrante 4 (Automatización y entrega) | [@arenasusmamiguel26-NET](https://github.com/arenasusmamiguel26-NET) |

---

## 🚀 Cómo usarlo

Solo necesitas tener Python instalado en tu computador. No hay que instalar librerías raras ni crear entornos virtuales.

1. Abre la terminal en la carpeta del proyecto.
2. Ejecuta el comando:
   ```bash
   python generar_certificados.py
   ```
   *(Si en tu computador no funciona `python`, usa `py generar_certificados.py`).*

3. Los certificados se guardan en la carpeta `certificados/`.
4. Para guardar un certificado en PDF o imprimirlo: ábrelo en el navegador y presiona **Ctrl + P**.

---

## 📸 Vista Previa del Certificado

![Ejemplo de certificado generado](certificado-ejemplo.png)

---

## ✨ Mejoras que le hicimos al proyecto

### 🎨 Diseño gamer y tipografía (Issue 3)
- **Fuentes de Google Fonts:** Le pusimos las fuentes *Cinzel* (para los títulos y nombres) y *Montserrat* (para el texto normal), para que parezca un diploma de verdad.
- **Estilo:** Le dimos colores oscuros con detalles en dorado estilo gamer, y dejamos listos los espacios para las firmas del comité del SENA.
- **Listo para imprimir:** Le pusimos estilos CSS `@media print` para que al presionar **Ctrl + P** no se descuadre la hoja ni salgan márgenes blancos feos.

### 🎖️ Colores y medallas según el puesto (Issue 4)
El script revisa el rol de cada persona en el CSV y le cambia los colores al certificado automáticamente:
- **🥇 Primer Lugar:** Borde y detalles en color Oro (`#d4af37`) con medalla dorada.
- **🥈 Segundo Lugar:** Borde en color Plata (`#94a3b8`) con medalla plateada.
- **🥉 Tercer Lugar:** Borde en color Bronce (`#cd7f32`) con medalla de bronce.
- **🎖️ Mentores:** Color morado/índigo (`#6366f1`) con insignia de mentoría técnica.
- **⚖️ Jurados:** Color violeta (`#9333ea`) con insignia de jurado calificador.
- **🎮 Participantes:** Color azul gamer (`#0284c7`).

### 🔒 Código de verificación único (Issue 5)
Para que los certificados no se puedan falsificar:
- Cada diploma trae abajo un código único, por ejemplo `TGD-2026-0001`, `TGD-2026-0002`...
- Al ejecutarse, el programa crea solo un archivo `verificacion.csv` con la lista de los códigos, nombres y roles para poder comprobarlos fácilmente.

### 🛠️ Arreglo del error con nombres especiales (Issue 6)
El script original tenía un error real: si el nombre de alguien traía una barra `/` (como la prueba de `Kevin Ospina / K-Dev`), Python creía que era una subcarpeta y sacaba un error de `FileNotFoundError`.
- Lo arreglamos usando `re.sub` en la función `nombre_de_archivo()` para cambiar caracteres como `/`, `:`, `?` por guiones bajos en el archivo guardado en el disco.
- En el diploma sigue saliendo el nombre completo de la persona tal cual como se escribió en el CSV.

### 📦 Paquete ZIP y resumen con estadísticas (Issue 7 - Nuestra mejora)
Como mejora de nuestro equipo:
- El script empaqueta automáticamente todos los diplomas generados y el archivo `verificacion.csv` en un solo archivo comprimido llamado `certificados_evento.zip`. Así se pueden compartir todos de una sola vez.
- En `index.html` montamos una página donde se ve el resumen de cuántos certificados salieron y cuántos por cada puesto (oro, plata, bronce, etc.), junto con el botón para descargar el ZIP.

---

## 📁 Archivos del Proyecto

| Archivo | Qué es | Quién lo administra |
|---|---|---|
| `participantes.csv` | La lista con los nombres, roles, equipos y proyectos | Quien organiza el evento |
| `plantilla.html` | El diseño base con las etiquetas `{{ }}` que se reemplazan | El diseñador |
| `generar_certificados.py` | El script en Python que hace toda la magia | El programador |
| `verificacion.csv` | Archivo que crea Python con los códigos únicos | El script (automático) |
| `certificados_evento.zip` | El archivo comprimido con todos los diplomas | El script (automático) |

Así trabajan las automatizaciones reales: **los datos, el diseño y el código van separados**. Se puede cambiar la lista de personas o los colores sin tener que tocar el código de Python.

---

## 🧠 Cosas de Python que practicamos en este taller

| Concepto | Dónde se ve en el código | Para qué sirve |
|---|---|---|
| **Rutas con Path** | `PLANTILLA = Path("plantilla.html")` | Para abrir y guardar archivos sin que falle en Windows o Linux |
| **Listas** | `MESES = ["enero", "febrero", ...]` | Para guardar los meses del año en orden |
| **Diccionarios** | `persona["nombre"]` | Cada fila del CSV se lee como clave y valor |
| **Funciones** | `def llenar_plantilla(...)` | Para no repetir código y organizar el script |
| **Ciclo `for`** | `for persona in participantes:` | Para repetir la misma tarea con cada persona de la lista |
| **Reemplazo de texto** | `texto.replace("{{nombre}}", valor)` | Cambia las llaves de la plantilla por el dato real |
| **Archivos ZIP** | `zipfile.ZipFile(...)` | Módulo de Python para comprimir archivos sin instalar nada |
| **Contar datos** | `Counter(p["rol"] for p in ...)` | Para sacar la cuenta de cuántos diplomas hay por rol |
| **Expresiones regulares** | `re.sub(r'[\\/*?:"<>|]', '_', ...)` | Para limpiar caracteres raros en los nombres de archivo |

---

## 💡 ¿Qué más automatizaríamos?

Como cierre del taller, cada uno pensó en una idea para automatizar cosas de la vida real, del estudio o del trabajo:

1. **Miguel Arenas:**
   > *"Enviar los diplomas automáticamente por correo a cada persona usando Python (`smtplib`), para no tener que mandarlos uno por uno a mano."*

2. **Miguelangel Reyes:**
   > *"Ponerle a cada certificado un código QR que al escanearse con el celular abra una página web y diga si el certificado es auténtico o no."*

3. **Samuel Lopombis:**
   > *"Hacer que el programa convierta los certificados a PDF directamente desde Python, para poder enviarlos directo por WhatsApp o imprimirlos más rápido."*

4. **Jetbe Suárez:**
   > *"Crear una página web sencilla donde los profes puedan arrastrar el archivo de Excel con los estudiantes y descargar los certificados listos en un clic."*
