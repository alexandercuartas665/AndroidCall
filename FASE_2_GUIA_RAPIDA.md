# 🎯 FASE 2 - GUÍA RÁPIDA DE EJECUCIÓN

## ⚡ TL;DR (Versión Corta)

**Objetivo:** Instalar Magisk + módulo de audio en emulador y grabar llamadas  
**Tiempo:** 2-3 horas  
**Rama:** develop  
**Resultado:** Sistema completo con grabación de audio integrada

---

## 📋 PASO 1: PREPARACIÓN (15 min)

### 1.1 Verificar emulador
```powershell
adb devices
# Debería mostrar tu emulador como "device"

adb shell getprop ro.build.version.sdk
# Debería mostrar: 16 (API Level)
```

### 1.2 Crear backup
```powershell
# En Android Studio:
# Tools → AVD Manager
# Click derecho en emulador → Snapshots
# "Take Snapshot" con nombre "antes-magisk"
```

### 1.3 Crear directorio de trabajo
```powershell
mkdir c:\Desarrollo\AndroiCall\magisk-setup
cd c:\Desarrollo\AndroiCall\magisk-setup
```

---

## 📥 PASO 2: DESCARGAR MAGISK (10 min)

### 2.1 Descargar APK
```powershell
# Ir a: https://github.com/topjohnwu/Magisk/releases

# Buscar la versión más reciente
# Descargar: Magisk-v[version].apk

# Guardar en: c:\Desarrollo\AndroiCall\magisk-setup\

# Anotar versión
echo "v27.0" > version.txt
```

---

## 🔧 PASO 3: INSTALAR MAGISK (20 min)

### 3.1 Instalar APK
```powershell
cd c:\Desarrollo\AndroiCall\magisk-setup

adb install -r Magisk-v27.0.apk
# Output: Success

# En emulador: Aplicaciones → Magisk → Click en Install
# Esperar a que reinicie automáticamente
```

### 3.2 Verificar instalación
```powershell
adb shell su -v
# Output debería ser: Magisk v[version]

adb shell magisk --version
# También debería mostrar versión
```

---

## 🔊 PASO 4: INSTALAR MÓDULO DE AUDIO (20 min)

### 4.1 Descargar módulo
```powershell
# Opción 1: Audio Modification Library
# Ir a: https://github.com/Zackptg5/Audio-Modification-Library
# Descargar el ZIP

# Opción 2: Call Recorder Magisk Module
# Ir a: https://github.com/[author]/call-recorder

# Guardar en: c:\Desarrollo\AndroiCall\magisk-setup\
```

### 4.2 Instalar módulo
```powershell
# Vía Magisk Manager (más fácil):
# 1. En emulador: Magisk → Modules
# 2. Click en icono + (Install from storage)
# 3. Seleccionar ZIP descargado
# 4. Click "Install"
# 5. Esperar a reinicio

# O vía ADB:
# adb push [module].zip /sdcard/Download/
# adb shell su -c 'magisk --install-module /sdcard/Download/[module].zip'
# adb reboot
```

### 4.3 Verificar módulo
```powershell
adb shell su -c "magisk --list-modules"
# Debería listar tu módulo de audio

adb shell ls -la /data/adb/modules/
# Verificar que exista el directorio del módulo
```

---

## 🎤 PASO 5: CONFIGURAR PERMISOS (15 min)

### 5.1 Crear directorio de grabaciones
```powershell
adb shell mkdir -p /sdcard/Calls/Recordings

adb shell chmod 777 /sdcard/Calls/Recordings

adb shell ls -la /sdcard/Calls/
# Debería mostrar Recordings/
```

### 5.2 Otorgar permisos
```powershell
adb shell pm grant android.permission.RECORD_AUDIO

adb shell pm grant com.android.phone android.permission.RECORD_AUDIO

# Verificar
adb shell dumpsys package permissions | grep -i audio
```

---

## ✅ PASO 6: TESTS RÁPIDOS (15 min)

### 6.1 Test 1: Root
```powershell
adb shell su -c 'whoami'
# Output: root
```

### 6.2 Test 2: Módulo
```powershell
adb shell su -c 'ls /data/adb/modules/'
# Output: debería listar tu módulo
```

### 6.3 Test 3: Permisos
```powershell
adb shell ls -la /dev/snd/
# Output: debería mostrar dispositivos de audio
```

### 6.4 Test 4: Grabación
```powershell
# Grabar 3 segundos
adb shell su -c 'timeout 3 cat /dev/input > /sdcard/Calls/Recordings/test.raw'

# Verificar archivo
adb shell ls -lah /sdcard/Calls/Recordings/

# Traer a PC
adb pull /sdcard/Calls/Recordings/test.raw magisk-setup/
```

Si todos los tests pasan → **¡Magisk está listo!**

---

## 💻 PASO 7: CÓDIGO (45 min)

### 7.1 Crear audio_recorder.py
```python
# Copiar plantilla de:
# FASE_2_PLAN_TRABAJO.md → ETAPA 6 → Tarea 6.1
# Crear archivo: c:\Desarrollo\AndroiCall\audio_recorder.py
```

### 7.2 Integrar en call_simulator.py
```python
# Copiar cambios de:
# FASE_2_PLAN_TRABAJO.md → ETAPA 6 → Tarea 6.2
# Agregar importación y métodos a call_simulator.py
```

### 7.3 Opción 7 del menú
```python
# Agregar opción para gestionar grabaciones
# Copiar de: FASE_2_PLAN_TRABAJO.md → ETAPA 6 → Tarea 6.4
```

### 7.4 Tests
```python
# Crear test_audio_integration.py
# Copiar tests de:
# FASE_2_PLAN_TRABAJO.md → ETAPA 7
```

---

## 🧪 PASO 8: EJECUTAR TESTS (20 min)

```powershell
cd c:\Desarrollo\AndroiCall

# Test básicos
python test_complete_flows.py

# Tests con audio
python test_audio_integration.py

# Todo debe ser: ✅ PASS
```

---

## 📤 PASO 9: GIT (10 min)

```powershell
cd c:\Desarrollo\AndroiCall

# Estamos en develop
git status

# Agregar cambios
git add .

# Commit
git commit -m "feat: Magisk + audio recording integration

- Instalar Magisk en emulador
- Módulo de audio configurado
- audio_recorder.py implementado
- Tests integración pasando
- Documentación actualizada"

# Ver resultado
git log --oneline
```

---

## 🎯 CHECKLIST FINAL

### Pre-requisitos
- [ ] Emulador corriendo (API 16)
- [ ] Backup snapshot creado
- [ ] Directorio magisk-setup creado

### Magisk
- [ ] APK descargado
- [ ] APK instalado
- [ ] Versión verificada

### Módulo Audio
- [ ] Módulo seleccionado
- [ ] Módulo instalado
- [ ] Módulo activo

### Configuración
- [ ] Directorio /sdcard/Calls/Recordings creado
- [ ] Permisos RECORD_AUDIO otorgados
- [ ] Tests básicos PASS

### Código
- [ ] audio_recorder.py creado
- [ ] Integración en call_simulator.py
- [ ] Opción 7 del menú añadida
- [ ] Tests de integración PASS

### Git
- [ ] Cambios commiteados
- [ ] Mensaje descriptivo
- [ ] En rama develop

---

## 🆘 SI ALGO FALLA

### "adb shell su -v" devuelve error
```powershell
# Solución:
adb shell su
# Debería pedir permisos en emulador
# Grant access en diálogo
```

### Módulo no aparece tras instalación
```powershell
# Solución 1: Reiniciar emulador
adb reboot

# Solución 2: Usar Magisk Manager GUI
# En emulador: Magisk → Modules → Install from storage
```

### "/sdcard/Calls/Recordings" no se crea
```powershell
# Solución:
adb shell su -c 'mkdir -p /sdcard/Calls/Recordings'
adb shell su -c 'chmod 777 /sdcard/Calls/Recordings'
```

### Tests no pasan
```powershell
# Ver qué falta:
python test_complete_flows.py
python test_audio_integration.py

# Verificar emulador está corriendo
adb devices

# Verificar Magisk
adb shell su -v
```

---

## 📞 TIEMPO ESTIMADO

```
Preparación          15 min
Descargar Magisk     10 min
Instalar Magisk      20 min
Módulo audio         20 min
Configurar permisos  15 min
Tests básicos        15 min
Código              45 min
Ejecutar tests      20 min
Git                 10 min
────────────────────────────
TOTAL:         2-2.5 horas
```

---

## 📌 CUANDO TERMINES

1. ✅ Verificar todos los tests pasan
2. ✅ Hacer commit con descripción
3. ✅ Cambiar a master: `git checkout master`
4. ✅ Hacer merge: `git merge develop`
5. ✅ Crear tag: `git tag -a fase2-logrado -m "Magisk + audio"`

---

## 🚀 PRÓXIMA FASE (Fase 3)

- Optimizar calidad de audio
- Agregar compresión MP3
- Mejorar interfaz
- Publicar en GitHub

---

**¡Listo! Sigue los pasos 1-9 en orden y tendrás Fase 2 completada.** 🎉

Para más detalles, consulta: **FASE_2_PLAN_TRABAJO.md**
