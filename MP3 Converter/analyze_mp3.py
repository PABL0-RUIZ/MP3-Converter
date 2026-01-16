from mutagen.mp3 import MP3
import os
from pathlib import Path

downloads = Path.home() / 'Downloads'
mp3_files = list(downloads.glob('*.mp3'))

print('\n' + '='*50)
print('   ANÁLISIS DE ARCHIVOS MP3 EN DOWNLOADS')
print('='*50 + '\n')

total_seconds = 0
file_count = 0

print('Archivos encontrados:\n')

for mp3_file in mp3_files:
    try:
        audio = MP3(str(mp3_file))
        duration = audio.info.length
        total_seconds += duration
        file_count += 1
        
        mins = int(duration // 60)
        secs = int(duration % 60)
        size_mb = mp3_file.stat().st_size / (1024*1024)
        
        print(f'  • {mp3_file.name}')
        print(f'    Duración: {mins}:{secs:02d} | Tamaño: {size_mb:.2f} MB\n')
    except Exception as e:
        print(f'  • {mp3_file.name}')
        print(f'    Error al leer: {e}\n')

print('-'*50)
print(f'Total de archivos: {file_count}')

total_mins = int(total_seconds // 60)
remaining_secs = int(total_seconds % 60)
total_hours = int(total_mins // 60)
remaining_mins = int(total_mins % 60)

print(f'\n{"DURACIÓN TOTAL:":^50}')
print(f'  {int(total_seconds)} segundos')
print(f'  {total_mins} minutos ({remaining_mins} min {remaining_secs} seg)')
print(f'  {total_hours} horas {remaining_mins} minutos')
print('\n' + '='*50 + '\n')
