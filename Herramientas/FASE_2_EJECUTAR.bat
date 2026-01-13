@echo off
REM ==================================================================
REM FASE 2 - SCRIPT DE EJECUCIÓN DEL PLAN
REM ==================================================================

setlocal enabledelayedexpansion
cls

echo.
echo ==================================================================
echo                FASE 2 - MAGISK + AUDIO RECORDING
echo                  EJECUTANDO PLAN PASO A PASO
echo ==================================================================
echo.

REM PASO 1: Verificación
echo [PASO 1] VERIFICANDO REQUISITOS...
echo.

echo  Verificando ADB...
adb devices | find "emulator-5554" >nul
if errorlevel 1 (
    echo   [ERROR] Emulador no conectado
    goto error
) else (
    echo   [OK] Emulador conectado
)

echo.
echo  Obteniendo información del emulador...
for /f "tokens=*" %%A in ('adb shell getprop ro.build.version.release') do set ANDROID_VERSION=%%A
for /f "tokens=*" %%A in ('adb shell getprop ro.build.version.sdk') do set API_LEVEL=%%A

echo   Android Version: !ANDROID_VERSION!
echo   API Level: !API_LEVEL!

if !API_LEVEL! LSS 16 (
    echo   [ERROR] API Level debe ser >= 16
    goto error
)

echo.
echo [PASO 2] CREAR DIRECTORIO DE TRABAJO...
if not exist magisk-setup (
    mkdir magisk-setup
    echo   [OK] Directorio creado: magisk-setup
) else (
    echo   [OK] Directorio ya existe: magisk-setup
)

echo.
echo ==================================================================
echo                PRÓXIMO PASO: DESCARGAR MAGISK APK
echo ==================================================================
echo.
echo INSTRUCCIONES:
echo.
echo 1. Abre tu navegador (puedes usar este link):
echo    https://github.com/topjohnwu/Magisk/releases
echo.
echo 2. Descarga la versión más reciente (ej: Magisk-v27.0.apk)
echo.
echo 3. Guarda el APK en esta carpeta:
echo    c:\Desarrollo\AndroiCall\magisk-setup\
echo.
echo 4. Una vez descargado, vuelve aquí y presiona Enter
echo.

pause

REM PASO 3: Verificar APK
echo.
echo [PASO 3] VERIFICANDO MAGISK APK...
echo.

if exist magisk-setup\Magisk*.apk (
    echo   [OK] APK de Magisk encontrado
    
    for %%F in (magisk-setup\Magisk*.apk) do (
        echo   Archivo: %%~nxF
        set MAGISK_APK=%%F
    )
) else (
    echo   [ERROR] APK de Magisk no encontrado en magisk-setup\
    echo   Asegúrate de descargarlo e intentar de nuevo
    goto error
)

echo.
echo ==================================================================
echo                 INSTALAR MAGISK EN EMULADOR
echo ==================================================================
echo.
echo Ejecutando: adb install -r %MAGISK_APK%
echo.

adb install -r "%MAGISK_APK%"

if errorlevel 1 (
    echo   [ERROR] Falló la instalación
    goto error
)

echo.
echo   [OK] Magisk instalado correctamente
echo.

echo ==================================================================
echo                    PRÓXIMOS PASOS (MANUAL)
echo ==================================================================
echo.
echo 1. Abre la app Magisk en el emulador
echo.
echo 2. Haz click en "Install" para instalar Magisk
echo.
echo 3. El emulador se reiniciará automáticamente
echo.
echo 4. Cuando reinicie, verifica que Magisk funciona:
echo.
echo    adb shell su -v
echo.
echo    Debería mostrar: Magisk v[versión]
echo.
echo 5. Cuando esté listo, presiona Enter para continuar
echo.

pause

REM PASO 4: Verificar Magisk
echo.
echo [PASO 4] VERIFICANDO MAGISK...
echo.

adb shell su -v | find "Magisk" >nul
if errorlevel 1 (
    echo   [ERROR] Magisk no funciona correctamente
    echo   Revisa que se instaló correctamente
    goto error
)

echo   [OK] Magisk funcionando

echo.
echo ==================================================================
echo               ✅ ETAPA BÁSICA COMPLETADA
echo ==================================================================
echo.
echo Magisk está instalado y funcionando.
echo.
echo Para continuar con la Fase 2:
echo 1. Instalar módulo de audio
echo 2. Integrar grabación en código
echo 3. Ejecutar tests
echo.
echo Ver: FASE_2_GUIA_RAPIDA.md para más detalles
echo.

pause
goto end

:error
echo.
echo [ERROR] Algo salió mal
echo Revisa los mensajes anteriores
echo.
pause
exit /b 1

:end
