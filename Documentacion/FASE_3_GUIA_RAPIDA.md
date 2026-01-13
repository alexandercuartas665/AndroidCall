# 🚀 FASE 3 - GUÍA RÁPIDA DE INICIO

**Estado:** 🟡 Lista para comenzar  
**Fecha:** 12 Enero 2026  
**Tiempo Estimado:** 2-3 horas  

---

## 📋 CHECKLIST RÁPIDO

- [ ] Android Studio 2025 instalado
- [ ] Android SDK configurado
- [ ] Emulador API 16+ disponible
- [ ] Git actualizado
- [ ] Proyecto Android creado

---

## 🎯 RESUMEN DE FASE 3

**Objetivo:**
Crear app Android nativa que detecte llamadas automáticamente y las grabe.

**Tecnología:**
- Java 8+
- Android 4.1+ (API 16+)
- MediaRecorder para grabación
- BroadcastReceiver para detección de llamadas

**Resultado Final:**
APK instalable que graba automáticamente todas las llamadas

---

## ⚡ PASO 1: CREAR PROYECTO EN ANDROID STUDIO (5 min)

### Opción A: Automático

```powershell
.\FASE_3_CREAR_PROYECTO.bat
# Se abrirá con instrucciones paso a paso
```

### Opción B: Manual

1. Abre **Android Studio 2025**
2. Selecciona: **File → New → New Project**
3. Configura:
   ```
   Nombre: AndroiCallApp
   Paquete: com.androicall.recorder
   Ubicación: c:\Desarrollo\AndroiCallApp
   Lenguaje: Java
   Min API: 16 (Android 4.1)
   ```
4. Click **Create Project**
5. Espera a que termine la compilación

**Verificación:**
```powershell
ls c:\Desarrollo\AndroiCallApp\
# Debe mostrar: app, gradle, build.gradle, settings.gradle, etc.
```

---

## 🔨 PASO 2: GENERAR CÓDIGO JAVA (5 min)

Una vez que Android Studio está listo:

```powershell
cd c:\Desarrollo\AndroiCall
python FASE_3_CREAR_ARCHIVOS.py
```

**Resultado:**
```
[✓] Creado: CallRecorder.java
[✓] Creado: CallReceiver.java
[✓] Creado: MainActivity.java
[✓] Creado: FileManager.java
[✓] Creado: activity_main.xml
```

---

## 📝 PASO 3: ACTUALIZAR AndroidManifest.xml (5 min)

Abre: `c:\Desarrollo\AndroiCallApp\app\src\main\AndroidManifest.xml`

**Agrega antes de `</manifest>`:**

```xml
<!-- Permisos requeridos -->
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
<uses-permission android:name="android.permission.READ_CALL_LOG" />
<uses-permission android:name="android.permission.RECORD_AUDIO" />
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.PROCESS_OUTGOING_CALLS" />

<!-- En <application> -->
<receiver android:name=".CallReceiver"
    android:exported="false">
    <intent-filter>
        <action android:name="android.intent.action.PHONE_STATE" />
        <action android:name="android.intent.action.NEW_OUTGOING_CALL" />
    </intent-filter>
</receiver>
```

---

## 🔧 PASO 4: CONFIGURAR build.gradle (2 min)

Abre: `c:\Desarrollo\AndroiCallApp\app\build.gradle`

**Verifica que tenga:**
```gradle
android {
    compileSdk 33
    defaultConfig {
        minSdk 16
        targetSdk 33
    }
}

dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
}
```

---

## ▶️ PASO 5: COMPILAR Y EJECUTAR (10 min)

**En Android Studio:**

1. **Build → Make Project**
   - Espera a que compile sin errores

2. **Run → Run 'app'**
   - Selecciona el emulador
   - Instala la app

3. **Verificar:**
   - La app debe abrir en el emulador
   - Mostrar "Grabaciones: 0"
   - Botón "Actualizar" funcional

---

## 🧪 PASO 6: PRUEBA MANUAL (10 min)

### Prueba 1: Detección de llamada

```bash
# En PowerShell:
adb shell am start -a android.intent.action.DIAL -d tel:5551234567
```

La app debe detectar automáticamente la llamada.

### Prueba 2: Grabación

1. Simula una llamada con `call_simulator.py`
2. Abre la app CallRecorder en emulador
3. Click en "Actualizar"
4. Debe aparecer un archivo de grabación

### Prueba 3: Verificar archivo

```bash
adb shell ls /sdcard/AndroiCall/Recordings/
# Debe mostrar: 5551234567_20260112_143000.m4a
```

---

## 📦 PASO 7: GENERAR APK (5 min)

**En Android Studio:**

1. **Build → Build Bundle(s) / APK(s) → Build APK(s)**
2. Espera a que termine
3. APK estará en:
   ```
   c:\Desarrollo\AndroiCallApp\app\build\outputs\apk\debug\
   ```

**Instalar en emulador:**
```bash
adb install c:\Desarrollo\AndroiCallApp\app\build\outputs\apk\debug\app-debug.apk
```

---

## 📊 ESTRUCTURA DE CARPETAS

```
c:\Desarrollo\
├── AndroiCall/              (Simulador Python - Fase 1 + 2)
│   ├── call_simulator.py
│   ├── audio_recorder.py
│   ├── test_*.py
│   └── ... (documentación)
│
└── AndroiCallApp/           (App Android - Fase 3)
    ├── app/
    │   └── src/main/
    │       ├── java/com/androicall/recorder/
    │       │   ├── MainActivity.java
    │       │   ├── CallRecorder.java
    │       │   ├── CallReceiver.java
    │       │   └── utils/FileManager.java
    │       ├── res/layout/
    │       │   └── activity_main.xml
    │       └── AndroidManifest.xml
    ├── build.gradle
    ├── settings.gradle
    └── gradle/
```

---

## 🎯 FLUJO COMPLETO

```
1. Fase 2: Simulador con grabación screenrecord ✅ COMPLETADA
   ├─ call_simulator.py
   ├─ audio_recorder.py
   └─ Tests 8/8 pasando

2. Fase 3: App Android nativa (EN PROGRESO)
   ├─ CallRecorder.java (MediaRecorder)
   ├─ CallReceiver.java (Detección)
   ├─ MainActivity.java (UI)
   └─ APK instalable

3. Integración: Simulador + App
   ├─ Llamada desde simulador
   ├─ App graba automáticamente
   └─ Archivo almacenado en /sdcard/
```

---

## ✅ CHECKLIST DE FINALIZACIÓN

**Fase 3:**
- [ ] Proyecto Android creado
- [ ] Código Java generado
- [ ] AndroidManifest.xml actualizado
- [ ] build.gradle configurado
- [ ] Compila sin errores
- [ ] App abre en emulador
- [ ] Prueba de grabación exitosa
- [ ] APK generado
- [ ] Documentación completa

---

## 🔗 REFERENCIAS

### Documentación oficial
- [Android Telephony](https://developer.android.com/reference/android/telephony/package-summary)
- [MediaRecorder](https://developer.android.com/reference/android/media/MediaRecorder)
- [BroadcastReceiver](https://developer.android.com/reference/android/content/BroadcastReceiver)

### Archivos de Fase 3
- `FASE_3_PLAN_TRABAJO.md` - Plan detallado
- `FASE_3_CREAR_PROYECTO.bat` - Script de setup
- `FASE_3_CREAR_ARCHIVOS.py` - Generador de código

---

## 💡 TIPS

1. **Si no compila:**
   - Limpia: Build → Clean Project
   - Invalida cache: File → Invalidate Caches → Restart

2. **Si no detecta llamadas:**
   - Verifica permisos en AndroidManifest.xml
   - Reinicia el emulador: adb reboot

3. **Si no graba audio:**
   - Verifica que `/sdcard/AndroiCall/Recordings/` exista
   - Verifica permisos RECORD_AUDIO

---

## 🚀 PRÓXIMO PASO

Ejecuta esta secuencia:

```powershell
# 1. Crear proyecto
.\FASE_3_CREAR_PROYECTO.bat

# 2. Generar código (cuando Android Studio esté listo)
python FASE_3_CREAR_ARCHIVOS.py

# 3. Abrir Android Studio
Start-Process "C:\Program Files\Android\Android Studio\bin\studio64.exe"

# 4. Compilar y ejecutar
# (En Android Studio)
```

---

## ⏱️ TIMELINE

```
Paso 1: Crear proyecto................ 5 min
Paso 2: Generar código................ 5 min
Paso 3: AndroidManifest............... 5 min
Paso 4: build.gradle.................. 2 min
Paso 5: Compilar y ejecutar........... 10 min
Paso 6: Prueba manual................. 10 min
Paso 7: Generar APK................... 5 min

TOTAL: 42 minutos
```

---

**¡Listos para Fase 3!** 🎉

