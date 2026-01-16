# 🎵 MP3 Converter

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0+-green?style=for-the-badge&logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Status-Activo-success?style=for-the-badge)

¡Bienvenido a **MP3 Converter**! Una aplicación web moderna y elegante para convertir tus videos favoritos de YouTube a formato MP3 de alta calidad de forma sencilla y rápida.

---

## ✨ Características

*   **🎬 Conversión Directa**: Convierte videos de YouTube a MP3 con un solo clic.
*   **🔊 Alta Calidad**: Obtén audio en 192kbps para una excelente experiencia auditiva.
*   **🛠️ FFmpeg Automático**: No necesitas configurar FFmpeg manualmente; la aplicación lo maneja por ti.
*   **📂 Descargas Organizadas**: Los archivos se guardan automáticamente en la carpeta `downloads`.
*   **🚫 Anti-Playlist**: Diseñado para descargar solo el video que necesitas, evitando descargas masivas accidentales de listas de reproducción.
*   **💻 Interfaz Web**: Interfaz de usuario intuitiva y fácil de usar desde tu navegador.

## 🚀 Instalación y Puesta en Marcha

Sigue estos sencillos pasos para echar a andar el proyecto en tu máquina local.

### Prerrequisitos

*   Python 3.8 o superior instalado en tu sistema.

### Pasos

1.  **Clona o descarga** este repositorio en tu equipo.
2.  Abre una terminal en la carpeta del proyecto.
3.  **Instala las dependencias** ejecutando el siguiente comando:

    ```bash
    pip install -r requirements.txt
    ```
    *(Esto instalará Flask, yt-dlp y imageio-ffmpeg automágicamente)*

4.  **Inicia la aplicación**:

    ```bash
    python app.py
    ```

5.  Abre tu navegador web y visita:
    👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📖 Cómo Usar

1.  Copia la **URL** del video de YouTube que quieres convertir.
2.  Pégala en el campo de texto de la aplicación.
3.  Haz clic en el botón de **Descargar**.
4.  ¡Listo! El archivo MP3 se descargará a tu dispositivo y se guardará en la carpeta `downloads` del proyecto.

## 📂 Estructura del Proyecto

```text
MP3 Converter/
├── app.py                 # 🐍 Lógica principal del servidor Flask
├── templates/             # 🎨 Plantillas HTML para la interfaz
├── static/                # 💅 Archivos CSS y scripts JS
├── downloads/             # 🎵 Carpeta destino de tus MP3s
└── requirements.txt       # 📦 Lista de dependencias
```

---
Hecho con ❤️ para los amantes de la música.
