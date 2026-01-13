# 🔓 Fase 2: Root Emulador con Magisk (Para Captura de Audio)

## 📌 Objetivo
Obtener permisos de root en el emulador para instalar módulos de captura de audio como BCR (BlackHole Call Recorder) o SKVALEX.

## ⚠️ Pre-requisitos Actuales
- ✅ Android Studio instalado
- ✅ Emulador corriendo (API 16)
- ✅ ADB funcionando

## 🎯 Pasos para Root

### Paso 1: Descargar Magisk

1. Ve a: https://github.com/topjohnwu/Magisk/releases
2. Descarga **Magisk-v27.0+.zip** (última versión)
3. Guarda en: `c:\Desarrollo\AndroiCall\tools\`

```powershell
# Crear carpeta
mkdir "c:\Desarrollo\AndroiCall\tools"

# Descargar (si tienes curl o puedes descargarlo manualmente)
```

### Paso 2: Prepara el Ramdisk del Emulador

```powershell
$ANDROID_SDK = "$env:LOCALAPPDATA\Android\Sdk"
$ADB = "$ANDROID_SDK\platform-tools\adb.exe"

# 1. Reinicia emulador en modo writable-system
# (Cierra el emulador y ejecuta):
# & "$ANDROID_SDK\emulator\emulator.exe" -avd Pixel_6_API_33 -writable-system

# 2. Obtén permisos root
& $ADB root

# 3. Remonta el sistema
& $ADB remount

# 4. Verifica que tienes #
& $ADB shell "id"
# Deberías ver: uid=0(root) gid=0(root)
```

### Paso 3: Extrae y Parchea Ramdisk

```powershell
# En la carpeta tools donde descargaste Magisk:
cd "c:\Desarrollo\AndroiCall\tools"

# Descomprime Magisk-v27.0.zip
# Extrae magiskboot.exe

# Extrae ramdisk del emulador
& $ADB pull /dev/block/by-name/ramdisk ramdisk.img

# Unpacking (necesitas magiskboot)
# Ejecutar: .\magiskboot.exe unpack ramdisk.img

# Editar init.rc dentro (agregar flags Magisk)
# Luego repack:
# .\magiskboot.exe repack ramdisk.img

# Push de vuelta al emulador
& $ADB push ramdisk.img /dev/block/by-name/ramdisk
```

**ALTERNATIVA MÁS FÁCIL: Script Automático**

Usa el script de automatización (si está disponible):
```powershell
# Descargar root-avd.sh o root-avd.bat
# Ejecutar: root-avd.bat
```

### Paso 4: Instala Magisk APK

```powershell
# Descarga Magisk.apk desde:
# https://github.com/topjohnwu/Magisk/releases

# Instala via ADB
& $ADB install -r Magisk.apk

# O arrastra a emulador en Android Studio
```

### Paso 5: Verifica Root

```powershell
# En emulador, abre terminal y ejecuta:
& $ADB shell "su -c 'id'"

# Debería responder:
# uid=0(root) gid=0(root) groups=0(root)
```

**O desde la app Magisk:**
- Abre app Magisk
- Verifica que dice "Installed: v27.0+" (o similar)
- Status: ✅ Green checkmark

## 📦 Instalar Módulos de Captura de Audio

Una vez con root:

### Opción A: BCR (BlackHole Call Recorder) - Recomendado

```
En Magisk Manager:
1. Modules (icono de bloques)
2. Install from storage (icono + inferior)
3. Selecciona BCR.zip
4. Espera a que instale
5. Reboot

Verificar:
& $ADB shell "ls /data/modules"
Debería listar: bcr, magisk, etc.
```

### Opción B: SKVALEX Call Recorder

```
Mismo proceso:
1. Descarga SKVALEX.zip
2. Instala via Magisk Manager
3. Reboot
4. Verifica en /data/modules/
```

## 🎙️ Probar Captura de Audio

Después de instalar módulo:

```powershell
# Simula una llamada
@"
1
5551234567
2
3
5
"@ | python call_simulator.py

# Espera 5 segundos
# El módulo debería capturar el audio en:
# /sdcard/Calls/ (BCR) o /sdcard/AudioRecorder/ (SKVALEX)

# Descarga el archivo
& $ADB pull /sdcard/Calls/ "c:\Desarrollo\AndroiCall\audio\"

# Verifica archivos descargados
ls "c:\Desarrollo\AndroiCall\audio\"
```

## ⚠️ Troubleshooting

**Error: "No se puede obtener root"**
- Verifica que emulador fue iniciado con `-writable-system`
- Intenta: `adb root` nuevamente
- Reinicia emulador

**Magisk no aparece en app**
- Reinstala APK: `adb install -r Magisk.apk`
- Limpia cache: `adb shell pm clear com.topjohnwu.magisk`
- Reinicia

**Módulo no instala**
- Verifica Magisk esté activo (adb shell su -c id)
- Descarga módulo ZIP correcto para API 16
- Intenta desde Magisk Manager UI (más confiable)

**No se captura audio**
- Verifica que módulo esté activo en Magisk
- Intenta con módulo diferente (BCR vs SKVALEX)
- Revisa permisos: `adb shell ls -la /sdcard/Calls`

## 📋 Checklist Rooting

- [ ] Magisk descargado
- [ ] Ramdisk extraído y parseado
- [ ] Magisk APK instalado
- [ ] Comando `su` funciona (`adb shell su -c id`)
- [ ] Magisk app muestra checkmark verde
- [ ] Módulo BCR/SKVALEX instalado
- [ ] Audio capturado en /sdcard/Calls/
- [ ] Archivo .wav descargado localmente

## 🔗 Referencias

- [Magisk GitHub](https://github.com/topjohnwu/Magisk)
- [BCR Module](https://github.com/Magisk-Modules-Repo/callrecorder-skvalex)
- [Emulator Writable System](https://developer.android.com/studio/run/emulator-commandline)

---

**Nota:** El proceso de rooting puede tomar 15-30 min en la primera ejecución.
Próximo paso: Automatizar descarga de audio capturado.
