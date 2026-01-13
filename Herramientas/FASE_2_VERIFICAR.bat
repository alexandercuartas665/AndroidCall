@echo off
REM FASE 2 - SCRIPT DE VERIFICACIÓN
REM Verifica que todos los requisitos están listos para comenzar Fase 2

setlocal enabledelayedexpansion

cls
echo.
echo ============================================================
echo   FASE 2 - VERIFICACION DE REQUISITOS
echo ============================================================
echo.

REM Colores (usa PowerShell para esto)
color 0A

echo [CHECK 1] Verificando ADB...
adb version >nul 2>&1
if %errorlevel% equ 0 (
    echo   [OK] ADB encontrado
) else (
    echo   [ERROR] ADB no encontrado
    goto error
)

echo.
echo [CHECK 2] Verificando emulador...
for /f "tokens=1" %%A in ('adb devices ^| findstr device ^| findstr -v "List"') do (
    set DEVICE=%%A
)

if defined DEVICE (
    echo   [OK] Emulador detectado: !DEVICE!
) else (
    echo   [ERROR] Emulador no detectado
    echo   Solución: Iniciar emulador desde Android Studio
    goto error
)

echo.
echo [CHECK 3] Verificando API Level...
for /f "tokens=*" %%A in ('adb shell getprop ro.build.version.sdk') do (
    set API=%%A
)

echo   API Level detectado: !API!
if !API! geq 16 (
    echo   [OK] API Level compatible (>= 16)
) else (
    echo   [ERROR] API Level muy bajo
    goto error
)

echo.
echo [CHECK 4] Verificando Git...
git --version >nul 2>&1
if %errorlevel% equ 0 (
    echo   [OK] Git encontrado
) else (
    echo   [ERROR] Git no encontrado
)

echo.
echo [CHECK 5] Verificando rama actual...
for /f "tokens=*" %%A in ('git branch --show-current') do (
    set BRANCH=%%A
)

echo   Rama actual: !BRANCH!
if "!BRANCH!"=="develop" (
    echo   [OK] En rama develop
) else if "!BRANCH!"=="master" (
    echo   [AVISO] En rama master - Cambiar a develop
    echo   Ejecutar: git checkout develop
) else (
    echo   [ERROR] En rama desconocida
)

echo.
echo [CHECK 6] Verificando directorio de trabajo...
if not exist magisk-setup (
    echo   [CREAR] Creando directorio magisk-setup...
    mkdir magisk-setup
    echo   [OK] Directorio creado
) else (
    echo   [OK] Directorio magisk-setup existe
)

echo.
echo ============================================================
echo   RESUMEN
echo ============================================================
echo.
echo [OK] Requisitos básicos cumplidos
echo.
echo Próximos pasos:
echo   1. Leer: FASE_2_GUIA_RAPIDA.md
echo   2. Descargar: Magisk APK desde GitHub
echo   3. Ejecutar: adb install Magisk-v[version].apk
echo   4. Continuar con pasos en la guía
echo.
echo ============================================================
echo.

pause
goto end

:error
echo.
echo [ERROR] Requisitos no cumplidos
echo Revisa los errores anteriores
echo.
pause
exit /b 1

:end
