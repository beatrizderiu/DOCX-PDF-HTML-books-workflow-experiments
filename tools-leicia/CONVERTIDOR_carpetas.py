import os
import glob
import subprocess
import markdown
import shutil

# --- CONFIGURACIÓN ---
RUTA_MARKER_SINGLE = r"C:\IA_SYSTEMS\MarkerSystem\marker_env\Scripts\marker_single.exe"
TEMP_DIR = "temp_marker_output"

ESTILO_CSS = """
<style>
    :root {
        --ancho-lectura: 700px;
        --color-fondo: #fcfbf9;
        --color-texto: #2c2c2c;
        --color-titulo: #8b2d2d;
    }
    
    body {
        font-family: 'Merriweather', 'Georgia', serif;
        background-color: var(--color-fondo);
        color: var(--color-texto);
        margin: 0;
        padding: 40px 20px;
        line-height: 1.8;
        font-size: 19px;
    }

    .libro-container {
        max-width: var(--ancho-lectura);
        margin: 0 auto;
        background: white;
        padding: 60px;
        box-shadow: 0 4px 25px rgba(0,0,0,0.05);
        border-radius: 8px;
    }

    h1 {
        font-family: 'Helvetica Neue', sans-serif;
        color: var(--color-titulo);
        font-size: 2.5em;
        text-align: center;
        margin-top: 60px;
        margin-bottom: 30px;
        border-bottom: 2px solid #eee;
        padding-bottom: 15px;
    }

    h2 {
        font-family: 'Helvetica Neue', sans-serif;
        color: #444;
        font-size: 1.8em;
        margin-top: 40px;
        border-left: 4px solid var(--color-titulo);
        padding-left: 15px;
    }

    h3 {
        font-family: 'Helvetica Neue', sans-serif;
        font-size: 1.4em;
        color: #666;
    }

    p { margin-bottom: 1.5em; text-align: justify; }
    
    blockquote {
        font-style: italic;
        border-left: 3px solid #ccc;
        margin: 20px 0;
        padding-left: 20px;
        color: #555;
    }

    img {
        max-width: 100%;
        height: auto;
        display: block;
        margin: 30px auto;
        border-radius: 4px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    code {
        background: #eee;
        padding: 2px 5px;
        border-radius: 3px;
        font-family: monospace;
        font-size: 0.9em;
    }
</style>
"""

def procesar_libro():
    archivos = glob.glob("*.pdf")
    if not archivos:
        print("❌ No encontré ningún archivo PDF en esta carpeta.")
        return

    pdf_file = archivos[0]
    nombre_base = os.path.splitext(pdf_file)[0]

    # Crear carpeta principal "libro [nombre]"
    carpeta_libro = f"libro {nombre_base}"
    os.makedirs(carpeta_libro, exist_ok=True)
    carpeta_temp_dest = os.path.join(carpeta_libro, "temp")
    
    print(f"📖 Libro detectado: {pdf_file}")
    print("🚀 Iniciando Marker (esto usa IA para entender la estructura)...")
    print("   Por favor espera, puede tardar unos minutos...")

    comando = [
        RUTA_MARKER_SINGLE,
        pdf_file,
        "--output_dir", TEMP_DIR
    ]

    try:
        subprocess.run(comando, check=True)
    except subprocess.CalledProcessError:
        print("❌ Error al ejecutar Marker. Revisa que el entorno esté correcto.")
        return
    except FileNotFoundError:
        print("❌ No encuentro el ejecutable marker_single en la ruta especificada.")
        print(f"   Verifica que exista: {RUTA_MARKER_SINGLE}")
        return

    mds = glob.glob(f"{TEMP_DIR}/**/*.md", recursive=True)
    if not mds:
        print("❌ Marker terminó pero no generó ningún archivo .md")
        return
    ruta_md = mds[0]
    carpeta_imagenes = os.path.dirname(ruta_md)

    print("✅ Estructura extraída correctamente.")
    print("⚙️ Convirtiendo a HTML...")

    with open(ruta_md, "r", encoding="utf-8") as f:
        contenido_md = f.read()
    html_contenido = markdown.markdown(contenido_md)

    html_final = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nombre_base}</title>
    <link href="https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@0,300;0,700;1,300&display=swap" rel="stylesheet">
    {ESTILO_CSS}
</head>
<body>
    <div class="libro-container">
        {html_contenido}
    </div>
</body>
</html>
    """

    nombre_salida = os.path.join(carpeta_libro, f"{nombre_base}_WEB.html")
    with open(nombre_salida, "w", encoding="utf-8") as f:
        f.write(html_final)

    # Copiar imágenes a carpeta principal
    for archivo in os.listdir(carpeta_imagenes):
        if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            origen = os.path.join(carpeta_imagenes, archivo)
            destino = os.path.join(carpeta_libro, archivo)
            if not os.path.exists(destino):
                shutil.copy2(origen, destino)

    # Mover carpeta temporal dentro de la carpeta principal como "temp"
    if os.path.exists(TEMP_DIR):
        if os.path.exists(carpeta_temp_dest):
            shutil.rmtree(carpeta_temp_dest)
        shutil.move(TEMP_DIR, carpeta_temp_dest)

    print(f"\n✨ ¡LISTO! Todo se ha organizado en: {carpeta_libro}")
    print("   Abre el HTML para ver tu libro.")

if __name__ == "__main__":
    procesar_libro()