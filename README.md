# Subtítulos Web

Pequeña app para obtener subtítulos automáticos de YouTube y mostrar el texto.

Cómo usar

1. Activar el venv desde la raíz del proyecto:

```powershell
& .venv\Scripts\Activate.ps1
```

2. Instalar dependencias (desde la carpeta `subtitulos_web` o desde la raíz usando la ruta del archivo):

```powershell
pip install -r subtitulos_web\requirements.txt
```

3. Ejecutar la app (desde la raíz del workspace):

```powershell
python subtitulos_web\app.py
```

Abrir en el navegador: http://127.0.0.1:5000

Notas

- El servidor usa `yt-dlp` para descargar subtítulos automáticos. `ffmpeg` o un runtime JS pueden mejorar la extracción en algunos casos.
- `download_subs.py` es un helper CLI si prefieres usar yt-dlp desde la línea de comandos.
