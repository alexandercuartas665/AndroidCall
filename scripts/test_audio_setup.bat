@echo off
REM ===================================================
REM Test Setup Audio en Emulador
REM ===================================================

setlocal enabledelayedexpansion

echo.
echo ===============================================
echo  TEST AUDIO SETUP
echo ===============================================
echo.

set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk
set PATH=%ANDROID_SDK%\platform-tools;%PATH%

echo [1] Listando dispositivos:
"%ANDROID_SDK%\platform-tools\adb.exe" devices

echo.
echo [2] Creando directorio para audios en emulador...
"%ANDROID_SDK%\platform-tools\adb.exe" shell "mkdir -p /sdcard/Calls"

echo.
echo [3] Verificando carpeta creada:
"%ANDROID_SDK%\platform-tools\adb.exe" shell "ls -la /sdcard/Calls"

echo.
echo [4] Informacion de audio en el dispositivo:
"%ANDROID_SDK%\platform-tools\adb.exe" shell "dumpsys media.audio_flinger"

echo.
echo [PROXIMO PASO]
echo Para simular llamadas entrantes:
echo.
echo Abre otra terminal y ejecuta:
echo   telnet localhost 5554
echo.
echo Luego en telnet:
echo   gsm call 5551234567
echo.
echo Presiona una tecla...
pause
