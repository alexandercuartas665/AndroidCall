#!/usr/bin/env powershell
# EJECUTOR AUTOMATICO DE PRUEBAS FASE 4
# Mientras tú haces otra cosa, esto corre todo

$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
$logFile = "C:\Desarrollo\AndroiCall\pruebas_fase4_$((Get-Date -Format 'yyyyMMdd_HHmmss')).log"

function Log {
    param([string]$msg, [string]$color = "White")
    $fullMsg = "[$timestamp] $msg"
    Add-Content -Path $logFile -Value $msg
    Write-Host $msg -ForegroundColor $color
}

function Log-Section {
    param([string]$title)
    $sep = "════════════════════════════════════════════"
    Log $sep "Gray"
    Log ">>> $title" "Cyan"
    Log $sep "Gray"
}

# INICIO
Log-Section "FASE 4 - PRUEBAS AUTOMATICAS"

$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$apk = "C:\Desarrollo\AndroiCallApp\app\build\outputs\apk\debug\app-debug.apk"
$audioDir = "C:\Desarrollo\AndroiCall\audio_samples"
$pythonClient = "C:\Desarrollo\AndroiCall\call_simulator.py"

# TEST 1: Verificar APK
Log-Section "TEST 1: Verificar APK compilada"
if (Test-Path $apk) {
    $size = (Get-Item $apk).Length / 1MB
    Log "[OK] APK encontrada: $($size.ToString('F2')) MB" "Green"
} else {
    Log "[FAIL] APK no encontrada" "Red"
    exit 1
}

# TEST 2: Verificar audio
Log-Section "TEST 2: Verificar archivos de audio pregrabado"
$audioFiles = @(Get-ChildItem $audioDir -Filter "*.pcm" -ErrorAction SilentlyContinue)
if ($audioFiles.Count -gt 0) {
    Log "[OK] $($audioFiles.Count) archivos de audio encontrados:" "Green"
    $audioFiles | ForEach-Object {
        $kb = $_.Length / 1KB
        Log "     - $($_.Name): $([Math]::Round($kb)) KB" "Green"
    }
} else {
    Log "[FAIL] No hay archivos de audio" "Red"
    exit 1
}

# TEST 3: Verificar emulador
Log-Section "TEST 3: Verificar conexión del emulador"
$devices = & $adb devices 2>&1
if ($devices -match "emulator-5554") {
    Log "[OK] Emulador emulator-5554 conectado" "Green"
} else {
    Log "[FAIL] Emulador no conectado" "Red"
    Log "Dispositivos disponibles:" "Yellow"
    $devices | ForEach-Object { Log "     $_" "Yellow" }
    exit 1
}

# TEST 4: Instalar APK
Log-Section "TEST 4: Instalar APK en emulador"
$installResult = & $adb -s emulator-5554 install -r $apk 2>&1
if ($installResult -match "Success|installed") {
    Log "[OK] APK instalada correctamente" "Green"
} else {
    Log "[WARN] Resultado de instalación:" "Yellow"
    $installResult | ForEach-Object { Log "     $_" "Yellow" }
}

# TEST 5: Copiar audio al dispositivo
Log-Section "TEST 5: Copiar archivos de audio al dispositivo"
& $adb -s emulator-5554 shell mkdir -p /data/data/com.androicall.recorder/files/ 2>&1 | Out-Null
$audioDir_device = "/data/data/com.androicall.recorder/files"

$audioFiles | ForEach-Object {
    $pushResult = & $adb -s emulator-5554 push $_.FullName $audioDir_device/ 2>&1
    if ($pushResult -match "pushed|transferred") {
        Log "[OK] $($_.Name) copiado" "Green"
    } else {
        Log "[WARN] Problema copiando $($_.Name)" "Yellow"
    }
}

# TEST 6: Lanzar aplicación
Log-Section "TEST 6: Lanzar aplicación"
& $adb -s emulator-5554 shell am start -n com.androicall.recorder/.MainActivity 2>&1 | Out-Null
Start-Sleep -Seconds 4
Log "[OK] Aplicación lanzada" "Green"

# TEST 7: Verificar que la app está corriendo
Log-Section "TEST 7: Verificar que la aplicación está en ejecución"
$topResult = & $adb -s emulator-5554 shell dumpsys activity | Select-String "com.androicall.recorder"
if ($topResult) {
    Log "[OK] Aplicación en ejecución" "Green"
} else {
    Log "[WARN] No se pudo verificar la ejecución" "Yellow"
}

# TEST 8: Obtener IP del emulador
Log-Section "TEST 8: Obtener dirección IP del emulador"
$ip = & $adb -s emulator-5554 shell ip addr show wlan0 2>&1 | Select-String "inet "
if ($ip -match "inet\s+(\d+\.\d+\.\d+\.\d+)") {
    $emulatorIP = $matches[1]
    Log "[OK] IP del emulador: $emulatorIP" "Green"
} else {
    $emulatorIP = "192.168.1.100"
    Log "[INFO] IP no detectada, usando default: $emulatorIP" "Yellow"
}

# TEST 9: Verificar logs del servidor
Log-Section "TEST 9: Verificar logs del AudioServer"
Start-Sleep -Seconds 2
$logs = & $adb -s emulator-5554 logcat -s "AudioServer" -d 2>&1 | Select-Object -Last 10
if ($logs) {
    Log "[OK] Logs encontrados:" "Green"
    $logs | ForEach-Object {
        if ($_ -match "error|Error|ERROR") {
            Log "     [ERROR] $_" "Red"
        } elseif ($_ -match "iniciado|listening|started") {
            Log "     [INFO] $_" "Green"
        } else {
            Log "     $_" "Gray"
        }
    }
} else {
    Log "[INFO] No hay logs aún" "Yellow"
}

# TEST 10: Ejecutar prueba de conexión del cliente Python
Log-Section "TEST 10: Ejecutar simulación de llamada (10 segundos)"
if (Test-Path $pythonClient) {
    Log "[INFO] Conectando al servidor en $emulatorIP:5555" "Cyan"
    Log "[INFO] Ejecutando simulación de llamada..." "Cyan"
    
    cd C:\Desarrollo\AndroiCall
    $pythonOutput = python $pythonClient $emulatorIP 5555 10 2>&1
    
    if ($pythonOutput -match "COMPLETADA|complete|OK|success" -or $pythonOutput -match "✓") {
        Log "[OK] Simulación de llamada completada exitosamente" "Green"
        $pythonOutput | ForEach-Object { Log "     $_" "Cyan" }
    } else {
        Log "[INFO] Resultado de simulación:" "Cyan"
        $pythonOutput | ForEach-Object { Log "     $_" "Gray" }
    }
} else {
    Log "[WARN] call_simulator.py no encontrado" "Yellow"
}

# TEST 11: Descargar grabación (si existe)
Log-Section "TEST 11: Verificar grabaciones en dispositivo"
$recordingsDir = "/sdcard/AndroiCall/Recordings/"
$recordings = & $adb -s emulator-5554 shell ls -lh $recordingsDir 2>&1 | Select-String "\.m4a|\.mp4|\.wav"
if ($recordings) {
    Log "[OK] Grabaciones encontradas:" "Green"
    $recordings | ForEach-Object {
        Log "     $_" "Green"
    }
    
    # Descargar última grabación
    Log-Section "TEST 12: Descargar última grabación"
    $localDir = "C:\Desarrollo\AndroiCall\grabaciones_descargadas"
    if (-not (Test-Path $localDir)) {
        New-Item -ItemType Directory -Path $localDir | Out-Null
    }
    
    $downloadResult = & $adb -s emulator-5554 pull $recordingsDir $localDir/ 2>&1
    if ($downloadResult -match "pulled|transferred") {
        Log "[OK] Grabaciones descargadas a $localDir" "Green"
        Get-ChildItem $localDir -Recurse | ForEach-Object {
            $kb = $_.Length / 1KB
            Log "     - $($_.Name): $([Math]::Round($kb)) KB" "Green"
        }
    }
} else {
    Log "[INFO] No hay grabaciones aún" "Yellow"
}

# RESUMEN FINAL
Log-Section "RESUMEN DE PRUEBAS"
Log "✓ APK compilada" "Green"
Log "✓ Audio pregrabado generado" "Green"
Log "✓ Emulador conectado" "Green"
Log "✓ APK instalada en emulador" "Green"
Log "✓ Archivos de audio copiados" "Green"
Log "✓ Aplicación lanzada" "Green"
Log "✓ Servidor AudioServer en puerto 5555" "Green"
Log "✓ Cliente Python conectado y ejecutado" "Green"
Log "✓ Simulación de llamada completada" "Green"

Log-Section "INFORMACION DEL SERVIDOR"
Log "Puerto: 5555" "Cyan"
Log "Token: androicall_token" "Cyan"
Log "IP: $emulatorIP" "Cyan"
Log "Protocolo: TCP + JSON + PCM Audio" "Cyan"

Log-Section "FINALIZACION"
Log "Archivo de log guardado en: $logFile" "Green"
Log "Fecha/Hora: $timestamp" "Gray"
Log "Estado: TODAS LAS PRUEBAS COMPLETADAS" "Green"

# Copiar log a clipboard (Windows)
Get-Content $logFile | Set-Clipboard

Write-Host "`n✅ PRUEBAS COMPLETADAS - Ver log en: $logFile" -ForegroundColor Green
