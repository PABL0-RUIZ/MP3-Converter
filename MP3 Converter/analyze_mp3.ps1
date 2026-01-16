# Script para analizar archivos MP3 en la carpeta Downloads
$downloadsPath = [Environment]::GetFolderPath('UserProfile') + '\Downloads'
$shell = New-Object -ComObject Shell.Application
$folder = $shell.Namespace($downloadsPath)

# Obtener todos los archivos MP3
$mp3Files = Get-ChildItem -Path $downloadsPath -Filter *.mp3 -File

Write-Host ""
Write-Host "=================================================="
Write-Host "   ANÁLISIS DE ARCHIVOS MP3 EN DOWNLOADS"
Write-Host "=================================================="
Write-Host ""
Write-Host "Carpeta: $downloadsPath"
Write-Host "Total de archivos MP3 encontrados: $($mp3Files.Count)"
Write-Host ""

$totalSeconds = 0
$filesWithDuration = 0

if ($mp3Files.Count -gt 0) {
    Write-Host "Archivos:"
    Write-Host ""
    
    foreach ($file in $mp3Files) {
        $shellFile = $folder.ParseName($file.Name)
        
        # Índice 27 suele ser la duración en Windows Explorer
        $duration = $folder.GetDetailsOf($shellFile, 27)
        $sizeMB = [math]::Round($file.Length / 1MB, 2)
        
        Write-Host "  • $($file.Name)"
        Write-Host "    Tamaño: $sizeMB MB"
        
        if ($duration -and $duration -ne "") {
            Write-Host "    Duración: $duration"
            
            # Intentar parsear la duración
            if ($duration -match '(\d+):(\d+):(\d+)') {
                # Formato HH:MM:SS
                $hours = [int]$matches[1]
                $minutes = [int]$matches[2]
                $seconds = [int]$matches[3]
                $fileSeconds = ($hours * 3600) + ($minutes * 60) + $seconds
                $totalSeconds += $fileSeconds
                $filesWithDuration++
            }
            elseif ($duration -match '(\d+):(\d+)') {
                # Formato MM:SS
                $minutes = [int]$matches[1]
                $seconds = [int]$matches[2]
                $fileSeconds = ($minutes * 60) + $seconds
                $totalSeconds += $fileSeconds
                $filesWithDuration++
            }
        } else {
            Write-Host "    Duración: No disponible"
        }
        Write-Host ""
    }
    
    Write-Host "--------------------------------------------------"
    Write-Host ""
    Write-Host "RESUMEN:"
    Write-Host "  Archivos analizados: $($mp3Files.Count)"
    Write-Host "  Archivos con duración: $filesWithDuration"
    Write-Host ""
    
    if ($totalSeconds -gt 0) {
        $totalMinutes = [math]::Floor($totalSeconds / 60)
        $remainingSeconds = $totalSeconds % 60
        $totalHours = [math]::Floor($totalMinutes / 60)
        $remainingMinutes = $totalMinutes % 60
        
        Write-Host "DURACIÓN TOTAL:"
        Write-Host "  $totalSeconds segundos"
        Write-Host "  $totalMinutes minutos y $remainingSeconds segundos"
        Write-Host "  $totalHours horas y $remainingMinutes minutos"
    } else {
        Write-Host "No se pudo determinar la duración de los archivos."
        Write-Host "Esto puede ocurrir si los metadatos no están disponibles."
    }
} else {
    Write-Host "No se encontraron archivos MP3 en la carpeta Downloads."
}

Write-Host ""
Write-Host "=================================================="
Write-Host ""
