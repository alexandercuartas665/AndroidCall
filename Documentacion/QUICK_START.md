# 🚀 INICIO RÁPIDO - AndroiCall

## ⚡ TL;DR (Para los apurados)

```powershell
# En PowerShell, dentro del proyecto:
cd c:\Desarrollo\AndroiCall

# OPCIÓN 1: Menú Interactivo (RECOMENDADO)
python main_menu.py

# OPCIÓN 2: Script Batch
START.bat

# OPCIÓN 3: Simulador Directo
python call_simulator.py
```

---

## 📋 Checklist de Requisitos

Antes de empezar, verifica:

- [ ] Emulador Android iniciado (visible en pantalla)
  - Si no: Abre Android Studio → Device Manager → Play button
- [ ] El emulador aparece en: `adb devices` (debería decir `emulator-5554`)

Si ambas están marcadas ✅, sigue adelante.

---

## 🎯 Flujo Rápido (5 minutos)

### 1️⃣ Abre el Menú Principal
```powershell
cd c:\Desarrollo\AndroiCall
python main_menu.py
```

### 2️⃣ Selecciona "1 - Simulador de Llamadas"

### 3️⃣ Sigue el menú:
```
1. Simular llamada entrante → Ingresa número (ej: 5551234567)
2. Aceptar llamada
3. Colgar
5. Salir
```

### 4️⃣ ¡Listo! Has simulado tu primera llamada en Android

---

## 🎵 Próximo Paso: Captura de Audio (Fase 2)

Actualmente **simulas llamadas** pero el audio aún es virtual.

Para **capturar audio real**:

1. Lee: `MAGISK_ROOTING_GUIDE.md`
2. Ejecuta el proceso de rooting (~15-30 min)
3. Instala módulo BCR o SKVALEX
4. Vuelve a simular llamada
5. Descarga archivo .wav desde `/sdcard/Calls/`

---

## 📚 Guías Disponibles

| Archivo | Para Qué |
|---------|----------|
| **README.md** | Información completa del proyecto |
| **RESUMEN_FASE1.md** | Lo que hemos completado hasta ahora |
| **MAGISK_ROOTING_GUIDE.md** | Cómo obtener root para audio |
| **Este archivo** | Quick start rápido |

---

## 🔍 Troubleshooting Rápido

### ❌ "No se detecta emulador"
```powershell
# 1. Verifica que emulador está corriendo
adb devices

# 2. Si dice "offline", fuerza reinicio:
adb kill-server
adb devices

# 3. Si aún no funciona, reinicia emulador desde Android Studio
```

### ❌ "Error: no module named 'socket'"
```powershell
# Reinstala Python (debería estar incluido)
# O ejecuta desde main_menu.py en lugar de directo
python main_menu.py
```

### ❌ "adb: command not found"
```powershell
# El PATH no está configurado correctamente
# Solución: Ejecuta desde PowerShell este comando:
$env:PATH = "$env:LOCALAPPDATA\Android\Sdk\platform-tools;$env:PATH"
# Luego intenta nuevamente
```

---

## ✨ Comandos Útiles

```powershell
# Listar dispositivos conectados
adb devices

# Abrir terminal del emulador
adb shell

# Ver logs del emulador
adb logcat

# Transferir archivo hacia emulador
adb push local_file.txt /sdcard/

# Descargar archivo desde emulador
adb pull /sdcard/archivo.txt .

# Instalar APK
adb install app.apk

# Reiniciar emulador
adb reboot
```

---

## 📂 Estructura Archivos

```
c:\Desarrollo\AndroiCall\
├── START.bat              ← Ejecuta esto para menú rápido
├── main_menu.py           ← O esto para interfaz Python
├── call_simulator.py      ← Simulador de llamadas
├── audio_manager.py       ← Gestor de audio
├── README.md              ← Documentación completa
├── RESUMEN_FASE1.md       ← Lo que hemos hecho
├── MAGISK_ROOTING_GUIDE.md ← Cómo capturar audio
└── scripts/               ← Scripts auxiliares
```

---

## 🎮 Ejemplo Completo

```powershell
# Terminal 1: PowerShell
cd c:\Desarrollo\AndroiCall
python main_menu.py

# Selecciona opción "1" en el menú
# Ingresa número: 5551234567
# Selecciona opción "2" para aceptar
# Selecciona opción "3" para colgar
# Selecciona opción "5" para salir

# Terminal 2 (opcional): Monitorear logs
adb logcat | findstr "Call"
```

---

## ⏰ Tiempos Esperados

| Acción | Tiempo |
|--------|--------|
| Emulador arranque | 2-3 min |
| Conexión ADB | <5 seg |
| Simulación llamada | <1 seg |
| Descarga audio | 5-10 seg |

---

## 🚫 Limitaciones Actuales (Fase 1)

- ❌ Audio NO se captura (es virtual)
- ❌ Llamadas NO son GSM reales (sin SIM)
- ✅ Perfecto para desarrollo/debugging
- ✅ Sin riesgo de dañar teléfono real

---

## ✅ Lo Que Funciona Ahora

- ✅ Emulador Android corriendo
- ✅ Llamadas simuladas entrantes/salientes
- ✅ Menú interactivo y fácil de usar
- ✅ Herramientas de gestión de archivos

---

## 🆘 Ayuda

Si algo no funciona:

1. **Lee el error** que aparece
2. **Mira la sección Troubleshooting** arriba
3. **Verifica Emulador está abierto**: `adb devices`
4. **Revisa README.md** para detalles completos

---

## 🎯 Próximo: Fase 2

Una vez entiendas el flujo actual, el siguiente paso es:

→ **Leer `MAGISK_ROOTING_GUIDE.md`**

→ **Instalar Magisk en emulador**

→ **Obtener captura de audio REAL**

---

**¿Listo?** Abre PowerShell y ejecuta:
```powershell
cd c:\Desarrollo\AndroiCall
python main_menu.py
```

¡Diviértete! 🎉
