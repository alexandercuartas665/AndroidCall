@echo off
REM ===================================================
REM AndroiCall - Quick Start
REM Menú rápido para acceder a funcionalidades principales
REM ===================================================

setlocal enabledelayedexpansion

:menu
cls
echo.
echo ======================================================
echo          ANDROICALL - MENU RAPIDO
echo          Android Call Simulator + Audio Capture
echo ======================================================
echo.
echo [1] Simulador de Llamadas (Python)
echo [2] Gestor de Audio (Python)
echo [3] Menú Principal Interactivo (Recomendado)
echo [4] Iniciar Emulador
echo [5] Verificar ADB
echo [6] Ver Documentación
echo [7] Salir
echo.
echo ======================================================

set /p option="Selecciona una opcion (1-7): "

if "!option!"=="1" (
    cls
    echo Ejecutando Simulador de Llamadas...
    echo.
    python call_simulator.py
    pause
    goto menu
)

if "!option!"=="2" (
    cls
    echo Ejecutando Gestor de Audio...
    echo.
    python audio_manager.py
    pause
    goto menu
)

if "!option!"=="3" (
    cls
    echo Ejecutando Menú Principal...
    echo.
    python main_menu.py
    goto menu
)

if "!option!"=="4" (
    cls
    echo [INFO] Para iniciar el emulador:
    echo.
    echo Opcion 1 (Recomendada): Desde Android Studio
    echo   - Abre Android Studio
    echo   - Device Manager (esquina superior derecha)
    echo   - Play button en tu AVD
    echo.
    echo Opcion 2: Desde script batch
    echo   - Navega a: scripts\start_emulator.bat
    echo   - Ejecuta el archivo
    echo.
    pause
    goto menu
)

if "!option!"=="5" (
    cls
    echo [INFO] Verificando ADB...
    echo.
    set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk
    "%ANDROID_SDK%\platform-tools\adb.exe" devices
    echo.
    pause
    goto menu
)

if "!option!"=="6" (
    cls
    echo [INFO] Documentacion disponible:
    echo.
    echo 1. README.md
    echo    Descripcion: Guia principal del proyecto
    echo    Abrir: Abre con cualquier editor o navegador
    echo.
    echo 2. RESUMEN_FASE1.md
    echo    Descripcion: Resumen de lo completado en Fase 1
    echo    Contenido: Estado actual, flujos, logros
    echo.
    echo 3. MAGISK_ROOTING_GUIDE.md
    echo    Descripcion: Guia completa para rooting con Magisk
    echo    Contenido: Pasos detallados para captura de audio
    echo.
    echo 4. SETUP_WINDOWS.bat
    echo    Descripcion: Setup inicial (ya ejecutado)
    echo.
    echo Todos los archivos .md estan en:
    echo %CD%
    echo.
    pause
    goto menu
)

if "!option!"=="7" (
    echo.
    echo Bye! Vuelve pronto!
    echo.
    exit /b 0
)

echo.
echo [ERROR] Opcion invalida
pause
goto menu
