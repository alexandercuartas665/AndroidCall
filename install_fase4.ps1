#!/usr/bin/env powershell
<#
.SYNOPSIS
    Script de instalación y prueba de Fase 4 - AudioServer
.DESCRIPTION
    Instala APK, copia audio, lanza app y ejecuta pruebas
#>

param(
    [string]$emulatorId = "emulator-5554"
)

$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$apk = "C:\Desarrollo\AndroiCallApp\app\build\outputs\apk\debug\app-debug.apk"
$audioDir = "C:\Desarrollo\AndroiCall\audio_samples"
$pythonClient = "C:\Desarrollo\AndroiCall\call_simulator.py"

function Write-Header {
    param([string]$text)
    Write-Host "`n╔════════════════════════════════════════╗" -ForegroundColor Cyan
    Write-Host "║ $($text.PadRight(36)) ║" -ForegroundColor Cyan
    Write-Host "╚════════════════════════════════════════╝" -ForegroundColor Cyan
}

function Write-Step {
    param([int]$step, [string]$text)
    Write-Host "`n[$step] $text" -ForegroundColor Yellow
}

$startTime = Get-Date

Write-Header "FASE 4: AudioServer Installation"

# 1. Verificar APK
Write-Step 1 "Verificando APK compilado..."
if (-not (Test-Path $apk)) {
    Write-Host "✗ APK no encontrado en: $apk" -ForegroundColor Red
    exit 1
}
$size = (Get-Item $apk).Length / 1MB
Write-Host "✓ APK encontrado: $($size.ToString('F2')) MB" -ForegroundColor Green

# 2. Verificar audio
Write-Step 2 "Verificando archivos de audio..."
$audioFiles = @(Get-ChildItem $audioDir -Filter "*.pcm")
if ($audioFiles.Count -eq 0) {
    Write-Host "✗ No hay archivos de audio PCM" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Encontrados $($audioFiles.Count) archivos de audio" -ForegroundColor Green
foreach ($file in $audioFiles) {
    Write-Host "  - $($file.Name) ($($file.Length / 1KB) KB)" -ForegroundColor Cyan
}

# 3. Conectar emulador
Write-Step 3 "Verificando emulador..."
$devices = & $adb devices 2>&1
if ($devices -match $emulatorId) {
    Write-Host "✓ Emulador $emulatorId conectado" -ForegroundColor Green
} else {
    Write-Host "✗ Emulador no conectado" -ForegroundColor Red
    Write-Host "Dispositivos disponibles:" -ForegroundColor Yellow
    Write-Host $devices
    exit 1
}

# 4. Instalar APK
Write-Step 4 "Instalando APK..."
Write-Host "(Esto puede tomar 1-2 minutos)..." -ForegroundColor Gray
$result = & $adb -s $emulatorId install -r $apk 2>&1
if ($result -match "Success") {
    Write-Host "✓ APK instalada correctamente" -ForegroundColor Green
} else {
    Write-Host "⚠ Resultado de instalación:" -ForegroundColor Yellow
    Write-Host $result
}

# 5. Dar permiso a archivos
Write-Step 5 "Preparando directorio de archivos..."
& $adb -s $emulatorId shell mkdir -p /data/data/com.androicall.recorder/files/ | Out-Null
Write-Host "✓ Directorio preparado" -ForegroundColor Green

# 6. Copiar audio
Write-Step 6 "Copiando archivos de audio al dispositivo..."
foreach ($audioFile in $audioFiles) {
    Write-Host "  Enviando: $($audioFile.Name)" -NoNewline
    & $adb -s $emulatorId push $audioFile.FullName "/data/data/com.androicall.recorder/files/" 2>&1 | Out-Null
    Write-Host " ✓" -ForegroundColor Green
}

# 7. Lanzar app
Write-Step 7 "Lanzando aplicación..."
& $adb -s $emulatorId shell am start -n com.androicall.recorder/.MainActivity 2>&1 | Out-Null
Write-Host "✓ Aplicación lanzada" -ForegroundColor Green
Write-Host "  Esperando inicialización (5 segundos)..." -ForegroundColor Gray
Start-Sleep -Seconds 5

# 8. Ver logs
Write-Step 8 "Leyendo logs del servidor AudioServer..."
Write-Host "  (Los primeros logs mostrarán si el servidor inició)" -ForegroundColor Gray
& $adb -s $emulatorId logcat -s "AudioServer:I" -m 20 2>&1 | ForEach-Object {
    if ($_ -match "iniciado|listening|started") {
        Write-Host $_ -ForegroundColor Green
    } else {
        Write-Host $_
    }
}

# 9. Resumen
$duration = (Get-Date) - $startTime
Write-Header "Installation Complete!"

Write-Host ""
Write-Host "INFORMACIÓN DEL SERVIDOR:" -ForegroundColor Green
Write-Host "  - Dirección: localhost o 192.168.x.x (IP del emulador)" -ForegroundColor Cyan
Write-Host "  - Puerto: 5555" -ForegroundColor Cyan
Write-Host "  - Token: androicall_token" -ForegroundColor Cyan
Write-Host "  - Protocolo: TCP + JSON + PCM Audio" -ForegroundColor Cyan

Write-Host ""
Write-Host "PRÓXIMOS PASOS:" -ForegroundColor Yellow
Write-Host "  1. Obtener IP del emulador:" -NoNewline
Write-Host " $adb -s $emulatorId shell ip addr" -ForegroundColor Cyan
Write-Host "  2. Ejecutar cliente Python:" -NoNewline
Write-Host " python call_simulator.py <IP> 5555" -ForegroundColor Cyan
Write-Host "  3. Modo automatizado:" -NoNewline
Write-Host " python call_simulator.py <IP> 5555 10" -ForegroundColor Cyan

Write-Host ""
Write-Host "Duración total: $($duration.TotalSeconds.ToString('F1')) segundos" -ForegroundColor Gray

Write-Host ""
Write-Host "✓ ¡LISTO PARA PRUEBAS!" -ForegroundColor Green
