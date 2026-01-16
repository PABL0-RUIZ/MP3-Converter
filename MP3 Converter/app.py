import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from urllib.parse import quote
import yt_dlp
import imageio_ffmpeg

app = Flask(__name__)
DOWNLOAD_FOLDER = os.path.join(os.getcwd(), 'downloads')

# Asegurar que el directorio de descargas existe
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download_video():
    data = request.json
    video_url = data.get('url')

    if not video_url:
        return jsonify({'error': 'No URL provided'}), 400

    try:
        # Obtener ruta de ffmpeg automáticamente
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'ffmpeg_location': ffmpeg_path, # Clave para que yt-dlp encuentre ffmpeg
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
            'noplaylist': True,  # CRÍTICO: Solo descarga el video específico, no la playlist/mix completa
            'ignoreerrors': False,  # Detener si hay errores
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,  # Asegurar extracción completa del video individual
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Obtener lista de archivos antes de la descarga
            files_before = set(os.listdir(DOWNLOAD_FOLDER))
            
            info = ydl.extract_info(video_url, download=True)
            title = info.get('title', 'audio')
            
            # Obtener lista de archivos después de la descarga
            files_after = set(os.listdir(DOWNLOAD_FOLDER))
            
            # Encontrar el archivo nuevo (el que se acaba de descargar)
            new_files = files_after - files_before
            
            if new_files:
                # Tomar el primer archivo nuevo (debería ser solo uno)
                actual_filename = list(new_files)[0]
            else:
                # Fallback: buscar archivos .mp3 que contengan parte del título
                actual_filename = f"{title}.mp3"
            
            # Codificar el nombre del archivo real para URL (soluciona problemas con caracteres especiales)
            filename_encoded = quote(actual_filename)
            download_url = f"/download_file/{filename_encoded}"
            
            return jsonify({
                'message': 'Descarga completada', 
                'title': title,
                'filename': actual_filename,  # Nombre real del archivo
                'download_url': download_url  # URL codificada para descargar desde el navegador
            })

    except Exception as e:
        print(f"Error detallado: {e}") # Log para debugging consola
        return jsonify({'error': str(e)}), 500

@app.route('/download_file/<path:filename>')
def download_file(filename):
    """
    Sirve el archivo MP3 más reciente para descarga directa al navegador.
    Esto permite que el navegador abra el diálogo 'Guardar como'.
    """
    try:
        # Obtener todos los archivos MP3 en la carpeta
        mp3_files = [f for f in os.listdir(DOWNLOAD_FOLDER) if f.endswith('.mp3')]
        
        if not mp3_files:
            return jsonify({'error': 'No hay archivos MP3 disponibles'}), 404
        
        # Ordenar por fecha de modificación (el más reciente primero)
        mp3_files.sort(key=lambda x: os.path.getmtime(os.path.join(DOWNLOAD_FOLDER, x)), reverse=True)
        
        # Tomar el archivo más reciente
        latest_file = mp3_files[0]
        
        # Servir el archivo con as_attachment=True para forzar descarga
        # mimetype asegura que el navegador lo reconozca como audio
        return send_from_directory(
            DOWNLOAD_FOLDER, 
            latest_file, 
            as_attachment=True,
            download_name=latest_file,  # Nombre del archivo para la descarga
            mimetype='audio/mpeg'
        )
        
    except Exception as e:
        print(f"Error al servir archivo: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
