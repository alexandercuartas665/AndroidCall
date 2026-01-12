@echo off
REM Script para crear proyecto Android Studio para Fase 3
REM CallRecorder - Aplicación Android nativa

cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║          CREAR PROYECTO ANDROID STUDIO - FASE 3            ║
echo ║               CallRecorder - App Nativa                     ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

echo [INSTRUCCIONES]
echo.
echo 1. Abre Android Studio
echo.
echo 2. Selecciona: File → New → New Project
echo.
echo 3. Configuración del Proyecto:
echo    - Nombre del proyecto: AndroiCallApp
echo    - Paquete: com.androicall.recorder
echo    - Locación: c:\Desarrollo\AndroiCallApp
echo    - Lenguaje: Java
echo    - Minimum API level: 16 (Android 4.1)
echo.
echo 4. Finaliza la creación
echo.
echo 5. En Android Studio:
echo    - Ve a: File → Sync Now
echo    - Espera a que compile
echo    - Listo para comenzar
echo.
echo [ARCHIVOS QUE CREAREMOS]
echo.
echo src/main/java/com/androicall/recorder/
echo   ├── MainActivity.java
echo   ├── CallRecorder.java
echo   ├── CallReceiver.java
echo   └── utils/FileManager.java
echo.
echo src/main/res/layout/
echo   └── activity_main.xml
echo.
echo src/main/AndroidManifest.xml (actualizar)
echo.
echo [DEPENDENCIAS]
echo.
echo En app/build.gradle:
echo   - androidx.appcompat:appcompat:1.6.0
echo   - androidx.constraintlayout:constraintlayout:2.1.4
echo.
echo [PRÓXIMO PASO]
echo.
echo Cuando Android Studio esté listo, ejecuta:
echo   python FASE_3_CREAR_ARCHIVOS.py
echo.
echo Presiona cualquier tecla para continuar...
pause > nul

echo.
echo ¡Abre Android Studio ahora!
echo https://developer.android.com/studio
echo.
