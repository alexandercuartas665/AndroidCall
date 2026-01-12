@echo off
REM ===================================================
REM Verificar Conexion ADB con Emulador
REM ===================================================

setlocal enabledelayedexpansion

echo.
echo ===============================================
echo  VERIFICAR CONEXION ADB
echo ===============================================
echo.

set ANDROID_SDK=%LOCALAPPDATA%\Android\Sdk
set PATH=%ANDROID_SDK%\platform-tools;%PATH%

REM Verificar que adb.exe existe
if not exist "%ANDROID_SDK%\platform-tools\adb.exe" (
    echo [ERROR] adb.exe no encontrado
    echo Ruta esperada: %ANDROID_SDK%\platform-tools\adb.exe
    pause
    exit /b 1
)

echo [1] ADB encontrado. Listando dispositivos conectados...
echo.

"%ANDROID_SDK%\platform-tools\adb.exe" devices

echo.
echo [2] Verificando si el emulador responde...
"%ANDROID_SDK%\platform-tools\adb.exe" shell "echo 'Conexion OK'"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [OK] Conexion ADB establecida correctamente!
    echo.
) else (
    echo.
    echo [ADVERTENCIA] No se pudo conectar con el emulador
    echo Asegúrate de que:
    echo   1. El emulador está completamente iniciado
    echo   2. El emulador aparece en "adb devices"
    echo.
)

echo [3] Informacion del dispositivo:
echo.
"%ANDROID_SDK%\platform-tools\adb.exe" shell "getprop ro.build.version.release"
"%ANDROID_SDK%\platform-tools\adb.exe" shell "getprop ro.product.model"

echo.
echo ===============================================
echo  [PROXIMO PASO]
echo ===============================================
echo Ejecuta: test_audio_setup.bat
echo.
pause
