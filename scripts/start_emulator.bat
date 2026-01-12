@echo off
REM ===================================================
REM Iniciar Emulador - Version Simplificada
REM ===================================================

setlocal enabledelayedexpansion

echo.
echo ===============================================
echo  INICIAR EMULADOR ANDROID
echo ===============================================
echo.

set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk

echo [1] Esperando a que Android Studio se haya ejecutado...
echo      (Si no lo has hecho, cierra este script y:)
echo      - Abre Android Studio
echo      - Ve a Device Manager
echo      - Crea un AVD (API 33+)
echo      - Cierra Android Studio
echo.
echo Presiona una tecla para continuar...
pause

REM Intentar ubicar herramientas
if exist "%ANDROID_SDK%\tools\bin\avdmanager.bat" (
    echo.
    echo [2] Listando dispositivos virtuales disponibles:
    echo.
    call "%ANDROID_SDK%\tools\bin\avdmanager.bat" list avd
) else (
    echo [ERROR] avdmanager no encontrado
    echo Ruta buscada: %ANDROID_SDK%\tools\bin\avdmanager.bat
    pause
    exit /b 1
)

echo.
echo [3] Ingresa el nombre EXACTO del AVD (como aparece arriba):
set /p AVD_NAME="Nombre del AVD: "

if "!AVD_NAME!"=="" (
    echo [ERROR] Debes ingresar un nombre
    pause
    exit /b 1
)

REM Buscar emulator.exe
echo.
echo [4] Buscando emulator.exe...
if exist "%ANDROID_SDK%\emulator\emulator.exe" (
    set EMULATOR=%ANDROID_SDK%\emulator\emulator.exe
    echo [OK] Encontrado
) else (
    echo [ERROR] No se encontró emulator.exe
    pause
    exit /b 1
)

REM Iniciar emulador
echo.
echo [5] Iniciando emulador: !AVD_NAME!
echo      Espera 2-3 minutos...
echo.
start "Android Emulator" "!EMULATOR!" -avd "!AVD_NAME!" -no-snapshot-save

echo [OK] Emulador iniciado
echo.
echo Presiona una tecla cuando veas la pantalla de Android en el emulador...
pause

echo.
echo [SIGUIENTE]
echo Ejecuta: verify_adb.bat
echo.
pause

