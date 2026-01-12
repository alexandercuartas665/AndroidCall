@echo off
REM ===================================================
REM Configuracion del Emulador Android + ADB
REM ===================================================

setlocal enabledelayedexpansion

echo.
echo ===============================================
echo  VERIFICAR EMULADOR EN EJECUCION
echo ===============================================
echo.

set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk
set JAVA_HOME=C:\Program Files\Microsoft\jdk-17.0.17.10-hotspot
set PATH=%JAVA_HOME%\bin;%ANDROID_SDK%\platform-tools;%PATH%

REM Verificar adb
echo [1] Buscando adb...
if exist "%ANDROID_SDK%\platform-tools\adb.exe" (
    echo [OK] ADB encontrado
    "%ANDROID_SDK%\platform-tools\adb.exe" version
) else (
    echo [ERROR] ADB no encontrado. 
    echo Asegúrate de ejecutar Android Studio primero.
    pause
    exit /b 1
)

REM Conectar con emulador
echo.
echo [2] Listando dispositivos/emuladores conectados...
"%ANDROID_SDK%\platform-tools\adb.exe" devices

echo.
echo [3] Si no ves tu emulador arriba:
echo     - Abre Android Studio
echo     - Device Manager (Tools ^> Device Manager)
echo     - Play button para iniciar AVD
echo     - Espera a que cargue completamente (2-3 min)
echo.
echo Presiona una tecla cuando el emulador esté listo...
pause

REM Verificar conexion
echo.
echo [4] Verificando conexión...
"%ANDROID_SDK%\platform-tools\adb.exe" devices
echo.
echo [SIGUIENTE PASO]
echo Ejecuta: test_audio_setup.bat
echo.
pause
