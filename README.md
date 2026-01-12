# 🎙️ AndroiCall - Android Emulator Call & Audio Capture

**Proyecto para simular llamadas en Android emulado y capturar audio**

## ✅ Estado Actual

- ✅ **Java 17 (OpenJDK)** - Instalado
- ✅ **Android Studio 2025.2.2.8** - Instalado
- ✅ **Android Emulator** - Corriendo (API 16)
- ✅ **ADB (Android Debug Bridge)** - Funcionando
- ✅ **Simulador de Llamadas** - Operativo (v2.1)
  - Simular llamada entrante ✅
  - Aceptar llamada ✅
  - Colgar llamada entrante ✅
  - Simular llamada saliente ✅
  - Colgar llamada saliente ✅
- ✅ **Audio Manager** - Preparado para captura

## 📁 Estructura del Proyecto

```
c:\Desarrollo\AndroiCall\
├── SETUP_WINDOWS.bat          # Setup inicial (ya ejecutado)
├── call_simulator.py          # Simulador de llamadas (MAIN)
├── audio_manager.py           # Gestor de audio
├── README.md                  # Este archivo
├── scripts/
│   ├── setup_emulator.bat
│   ├── start_emulator.bat
│   ├── verify_adb.bat
│   └── test_audio_setup.bat
├── audio/                     # Carpeta para archivos de audio
└── logs/                      # Carpeta para logs
```

## 🚀 Uso - Flujo Actual

### 1. Iniciar Emulador (si no está corriendo)

**Opción A: Desde Android Studio (GUI)**
- Abre Android Studio
- Device Manager (esquina arriba derecha)
- Click Play button (▶) en tu AVD

**Opción B: Desde Terminal**
```powershell
cd c:\Desarrollo\AndroiCall\scripts
cmd /c start_emulator.bat
```

### 2. Simular Llamadas (OPERATIVO ✅ v2.1)

```powershell
cd c:\Desarrollo\AndroiCall
python call_simulator.py
```

**Menu interactivo (6 opciones):**
1. **Simular llamada ENTRANTE** → Ingresa número → Recibe llamada en emulador
2. **Aceptar llamada** → Contesta la llamada activa
3. **Colgar llamada** → Termina la llamada (entrante o saliente)
4. **Simular llamada SALIENTE** → Ingresa número → Marca desde emulador
5. **Listar llamadas** → Ver estado de llamadas activas
6. **Salir** → Cierra el programa

**Ejemplo automático - Llamada Entrante:**
```powershell
@"
1
3217626882
2
3
6
"@ | python call_simulator.py
```

**Ejemplo automático - Llamada Saliente:**
```powershell
@"
4
5551234567
3
6
"@ | python call_simulator.py
```

Resultado esperado:
```
[OK] Conectado a emulador en localhost:5554
[Llamada Entrante/Saliente] Iniciando llamada...
[OK] Llamada saliente iniciada
[Colgar] Terminando llamada...
[OK] Llamada colgada exitosamente
[INFO] Saliendo...
```

[2] Aceptando llamada...
Respuesta: OK

[3] Colgando llamada...
Respuesta: OK
```

### 3. Gestionar Audio

```powershell
cd c:\Desarrollo\AndroiCall
python audio_manager.py
```

**Menu:**
1. Listar archivos de audio en emulador
2. Descargar archivo de audio
3. Subir archivo de audio
4. Reproducir audio localmente

**Nota:** La carpeta para audio es: `c:\Desarrollo\AndroiCall\audio\`

## 🔧 Próximos Pasos (ROADMAP)

### Fase 2: Captura de Audio Real
- [ ] Instalar módulo Magisk para captura de audio
- [ ] Configurar BCR (BlackHole Call Recorder) o SKVALEX
- [ ] Grabación automática durante simulación de llamadas
- [ ] Descarga de archivos WAV

### Fase 3: Procesamiento de Audio
- [ ] Implementar transcripción con Whisper
- [ ] Integración con API de IA
- [ ] Análisis de audio en tiempo real

### Fase 4: Automatización
- [ ] Script de flujo completo (llamada → captura → procesamiento)
- [ ] Configuración avanzada de parámetros
- [ ] Logs y reporte de resultados

## 📋 Verificaciones Rápidas

**¿Emulador conectado?**
```powershell
$ANDROID_SDK = "$env:LOCALAPPDATA\Android\Sdk"
& "$ANDROID_SDK\platform-tools\adb.exe" devices
```

Debe mostrar:
```
List of devices attached
emulator-5554   device
```

**¿Carpeta de audio creada?**
```powershell
$ANDROID_SDK = "$env:LOCALAPPDATA\Android\Sdk"
& "$ANDROID_SDK\platform-tools\adb.exe" shell "ls -la /sdcard/Calls"
```

**¿Versión de Android?**
```powershell
$ANDROID_SDK = "$env:LOCALAPPDATA\Android\Sdk"
& "$ANDROID_SDK\platform-tools\adb.exe" shell "getprop ro.build.version.release"
```

## 🔐 Autenticación Emulador

El emulador requiere token de autenticación ubicado en:
```
C:\Users\<usuario>\.emulator_console_auth_token
```

El script `call_simulator.py` lo usa automáticamente.

## 🛠️ Variables de Entorno (Referencia)

```
ANDROID_SDK: C:\Users\acuartas\AppData\Local\Android\Sdk
JAVA_HOME: C:\Program Files\Microsoft\jdk-17.0.17.10-hotspot
ADB: C:\Users\acuartas\AppData\Local\Android\Sdk\platform-tools\adb.exe
```

## 📞 Comandos Telnet (Referencia Avanzada)

Si deseas usar telnet directamente:

```powershell
telnet localhost 5554
# (Pega el token cuando se pida autenticación)
# auth <token>

# Simular llamada
gsm call 5551234567

# Aceptar
gsm accept 5551234567

# Colgar
gsm cancel 5551234567

# Listar
gsm list

# Salir
quit
```

## ✨ Notas

- Las llamadas simuladas **NO son reales GSM** (sin SIM/red)
- El audio es **virtual** (emulado, no capturado de la línea)
- **Ideal para desarrollo/debug** sin riesgo de bloquear teléfono real
- El emulador tarda **2-3 min** en iniciar completamente

## 📚 Documentación de Referencia

- [Android Emulator Telnet](https://stackoverflow.com/questions/27638462)
- [Magisk AVD Root](https://www.youtube.com/watch?v=DwjpoWK7pEQ)
- [BCR Call Recorder](https://github.com/Magisk-Modules-Repo/callrecorder-skvalex)

---

**Estado Final:** ✅ Llamadas simuladas operativas. Próximo: Captura real de audio.
