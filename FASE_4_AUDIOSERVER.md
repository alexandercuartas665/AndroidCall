# Fase 4: AudioServer + Automatización Bidireccional

## Visión General

Convertir la aplicación Android en un **servidor de audio** que permite:
- ✅ **Captura de audio bidireccional** desde PC
- ✅ **Automatización de pruebas** de grabación
- ✅ **Reproducción de audio pregrabado** para simular llamadas
- ✅ **Comunicación TCP/JSON/PCM** eficiente
- ✅ **Puerto configurable** para flexibilidad

## Arquitectura

```
┌─────────────────────────────────────────┐
│  PC (Linux/Windows/macOS)               │
│                                         │
│  Python Client                          │
│  ├─ call_simulator.py                   │
│  ├─ audio_generator.py                  │
│  └─ automate_fase4.py                   │
│                                         │
│  Conecta via TCP:5555                   │
└──────────────┬──────────────────────────┘
               │ 
               ├─ JSON Commands
               ├─ PCM Audio Data (44100Hz 16-bit)
               └─ Status Queries
               │
┌──────────────▼──────────────────────────┐
│  Android Device/Emulator                │
│                                         │
│  AudioServer.java                       │
│  ├─ ServerSocket (port 5555)            │
│  ├─ Grabación de audio (CallRecorder)   │
│  ├─ Reproducción (AudioTrack)           │
│  ├─ Streaming bidireccional             │
│  └─ Autenticación (token)               │
│                                         │
│  Integrado en MainActivity              │
└─────────────────────────────────────────┘
```

## Componentes

### 1. Android Server (`AudioServer.java`)

**Responsabilidades:**
- Escuchar conexiones TCP en puerto 5555
- Parsear comandos JSON
- Grabar audio de llamadas
- Reproducir audio enviado desde PC
- Transmitir audio en tiempo real

**Comandos soportados:**
```
START_RECORDING:duration_seconds:output_format
  → Inicia grabación de llamada
  
STOP_RECORDING
  → Detiene grabación, retorna ruta del archivo
  
PLAY_AUDIO:audio_type
  → Reproduce audio pregrabado (ringtone/dial/voice)
  
STREAM_AUDIO:duration_ms
  → Recibe stream de audio desde PC para reproducción
  
GET_STATUS
  → Retorna estado actual del servidor
  
STOP
  → Detiene el servidor
```

**Puertos:**
- Default: 5555
- Configurable en tiempo de ejecución
- Token de autenticación: "androicall_token"

### 2. Python Client (`call_simulator.py`)

**Métodos principales:**
```python
connect()                    # Conecta al servidor
disconnect()               # Desconecta
start_recording(...)       # Inicia grabación remota
stop_recording()           # Detiene grabación, descarga archivo
play_audio(type)           # Reproduce audio pregrabado
stream_audio_file(path)    # Envía audio para reproducción
get_status()               # Obtiene estado del servidor
```

**Uso:**
```bash
# Modo interactivo
python call_simulator.py 192.168.1.100 5555

# Simular llamada automatizada (10 segundos)
python call_simulator.py 192.168.1.100 5555 10

# Comandos en modo interactivo:
#   play ringtone    - Reproducir ringtone
#   record 5         - Grabar 5 segundos
#   status           - Ver estado
#   simulate 10      - Simular llamada
#   exit             - Salir
```

### 3. Audio Generator (`audio_generator.py`)

Genera archivos de audio pregrabado:

**Dial Tone**
- Frecuencias: 350 Hz + 440 Hz
- Tipo: Tono continuo
- Uso: Simular tono de marcado

**Ringtone**
- Frecuencias: 800 Hz + 1200 Hz
- Modulación: Encendido/apagado cada 500ms
- Tipo: Pulsado
- Uso: Simular timbre de teléfono

**Voice Sample**
- Múltiples armónicos (150-750 Hz)
- Envolvente modulada
- Tipo: Simulación de voz
- Uso: Simular diálogo durante llamada

**Formato:**
- Sample rate: 44100 Hz
- Profundidad: 16-bit PCM
- Canales: Mono
- Archivos: `.pcm` (raw) y `.wav` (con header)

### 4. Automatización (`automate_fase4.py`)

**Pasos:**
1. ✓ Generar archivos de audio pregrabado
2. ✓ Copiar al dispositivo Android
3. ✓ Compilar APK con AudioServer integrado
4. ✓ Instalar APK en emulador/dispositivo
5. ✓ Lanzar aplicación
6. ✓ Ejecutar pruebas automatizadas
7. ✓ Generar reporte final

## Flujo de Ejemplo: Simular Llamada

```
PC                              Android Server
│                               │
├─ Conecta a puerto 5555 ────>  │ Acepta conexión
├─ Envía token ─────────────>   │ Valida token
├─ Recibe confirmación <────    │ Envía OK
│                               │
├─ Envía: PLAY_AUDIO:ringtone ─>│ Reproduce ringtone (3s)
│                               │
├─ Envía: START_RECORDING:10:MP4─>│ Inicia grabación
├─ Recibe: recording_id <─      │
│                               │
├─ Envía: STREAM_AUDIO:10000 ─> │ Prepara para recibir
├─ Envía PCM data ────────────> │ Reproduce audio (voz)
│                               │
│ [Espera 10 segundos]          │ [Graba durante 10s]
│                               │
├─ Envía: STOP_RECORDING ─────> │ Detiene grabación
├─ Recibe: /path/file:size <─   │ Retorna archivo grabado
│                               │
├─ Descarga archivo ──────────> │
│                               │
└─ Desconecta ────────────────> │ Cierra conexión
```

## Integración con MainActivity

**Modificación necesaria en `MainActivity.java`:**

```java
@Override
public void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    
    // ... código existente ...
    
    // Iniciar AudioServer en background
    audioServer = new AudioServer(this, 5555, "androicall_token");
    audioServer.start();
    
    // Mostrar puerto en UI
    statusTextView.setText("Servidor escuchando en puerto 5555");
}

@Override
public void onDestroy() {
    super.onDestroy();
    if (audioServer != null) {
        audioServer.stop();
    }
}
```

## Instalación y Uso

### 1. Generar Audio
```bash
cd C:\Desarrollo\AndroiCall
python audio_generator.py
```

### 2. Automatizar Construcción
```bash
python automate_fase4.py
```

### 3. Uso Manual (Si es necesario)

**Emulador:**
```bash
# Verificar emulador está corriendo
adb devices

# Puerto forward (opcional, si está en otra máquina)
adb forward tcp:5555 tcp:5555

# Ejecutar cliente
python call_simulator.py localhost 5555
```

**Dispositivo físico:**
```bash
# Obtener IP del dispositivo
adb shell ip addr show wlan0

# Ejecutar cliente
python call_simulator.py 192.168.x.x 5555
```

## Archivos Generados

```
C:\Desarrollo\AndroiCall\
├─ call_simulator.py          # Cliente Python
├─ audio_generator.py         # Generador de audio
├─ automate_fase4.py          # Automatización
│
audio_samples/
├─ dial_tone_44100.pcm
├─ dial_tone_44100.wav
├─ ringtone_44100.pcm
├─ ringtone_44100.wav
├─ voice_sample_44100.pcm
└─ voice_sample_44100.wav

C:\Desarrollo\AndroiCallApp\app\src\main\
├─ java/com/androicall/recorder/
│  └─ AudioServer.java        # Servidor
├─ proto/
│  └─ audio_server.proto      # Protocol Buffers (referencia)
```

## Seguridad

### Token Authentication
- Token por defecto: `androicall_token`
- Se valida en primera conexión
- Puede modificarse en `AudioServer` constructor

### Limitaciones Actuales
- Token en texto plano (desarrollo)
- Sin encriptación SSL/TLS
- Sin rate limiting

### Mejoras Futuras
- Certificados SSL/TLS
- OAuth 2.0
- Encriptación AES-256
- Rate limiting

## Troubleshooting

### "Connection refused"
```bash
# Verificar que emulador está corriendo
adb devices

# Verificar puerto forward
adb forward tcp:5555 tcp:5555

# Verificar que MainActvity inicia AudioServer
adb logcat | grep AudioServer
```

### "Invalid token"
- Revisar token en `call_simulator.py`
- Debe coincidir con `AudioServer` constructor

### "Audio files not found"
```bash
# Generar archivos
python audio_generator.py

# Copiar manualmente al dispositivo
adb push C:\Desarrollo\AndroiCall\audio_samples\* /data/data/com.androicall.recorder/files/
```

### Problemas de Audio
- Verificar sample rate: 44100 Hz
- Verificar profundidad: 16-bit
- Verificar canales: Mono
- Verificar permisos: RECORD_AUDIO, WRITE_EXTERNAL_STORAGE

## Performance

**Latencia de red:**
- Típico: 50-100 ms
- Máximo: 200 ms (aceptable)

**Consumo de ancho de banda:**
- Audio 44100Hz 16-bit mono: ~172 KB/s por dirección
- Total (bidireccional): ~344 KB/s

**Requisitos mínimos:**
- Android 5.0+ (API 21)
- Red local (WiFi o USB debug)
- Python 3.7+

## Próximos Pasos

1. **Integración Frontend**
   - UI para monitoreo de audio
   - Visualizador de forma de onda
   - Indicador de nivel de volumen

2. **Base de Datos**
   - Almacenar grabaciones localmente
   - Índice de llamadas
   - Metadatos (timestamp, duración, etc.)

3. **API REST**
   - Control remoto desde web
   - Dashboard de monitoreo
   - Exportación de reportes

4. **Escalabilidad**
   - Soporte multi-cliente
   - Cola de grabaciones
   - Compresión de audio (MP3, AAC)

## Referencias

- [Android AudioRecord](https://developer.android.com/reference/android/media/AudioRecord)
- [Android AudioTrack](https://developer.android.com/reference/android/media/AudioTrack)
- [Python Socket Programming](https://docs.python.org/3/library/socket.html)
- [Protocol Buffers](https://developers.google.com/protocol-buffers)

---

**Autor:** Development Team  
**Fecha:** 2026-01-13  
**Versión:** 4.0-alpha
