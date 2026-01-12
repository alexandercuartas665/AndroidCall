@echo off
REM ===================================================
REM Setup Inicial - AndroiCall Project
REM Windows Batch Script para Configuración Automática
REM ===================================================

setlocal enabledelayedexpansion

echo.
echo ===============================================
echo  SETUP ANDROICALL - Android Emulator + Audio
echo ===============================================
echo.

REM Variables de rutas
set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk
set JAVA_HOME=C:\Program Files\Microsoft\jdk-17.0.17.10-hotspot

REM Verificar Java
echo [1] Verificando Java...
if exist "%JAVA_HOME%\bin\java.exe" (
    echo [OK] Java encontrado en: %JAVA_HOME%
    set PATH=%JAVA_HOME%\bin;%PATH%
) else (
    echo [ERROR] Java no encontrado. Instala OpenJDK 17.
    exit /b 1
)

REM Verificar Android SDK
echo.
echo [2] Verificando Android SDK...
if exist "%ANDROID_SDK%" (
    echo [OK] Android SDK encontrado en: %ANDROID_SDK%
) else (
    echo [ADVERTENCIA] Android SDK no encontrado en ruta por defecto.
    echo Ejecuta Android Studio primero para inicializar el SDK.
    echo Presiona una tecla...
    pause
)

REM Crear carpetas del proyecto
echo.
echo [3] Creando estructura de carpetas...
if not exist "%CD%\scripts" mkdir "%CD%\scripts"
if not exist "%CD%\android" mkdir "%CD%\android"
if not exist "%CD%\audio" mkdir "%CD%\audio"
if not exist "%CD%\logs" mkdir "%CD%\logs"
echo [OK] Carpetas creadas

REM Mostrar estado
echo.
echo ===============================================
echo  RESUMEN DE INSTALACION
echo ===============================================
echo Java:        %JAVA_HOME%
echo Android SDK: %ANDROID_SDK%
echo Proyecto:    %CD%
echo.
echo [PROXIMO PASO]
echo 1. Abre Android Studio
echo 2. Ve a Device Manager (Tools > Device Manager)
echo 3. Crea un nuevo AVD (API 33+ recomendado)
echo 4. Inicia el emulador
echo 5. Ejecuta: setup_emulator.bat
echo.
pause
