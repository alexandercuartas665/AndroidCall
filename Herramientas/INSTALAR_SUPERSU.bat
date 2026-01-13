@echo off
REM Script para instalar SuperSU en emulador Android API 16
REM SuperSU v2.82 es la versión compatible

echo.
echo ====================================
echo   INSTALADOR SUPERSU para API 16
echo ====================================
echo.

echo [INFO] SuperSU es necesario para tener acceso root
echo [INFO] Es compatible con Android API 16+
echo.

REM Buscar SuperSU.apk en el directorio
if exist "magisk-setup\SuperSU.apk" (
    echo [OK] SuperSU.apk encontrado
    echo.
    echo [INSTALANDO] Iniciando instalación...
    adb install -r "magisk-setup\SuperSU.apk"
    echo.
    echo [INFO] Esperando instalación...
    timeout /t 3
    echo.
    echo [REINICIANDO] Rebooteando emulador...
    adb reboot
    echo.
    echo [INFO] Esperando reboot (30 segundos)...
    timeout /t 30
    echo.
    echo [VERIFICANDO] Comprobando acceso root...
    adb shell su -c "whoami"
    echo.
    echo [COMPLETADO] SuperSU instalado
) else (
    echo [ERROR] No se encontró SuperSU.apk
    echo.
    echo [INSTRUCCIONES]
    echo.
    echo 1. Descargar SuperSU v2.82 desde:
    echo    https://github.com/phhusson/Superuser/releases
    echo.
    echo 2. Descargar: SuperSU-v2.82.zip
    echo.
    echo 3. Extraer el ZIP
    echo.
    echo 4. Copiar SuperSU.apk a:
    echo    c:\Desarrollo\AndroiCall\magisk-setup\
    echo.
    echo 5. Ejecutar este script nuevamente
    echo.
    pause
)

echo.
echo ====================================
echo   FIN DE INSTALACIÓN
echo ====================================
pause
