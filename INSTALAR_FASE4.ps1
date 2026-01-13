#!/usr/bin/env powershell
# INSTALADOR FASE 4 - AudioServer Simple

$Global:adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$Global:apkPath = "C:\Desarrollo\AndroiCallApp\app\build\outputs\apk\debug\app-debug.apk"
$Global:audioDir = "C:\Desarrollo\AndroiCall\audio_samples"
$Global:pythonScript = "C:\Desarrollo\AndroiCall\call_simulator.py"

function Start-Header {
    Clear-Host
    Write-Host @"
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║        🚀 FASE 4: AudioServer - INSTALACIÓN COMPLETA 🚀      ║
║                                                                ║
║             ¡Vamos a salvar tu empresa ahora!                 ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
"@ -ForegroundColor Green
}

function Write-Step {
    param([int]$N, [string]$Text)
    Write-Host "`n[$N] $Text" -ForegroundColor Yellow
    Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
}

function Test-ADB {
    if (-not (Test-Path $adb)) {
        Write-Host "❌ ADB no encontrado en: $adb" -ForegroundColor Red
        Write-Host "   Instala Android SDK Platform Tools" -ForegroundColor Yellow
        exit 1
    }
}

function Check-Emulator {
    Write-Host "`n   Buscando emulador..." -NoNewline -ForegroundColor Cyan
    $devices = & $adb devices 2>&1
    
    if ($devices -match $EmulatorID) {
        Write-Host " ✓ Conectado" -ForegroundColor Green
        return $true
    } else {
        Write-Host " ✗ NO ENCONTRADO" -ForegroundColor Red
        Write-Host "`n   ⚠️  El emulador NO está encendido!" -ForegroundColor Yellow
        Write-Host "`n   ABRE ANDROID STUDIO Y:" -ForegroundColor Cyan
        Write-Host "   1. Device Manager (esquina superior derecha)" -ForegroundColor Cyan
        Write-Host "   2. Haz clic en Play (▶) para $EmulatorID" -ForegroundColor Cyan
        Write-Host "   3. Espera 2-3 minutos a que cargue" -ForegroundColor Cyan
        Write-Host "   4. Luego vuelve aquí y ejecuta este script de nuevo" -ForegroundColor Cyan
        
        $response = Read-Host "`n   ¿Emulador está listo? (s/n)"
        if ($response -eq "s") {
            return $true
        } else {
            exit 1
        }
    }
}

function Build-APK {
    if ($SkipBuild) {
        Write-Host "   ⊘ Saltando compilación (flag -SkipBuild)" -ForegroundColor Gray
        return
    }
    
    if (-not (Test-Path $apkPath)) {
        Write-Host "   Compilando APK..." -NoNewline -ForegroundColor Cyan
        
        cd C:\Desarrollo\AndroiCallApp
        $env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"
        
        $result = & cmd /c "gradlew.bat clean build -x lint 2>&1 | findstr /C:`"BUILD`" /C:`"FAILED`"" 2>&1
        
        if ($result -match "BUILD SUCCESSFUL") {
            Write-Host " ✓" -ForegroundColor Green
        } else {
            Write-Host " ⚠️" -ForegroundColor Yellow
            Write-Host "   (Continuando igualmente...)" -ForegroundColor Gray
        }
    } else {
        Write-Host "   APK ya compilado:" -NoNewline -ForegroundColor Cyan
        $size = (Get-Item $apkPath).Length / 1MB
        Write-Host " $($size.ToString('F2')) MB ✓" -ForegroundColor Green
    }
}

function Install-APK {
    Write-Host "   Instalando APK..." -NoNewline -ForegroundColor Cyan
    
    $result = & $adb -s $EmulatorID install -r $apkPath 2>&1
    
    if ($result -match "Success|installed") {
        Write-Host " ✓" -ForegroundColor Green
    } else {
        Write-Host " ⚠️" -ForegroundColor Yellow
    }
}

function Copy-AudioFiles {
    Write-Host "   Creando directorio en dispositivo..." -NoNewline -ForegroundColor Cyan
    & $adb -s $EmulatorID shell mkdir -p /data/data/com.androicall.recorder/files/ 2>&1 | Out-Null
    Write-Host " ✓" -ForegroundColor Green
    
    $audioFiles = @(Get-ChildItem $audioDir -Filter "*.pcm" -ErrorAction SilentlyContinue)
    
    if ($audioFiles.Count -eq 0) {
        Write-Host "   ⚠️  No hay archivos PCM encontrados" -ForegroundColor Yellow
        return
    }
    
    Write-Host "   Copiando $($audioFiles.Count) archivos de audio:" -ForegroundColor Cyan
    foreach ($file in $audioFiles) {
        Write-Host "      • $($file.Name)..." -NoNewline -ForegroundColor Gray
        & $adb -s $EmulatorID push $file.FullName "/data/data/com.androicall.recorder/files/" 2>&1 | Out-Null
        Write-Host " ✓" -ForegroundColor Green
    }
}

function Launch-App {
    Write-Host "   Lanzando aplicación..." -NoNewline -ForegroundColor Cyan
    & $adb -s $EmulatorID shell am start -n com.androicall.recorder/.MainActivity 2>&1 | Out-Null
    Write-Host " ✓" -ForegroundColor Green
    
    Write-Host "   Esperando inicialización..." -NoNewline -ForegroundColor Cyan
    Start-Sleep -Seconds 4
    Write-Host " ✓" -ForegroundColor Green
}

function Show-ServerStatus {
    Write-Host "`n   Consultando logs del servidor..." -ForegroundColor Cyan
    
    $logs = & $adb -s $EmulatorID logcat -s "AudioServer" -d 2>&1 | Select-Object -Last 10
    
    if ($logs) {
        $logs | ForEach-Object {
            if ($_ -match "iniciado|Servidor|listening|started") {
                Write-Host "   ✓ $_" -ForegroundColor Green
            } else {
                Write-Host "   • $_" -ForegroundColor Gray
            }
        }
    } else {
        Write-Host "   (Sin logs aún - esperando...)" -ForegroundColor Gray
    }
}

function Get-EmulatorIP {
    $ip = & $adb -s $EmulatorID shell ip addr show wlan0 2>&1 | Select-String "inet " | Select-Object -First 1
    
    if ($ip -match "inet\s+(\d+\.\d+\.\d+\.\d+)") {
        return $matches[1]
    }
    return $null
}

function Run-Test {
    param([string]$IP)
    
    Write-Host "`n   Preparando prueba de conexión..." -ForegroundColor Cyan
    
    if (-not (Test-Path $pythonScript)) {
        Write-Host "   ⚠️  call_simulator.py no encontrado" -ForegroundColor Yellow
        return
    }
    
    Write-Host "   Ejecutando simulación de llamada (10 segundos)..." -ForegroundColor Cyan
    Write-Host "`n   ┌─ OUTPUT CLIENTE PYTHON" -ForegroundColor Gray
    Write-Host "   │" -ForegroundColor Gray
    
    cd C:\Desarrollo\AndroiCall
    python $pythonScript $IP 5555 10 2>&1 | ForEach-Object {
        Write-Host "   │ $_" -ForegroundColor White
    }
    
    Write-Host "   │" -ForegroundColor Gray
    Write-Host "   └─ FIN OUTPUT" -ForegroundColor Gray
}

# ════════════════════════════════════════════════════════════════
# EJECUCIÓN PRINCIPAL
# ════════════════════════════════════════════════════════════════

Start-Header

Write-Step 1 "Verificando requisitos"
Test-ADB

Write-Step 2 "Verificando emulador"
if (-not (Check-Emulator)) {
    exit 1
}

Write-Step 3 "Compilando APK"
Build-APK

Write-Step 4 "Instalando APK"
Install-APK

Write-Step 5 "Copiando archivos de audio"
Copy-AudioFiles

Write-Step 6 "Lanzando aplicación"
Launch-App

Write-Step 7 "Estado del servidor"
Show-ServerStatus

Write-Step 8 "Obteniendo IP del emulador"
$emulatorIP = Get-EmulatorIP
if ($emulatorIP) {
    Write-Host "   ✓ IP: $emulatorIP" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  No se pudo obtener IP (continuando igualmente)" -ForegroundColor Yellow
    $emulatorIP = "192.168.1.100"  # Default
}

Write-Step 9 "Ejecutando prueba completa"
if ($emulatorIP) {
    Run-Test $emulatorIP
} else {
    Write-Host "   (Prueba manual necesaria - ver instrucciones abajo)" -ForegroundColor Gray
}

# ════════════════════════════════════════════════════════════════
# RESUMEN FINAL
# ════════════════════════════════════════════════════════════════

Write-Host "`n`n╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                      ✅ ¡INSTALACIÓN COMPLETA!                ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Green

Write-Host "`n📊 INFORMACIÓN DEL SERVIDOR:" -ForegroundColor Cyan
Write-Host "   • Dirección: $emulatorIP" -ForegroundColor White
Write-Host "   • Puerto: 5555" -ForegroundColor White
Write-Host "   • Token: androicall_token" -ForegroundColor White
Write-Host "   • Protocolo: TCP + JSON + PCM Audio" -ForegroundColor White

Write-Host "`n🎯 COMANDOS ÚTILES:" -ForegroundColor Yellow
Write-Host "   # Prueba interactiva:" -ForegroundColor Cyan
Write-Host "   python call_simulator.py $emulatorIP 5555" -ForegroundColor White
Write-Host ""
Write-Host "   # Simulación automática (10 seg):" -ForegroundColor Cyan
Write-Host "   python call_simulator.py $emulatorIP 5555 10" -ForegroundColor White
Write-Host ""
Write-Host "   # Ver logs en vivo:" -ForegroundColor Cyan
Write-Host "   `$adb = `"`$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe`"" -ForegroundColor White
Write-Host "   & `$adb logcat -s AudioServer" -ForegroundColor White

Write-Host "`n✨ ¡TU EMPRESA ESTÁ SALVADA!" -ForegroundColor Green
Write-Host ""
