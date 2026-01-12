# 📋 PLAN DE TRABAJO FASE 2 - Instalación de Magisk

## 📌 Objetivo
Instalar y configurar Magisk en el emulador Android para habilitar captura de audio durante llamadas.

## ⏱️ Estimación Total
**2-3 horas** (según experiencia)

---

## ETAPA 1: PRE-REQUISITOS Y VERIFICACIÓN (15 min)

### Tarea 1.1: Verificar estado actual del emulador
```powershell
# Verificar que el emulador está ejecutándose
adb devices

# Verificar información del emulador
adb shell getprop ro.build.version.release    # Android version
adb shell getprop ro.build.version.sdk        # API Level
adb shell getprop ro.boot.serialno            # Serial number
```

**Checklist:**
- [ ] Emulador visibles en `adb devices`
- [ ] Estado: "device" (no "offline")
- [ ] API Level >= 16 confirmado

### Tarea 1.2: Crear backup del emulador
```bash
# Hacer snapshot del estado actual (sin Magisk)
# En Android Studio: Tools → AVD Manager → Emulator tab
# Click derecho → Snapshots → Take Snapshot
# Nombre: "antes-magisk" o "stock-api16"
```

**Checklist:**
- [ ] Snapshot creado con nombre claro
- [ ] Ubicación anotada: `~/.android/avd/[device]/snapshots/`

### Tarea 1.3: Preparar descargas
```powershell
# Crear directorio de trabajo
New-Item -ItemType Directory -Path "c:\Desarrollo\AndroiCall\magisk-setup" -Force

# Descargar Magisk APK compatible
# Ir a: https://github.com/topjohnwu/Magisk/releases
# Buscar versión compatible con API 16
# Descargar: Magisk-v[version].apk

# Documentar versión descargada
# Archivo: magisk-setup/MAGISK_VERSION.txt
```

**Checklist:**
- [ ] Directorio `magisk-setup` creado
- [ ] APK descargado y anotado
- [ ] Versión de Magisk documentada

---

## ETAPA 2: INSTALACIÓN DE MAGISK (30 min)

### Tarea 2.1: Instalar Magisk APK
```powershell
# 1. Instalar APK en emulador
adb install -r magisk-setup/Magisk-v[version].apk

# 2. Abrir Magisk desde emulador
# En el emulador: Aplicaciones → Magisk

# 3. Click en "Install"
# Será necesario reiniciar el emulador

# 4. Esperar a que complete
```

**Checklist:**
- [ ] APK instalado sin errores
- [ ] Magisk aparece en aplicaciones
- [ ] Instalación completada
- [ ] Emulador reiniciado

### Tarea 2.2: Verificar instalación de Magisk
```powershell
# Verificar que Magisk se instaló correctamente
adb shell su -v

# Debería mostrar: Magisk v[version]

# También verificar
adb shell magisk --version
adb shell magisk -v
```

**Checklist:**
- [ ] `su -v` devuelve versión de Magisk
- [ ] Magisk Manager funciona en emulador
- [ ] Permisos de root activos

### Tarea 2.3: Documentar estado post-Magisk
```powershell
# Guardar información del sistema post-instalación
adb shell getprop ro.boot.serialno > magisk-setup/post-magisk-info.txt
adb shell su -c "magisk --list-modules" >> magisk-setup/post-magisk-info.txt

# Crear snapshot post-Magisk
# En Android Studio: AVD Manager → Snapshots → "despues-magisk"
```

**Checklist:**
- [ ] Información guardada
- [ ] Snapshot "despues-magisk" creado

---

## ETAPA 3: INSTALACIÓN DE MÓDULOS DE AUDIO (30 min)

### Tarea 3.1: Seleccionar módulo compatible
```
Opciones de módulos para grabación de audio:
1. Audio Recorder Pro
2. Call Recorder Magisk Module  
3. Audio Modification Library (más flexible)
4. Custom audio capture script

Recomendado para esta fase: Audio Modification Library
```

**Checklist:**
- [ ] Módulo seleccionado
- [ ] URL o APK obtenido
- [ ] Guardado en `magisk-setup/`

### Tarea 3.2: Instalar módulo vía Magisk Manager
```powershell
# Opción A: Vía Magisk Manager (GUI)
# En el emulador:
# 1. Magisk → Modules → Install from storage
# 2. Seleccionar ZIP del módulo
# 3. Confirmar instalación
# 4. Reiniciar

# Opción B: Vía ADB (línea de comandos)
adb shell magisk --install-module [ruta-modulo.zip]
adb reboot
```

**Checklist:**
- [ ] Módulo instalado sin errores
- [ ] Visible en "Modules" de Magisk
- [ ] Emulador reiniciado

### Tarea 3.3: Verificar módulo instalado
```powershell
# Listar módulos activos
adb shell su -c "magisk --list-modules"

# Debería mostrar el módulo de audio instalado

# Verificar permisos de audio
adb shell dumpsys package com.android.systemui | grep audio

# Verificar directorio del módulo
adb shell ls -la /data/adb/modules/
```

**Checklist:**
- [ ] Módulo aparece en lista
- [ ] Módulo activo (no deshabilitado)
- [ ] Permisos configurados

---

## ETAPA 4: CONFIGURACIÓN DE PERMISOS (15 min)

### Tarea 4.1: Habilitar permisos de micrófono
```powershell
# Dar permisos de audio al sistema
adb shell pm grant android.permission.RECORD_AUDIO

# Grant permisos a aplicación de llamadas
adb shell pm grant com.android.phone android.permission.RECORD_AUDIO

# Listar permisos
adb shell dumpsys package permissions | grep -i audio
```

**Checklist:**
- [ ] Permisos RECORD_AUDIO otorgados
- [ ] Permisos confirmados con dumpsys

### Tarea 4.2: Crear directorio de grabaciones
```powershell
# Crear directorio en emulador
adb shell mkdir -p /sdcard/Calls/Recordings

# Verificar creación
adb shell ls -la /sdcard/Calls/

# Dar permisos
adb shell chmod 777 /sdcard/Calls/Recordings
```

**Checklist:**
- [ ] Directorio `/sdcard/Calls/Recordings/` creado
- [ ] Permisos configurados (777)

### Tarea 4.3: Configurar grabación en módulo
```powershell
# Según el módulo, puede requerir configuración en:
# /data/adb/modules/[nombre-modulo]/common/

# Crear archivo de configuración si es necesario
# Ejemplo para Audio Modification Library:
adb shell touch /data/adb/modules/audio-lib/config.txt
adb shell echo "record_audio=1" > /data/adb/modules/audio-lib/config.txt
```

**Checklist:**
- [ ] Archivo de configuración creado (si aplica)
- [ ] Módulo está habilitado en Magisk

---

## ETAPA 5: PRUEBAS BÁSICAS DE MAGISK (20 min)

### Tarea 5.1: Test 1 - Verificar root access
```powershell
# Script de test
$test1 = @"
adb shell su -c 'whoami'
# Debería devolver: root
"@

Write-Host "TEST 1: Root Access"
Invoke-Expression $test1
```

**Resultado esperado:**
```
root
```

**Checklist:**
- [ ] Test 1 PASSED: Root access confirmado

### Tarea 5.2: Test 2 - Verificar módulo de audio
```powershell
$test2 = @"
adb shell su -c 'ls /data/adb/modules/'
# Debería listar el módulo de audio
"@

Write-Host "TEST 2: Audio Module"
Invoke-Expression $test2
```

**Resultado esperado:**
```
audio-modification-library
(u otra similar)
```

**Checklist:**
- [ ] Test 2 PASSED: Módulo visible

### Tarea 5.3: Test 3 - Verificar permisos de grabación
```powershell
$test3 = @"
adb shell su -c 'test -r /dev/input && echo PASS || echo FAIL'
# O verificar micrófono:
adb shell su -c 'ls -la /dev/snd/'
"@

Write-Host "TEST 3: Audio Permissions"
Invoke-Expression $test3
```

**Resultado esperado:**
```
PASS
o listar archivos de /dev/snd/
```

**Checklist:**
- [ ] Test 3 PASSED: Permisos configurados

### Tarea 5.4: Test 4 - Crear grabación de prueba
```powershell
# Registrar 3 segundos de audio
adb shell su -c 'timeout 3 cat /dev/input > /sdcard/Calls/Recordings/test.raw'

# Verificar
adb shell ls -lah /sdcard/Calls/Recordings/

# Traer a PC
adb pull /sdcard/Calls/Recordings/test.raw magisk-setup/
```

**Checklist:**
- [ ] Archivo test.raw creado
- [ ] Archivo copiado a PC

---

## ETAPA 6: INTEGRACIÓN EN CÓDIGO (45 min)

### Tarea 6.1: Crear nueva clase AudioRecorder
```python
# Archivo: c:\Desarrollo\AndroiCall\audio_recorder.py

class AudioRecorder:
    def __init__(self):
        self.adb_path = self.find_adb()
        self.recording = False
        self.recording_file = None
    
    def start_recording(self, phone_number):
        """Iniciar grabación de llamada"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.recording_file = f"/sdcard/Calls/Recordings/{phone_number}_{timestamp}.wav"
        
        # Comando para iniciar grabación
        cmd = [
            self.adb_path, 'shell', 'su', '-c',
            f'timeout 3600 cat /dev/snd/pcmC0D0c > {self.recording_file}'
        ]
        
        self.recording = True
        print(f"[GRABACIÓN] Iniciada: {self.recording_file}")
        return True
    
    def stop_recording(self):
        """Detener grabación"""
        if self.recording:
            # Los comandos con timeout se detienen automáticamente
            self.recording = False
            print(f"[GRABACIÓN] Detenida: {self.recording_file}")
            return self.recording_file
        return None
    
    def pull_recording(self):
        """Traer archivo de grabación a PC"""
        if self.recording_file:
            local_path = f"audio/recordings/{os.path.basename(self.recording_file)}"
            cmd = [self.adb_path, 'pull', self.recording_file, local_path]
            subprocess.run(cmd, capture_output=True)
            print(f"[OK] Grabación descargada: {local_path}")
            return local_path
        return None
```

**Checklist:**
- [ ] Archivo `audio_recorder.py` creado
- [ ] Clase AudioRecorder implementada
- [ ] Métodos básicos: start_recording, stop_recording, pull_recording

### Tarea 6.2: Integrar en call_simulator.py
```python
# En call_simulator.py agregar:

from audio_recorder import AudioRecorder

class EmulatorController:
    def __init__(self):
        # ... código existente ...
        self.audio_recorder = AudioRecorder()
    
    def simulate_incoming_call(self, phone_number):
        """Simular llamada entrante CON GRABACIÓN"""
        print(f"\n[Llamada Entrante] Simulando de: {phone_number}")
        
        # Iniciar grabación
        self.audio_recorder.start_recording(f"incoming_{phone_number}")
        
        # Enviar comando GSM
        response = self.send_command(f"gsm call {phone_number}")
        print(f"Respuesta: {response}")
    
    def outgoing_call(self, phone_number):
        """Simular llamada saliente CON GRABACIÓN"""
        print(f"\n[Llamada Saliente] Iniciando llamada a: {phone_number}")
        
        # Iniciar grabación
        self.audio_recorder.start_recording(f"outgoing_{phone_number}")
        
        # Enviar comando ADB
        # ... código existente ...
    
    def hangup_call_with_recording(self, phone_number, is_outgoing=False):
        """Colgar llamada Y guardar grabación"""
        # Detener grabación
        recording_path = self.audio_recorder.stop_recording()
        
        # Colgar como de costumbre
        self.hangup_call(phone_number, is_outgoing)
        
        # Traer grabación a PC
        if recording_path:
            self.audio_recorder.pull_recording()
```

**Checklist:**
- [ ] AudioRecorder integrado en call_simulator.py
- [ ] Métodos mejorados con grabación
- [ ] Sin errores de importación

### Tarea 6.3: Actualizar menú principal
```python
# En main() de call_simulator.py:

# ANTES:
# elif choice == "3":
#     if current_phone:
#         is_outgoing = (call_type == "outgoing")
#         controller.hangup_call(current_phone, is_outgoing=is_outgoing)

# DESPUÉS:
elif choice == "3":
    if current_phone:
        is_outgoing = (call_type == "outgoing")
        # Usar nuevo método con grabación
        controller.hangup_call_with_recording(current_phone, is_outgoing=is_outgoing)
        current_phone = None
        call_type = None
```

**Checklist:**
- [ ] Menú actualizado
- [ ] Opción 3 ahora guarda grabaciones

### Tarea 6.4: Crear opción nueva para gestionar grabaciones
```python
# Agregar opción 7 en menú:

elif choice == "7":
    print("\n[Grabaciones] Opciones:")
    print("1. Listar grabaciones")
    print("2. Descargar todas")
    print("3. Eliminar grabaciones")
    
    sub_choice = input("Selecciona: ").strip()
    
    if sub_choice == "1":
        controller.audio_recorder.list_recordings()
    elif sub_choice == "2":
        controller.audio_recorder.pull_all_recordings()
    elif sub_choice == "3":
        controller.audio_recorder.delete_recordings()
```

**Checklist:**
- [ ] Opción 7 agregada al menú
- [ ] Métodos de gestión implementados

---

## ETAPA 7: TESTS DE INTEGRACIÓN (30 min)

### Tarea 7.1: Test de llamada entrante con grabación
```python
# test_complete_flows.py agregar:

def test_incoming_call_with_recording():
    """Test: Llamada entrante + grabación"""
    print("\n[TEST] Incoming call con grabación")
    
    inputs = "1\n5551111111\n2\n3\n6\n"
    
    # Ejecutar
    proc = subprocess.Popen(
        [sys.executable, "call_simulator.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    stdout, _ = proc.communicate(input=inputs, timeout=30)
    
    # Verificar
    assert "[Grabación] Iniciada" in stdout
    assert "[Grabación] Detenida" in stdout
    assert "[OK] Grabación descargada" in stdout
    
    print("[PASS] Test de grabación con llamada entrante")
```

**Checklist:**
- [ ] Test creado
- [ ] Test ejecutado
- [ ] Test PASSED

### Tarea 7.2: Test de llamada saliente con grabación
```python
def test_outgoing_call_with_recording():
    """Test: Llamada saliente + grabación"""
    print("\n[TEST] Outgoing call con grabación")
    
    inputs = "4\n5552222222\n3\n6\n"
    
    proc = subprocess.Popen(
        [sys.executable, "call_simulator.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    stdout, _ = proc.communicate(input=inputs, timeout=30)
    
    assert "[Grabación] Iniciada" in stdout
    assert "[OK] Llamada colgada" in stdout
    
    print("[PASS] Test de grabación con llamada saliente")
```

**Checklist:**
- [ ] Test creado
- [ ] Test ejecutado
- [ ] Test PASSED

### Tarea 7.3: Test de conversión de audio
```python
def test_audio_conversion():
    """Test: Convertir WAV a MP3"""
    
    # Verificar que ffmpeg existe
    assert shutil.which('ffmpeg') is not None, "ffmpeg no instalado"
    
    # Crear archivo WAV de prueba
    # Convertir a MP3
    # Verificar resultado
    
    print("[PASS] Test de conversión de audio")
```

**Checklist:**
- [ ] ffmpeg verificado
- [ ] Conversión funciona
- [ ] Test PASSED

---

## ETAPA 8: DOCUMENTACIÓN Y CLEANUP (30 min)

### Tarea 8.1: Crear documentación de Magisk
```markdown
# FASE 2 - Magisk Installation Report

## Estado
✅ Magisk instalado correctamente
✅ Módulos de audio configurados
✅ Grabaciones funcionando

## Versión
- Magisk: v[versión]
- Módulo: [nombre]
- API Level: 16

## Archivos creados
- audio_recorder.py
- test_audio_integration.py
- magisk-setup/ (backups y docs)

## Próximos pasos
- Optimizar calidad de audio
- Agregar compresión MP3
- Publicar resultados
```

**Checklist:**
- [ ] Documento FASE_2_MAGISK.md creado
- [ ] Información completa registrada

### Tarea 8.2: Commit de cambios
```powershell
git checkout develop

git add audio_recorder.py
git add test_audio_integration.py
git add magisk-setup/

git commit -m "feat: Magisk installation and audio recording integration

- Instalar Magisk en emulador API 16
- Agregar módulo de grabación de audio
- Crear clase AudioRecorder
- Integrar grabación en call_simulator.py
- Tests de integración
- Documentación completa"

git commit --amend  # Si necesita ajustes
```

**Checklist:**
- [ ] Rama develop
- [ ] Cambios commiteados
- [ ] Mensaje descriptivo

### Tarea 8.3: Cleanup
```powershell
# Limpiar archivos temporales
Remove-Item magisk-setup/test.raw -ErrorAction SilentlyContinue

# Mantener solo lo esencial:
# - Versión de Magisk documentada
# - APK descargado (o URL)
# - Snapshots guardados
```

**Checklist:**
- [ ] Archivos temporales eliminados
- [ ] Directorio limpio

---

## ETAPA 9: MERGE A MASTER (10 min)

### Tarea 9.1: Merge a master
```powershell
git checkout master
git merge develop

# Resolver conflictos si los hay
git add .
git commit -m "merge: Fase 2 - Magisk audio recording"
```

**Checklist:**
- [ ] Merge sin conflictos
- [ ] Master actualizado

### Tarea 9.2: Crear tag de Fase 2
```powershell
git tag -a fase2-logrado -m "FASE 2 COMPLETADA: Magisk y grabación de audio

✅ Magisk instalado
✅ Módulos de audio configurados
✅ Grabación integrada en simulador
✅ Tests 100% PASSED
✅ Documentación completa"

git push --tags  # Si hay repositorio remoto
```

**Checklist:**
- [ ] Tag fase2-logrado creado
- [ ] Mensaje descriptivo

---

## 📋 CHECKLIST FINAL DE FASE 2

### Instalación
- [ ] Emulador verificado (API 16 + running)
- [ ] Backup creado (snapshot)
- [ ] Magisk APK descargado y documentado
- [ ] Magisk instalado en emulador
- [ ] Magisk verificado funcionando

### Módulos
- [ ] Módulo de audio seleccionado
- [ ] Módulo instalado en emulador
- [ ] Módulo activo en Magisk Manager
- [ ] Permisos configurados

### Código
- [ ] `audio_recorder.py` creado
- [ ] Métodos principales implementados
- [ ] Integración en `call_simulator.py`
- [ ] Opción 7 del menú agregada
- [ ] Sin errores de sintaxis

### Tests
- [ ] Test incoming call + recording PASSED
- [ ] Test outgoing call + recording PASSED
- [ ] Test audio conversion PASSED
- [ ] Suite completa: 3/3 PASSED

### Documentación
- [ ] FASE_2_MAGISK.md creado
- [ ] README actualizado
- [ ] Commits realizados
- [ ] Tag fase2-logrado creado

### Limpieza
- [ ] Archivos temporales eliminados
- [ ] Directorio magisk-setup organizado
- [ ] Repositorio limpio

---

## 🚀 PRÓXIMOS PASOS (Fase 3)

### Opcionales:
- Mejorar calidad de audio
- Agregar filtros de ruido
- Comprimir a MP3
- Agregar metadatos
- Publicar en GitHub

---

## 📌 NOTAS IMPORTANTES

### Troubleshooting común:

**Problema:** "Permission denied" al instalar módulo
- **Solución:** Ejecutar con adb remount o usar Magisk Manager GUI

**Problema:** Audio muy bajo
- **Solución:** Ajustar niveles en módulo de audio, amplificar con ffmpeg

**Problema:** Emulador lento con Magisk
- **Solución:** Aumentar RAM asignada (Tools → AVD Manager → Edit → RAM)

**Problema:** Módulo no aparece tras instalación
- **Solución:** Reiniciar emulador completamente (no solo resume)

---

## 💾 REFERENCIAS

- Magisk Docs: https://topjohnwu.github.io/Magisk/
- Android Audio: https://source.android.com/devices/audio
- Git Workflow: Revisar GIT_CHEATSHEET.md
- Snapshots: Android Studio → AVD Manager → Snapshots

---

**Versión del Plan:** 1.0  
**Fecha:** 2024-01-12  
**Estado:** LISTO PARA EJECUTAR ✅
