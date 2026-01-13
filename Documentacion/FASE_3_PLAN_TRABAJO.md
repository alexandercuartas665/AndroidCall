# 📱 FASE 3 - App Android Nativa CallRecorder

**Fecha Inicio:** 12 Enero 2026  
**Estado:** 🟡 EN PLANIFICACIÓN  
**Tiempo Estimado:** 2-3 horas  

---

## 🎯 OBJETIVO

Crear una aplicación Android nativa que:
1. **Detecte automáticamente** llamadas entrantes y salientes
2. **Grabe automáticamente** el audio de las llamadas
3. **Almacene** los archivos en el dispositivo
4. **Integre** con el simulador Python

---

## 📊 PLAN DE TRABAJO

### Etapa 1: Configuración del Proyecto (30 min)

**Tarea 1.1:** Crear proyecto Android Studio
```
- Nombre: AndroiCall
- Paquete: com.androicall.recorder
- Lenguaje: Java
- Min API: 16
- Target API: 30+
```

**Tarea 1.2:** Agregar dependencias
```gradle
dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
}
```

**Tarea 1.3:** Crear estructura de carpetas
```
src/main/
├── java/com/androicall/recorder/
│   ├── MainActivity.java
│   ├── CallRecorder.java
│   ├── CallReceiver.java
│   └── utils/
│       └── FileManager.java
├── res/
│   ├── layout/
│   │   └── activity_main.xml
│   └── values/
│       └── strings.xml
└── AndroidManifest.xml
```

---

### Etapa 2: BroadcastReceiver (45 min)

**Tarea 2.1:** Crear CallReceiver.java
```java
public class CallReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        // Detectar llamadas entrantes/salientes
    }
}
```

**Tarea 2.2:** Registrar en AndroidManifest
```xml
<receiver android:name=".CallReceiver">
    <intent-filter>
        <action android:name="android.intent.action.PHONE_STATE" />
        <action android:name="android.intent.action.NEW_OUTGOING_CALL" />
    </intent-filter>
</receiver>
```

**Tarea 2.3:** Agregar permisos
```xml
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
<uses-permission android:name="android.permission.READ_CALL_LOG" />
<uses-permission android:name="android.permission.RECORD_AUDIO" />
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
```

---

### Etapa 3: CallRecorder (45 min)

**Tarea 3.1:** Crear CallRecorder.java
```java
public class CallRecorder {
    private MediaRecorder mediaRecorder;
    private String recordingPath;
    
    public void startRecording(String phoneNumber) {
        // Iniciar grabación
    }
    
    public void stopRecording() {
        // Detener grabación
    }
}
```

**Tarea 3.2:** Implementar MediaRecorder
```java
mediaRecorder = new MediaRecorder();
mediaRecorder.setAudioSource(MediaRecorder.AudioSource.MIC);
mediaRecorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
mediaRecorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
mediaRecorder.setAudioSamplingRate(44100);
mediaRecorder.setAudioBitRate(192000);
mediaRecorder.setOutputFile(recordingPath);
mediaRecorder.prepare();
mediaRecorder.start();
```

**Tarea 3.3:** FileManager para almacenamiento
```java
public class FileManager {
    public static String getRecordingPath(String phoneNumber) {
        // Generar ruta con timestamp
    }
}
```

---

### Etapa 4: Interfaz de Usuario (30 min)

**Tarea 4.1:** Diseñar MainActivity
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout>
    <TextView android:text="CallRecorder" />
    <Button android:text="Iniciar" />
    <Button android:text="Grabar" />
    <ListView android:id="@+id/recordingsList" />
</LinearLayout>
```

**Tarea 4.2:** Listar grabaciones
```java
List<File> recordings = getRecordings();
// Mostrar en ListView
```

**Tarea 4.3:** Reproducir/Descargar
```java
public void playRecording(String path) {
    MediaPlayer player = new MediaPlayer();
    player.setDataSource(path);
    player.start();
}
```

---

### Etapa 5: Testing (30 min)

**Tarea 5.1:** Tests unitarios
```
- Verificar detección de llamadas
- Verificar inicio/parada de grabación
- Verificar almacenamiento de archivos
```

**Tarea 5.2:** Prueba manual
```
1. Instalar APK en emulador
2. Hacer llamada
3. Verificar que graba
4. Descargar archivo
```

---

### Etapa 6: Integración y Documentación (20 min)

**Tarea 6.1:** Integrar con simulador Python
```python
# call_simulator.py
adb shell am start -n com.androicall.recorder/.MainActivity
```

**Tarea 6.2:** Documentación
```
README_APP.md
- Cómo instalar
- Cómo usar
- Cómo descargar grabaciones
```

---

## 🔧 TECNOLOGÍAS A USAR

| Componente | Tecnología |
|-----------|-----------|
| **IDE** | Android Studio 2025 |
| **Lenguaje** | Java 8+ |
| **Min SDK** | 16 (Android 4.1) |
| **Target SDK** | 30+ (Android 11+) |
| **Grabación** | MediaRecorder |
| **Detección** | BroadcastReceiver |
| **Almacenamiento** | File System |

---

## 📦 ESTRUCTURA DE PROYECTO

```
AndroiCall-App/
├── app/
│   ├── src/
│   │   └── main/
│   │       ├── java/com/androicall/recorder/
│   │       │   ├── MainActivity.java
│   │       │   ├── CallRecorder.java
│   │       │   ├── CallReceiver.java
│   │       │   └── utils/
│   │       │       └── FileManager.java
│   │       ├── res/
│   │       │   ├── layout/
│   │       │   │   └── activity_main.xml
│   │       │   └── values/
│   │       │       └── strings.xml
│   │       └── AndroidManifest.xml
│   └── build.gradle
├── gradle/
├── build.gradle
└── settings.gradle
```

---

## ✅ DELIVERABLES

### Por completar:
- [ ] Proyecto Android Studio creado
- [ ] CallReceiver.java (detección de llamadas)
- [ ] CallRecorder.java (grabación)
- [ ] FileManager.java (almacenamiento)
- [ ] MainActivity.java (UI)
- [ ] activity_main.xml (layout)
- [ ] AndroidManifest.xml (permisos)
- [ ] Tests unitarios
- [ ] Prueba manual exitosa
- [ ] APK generado
- [ ] Documentación completa
- [ ] Integración con simulador

---

## ⏱️ TIMELINE

```
14:00 - 14:30   Crear proyecto y estructura (30 min)
14:30 - 15:15   BroadcastReceiver (45 min)
15:15 - 16:00   CallRecorder + MediaRecorder (45 min)
16:00 - 16:30   Interfaz de usuario (30 min)
16:30 - 17:00   Tests (30 min)
17:00 - 17:20   Integración y docs (20 min)

TOTAL: 3 horas 20 minutos
```

---

## 🎯 OBJETIVOS PRINCIPALES

1. ✅ Detectar llamadas automáticamente
2. ✅ Grabar audio de llamadas
3. ✅ Almacenar en dispositivo
4. ✅ Interfaz simple
5. ✅ Integración con simulador
6. ✅ APK instalable
7. ✅ Documentado

---

## 📝 NOTAS IMPORTANTES

### Permisos requeridos:
- `READ_PHONE_STATE` - Detectar llamadas
- `READ_CALL_LOG` - Acceso a historial
- `RECORD_AUDIO` - Grabar audio
- `WRITE_EXTERNAL_STORAGE` - Guardar archivos

### MediaRecorder vs screenrecord:
- **MediaRecorder**: Solo audio, más eficiente, específico para llamadas
- **screenrecord**: Video + audio, más overhead
- **Elegimos**: MediaRecorder para producción real

### Almacenamiento:
```
/sdcard/AndroiCall/Recordings/
├── 5551234567_20260112_143000.m4a
├── 5551234567_20260112_143015.m4a
└── ...
```

---

## 🚀 SIGUIENTES PASOS

1. Crear proyecto Android Studio
2. Implementar CallReceiver
3. Implementar CallRecorder
4. Crear UI
5. Testing
6. Integración
7. Documentación

**¡Comenzamos!** 🎉

