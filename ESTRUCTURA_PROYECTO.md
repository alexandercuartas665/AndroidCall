# 📁 Estructura del Proyecto AndroiCall

```
AndroiCall/
│
├── 📂 Fase1-Simulador/                    # Simulador de llamadas telefónicas
│   ├── call_simulator.py                  # Servidor telnet/ADB del simulador
│   ├── main_menu.py                       # Interfaz de menú
│   ├── RESUMEN_FASE1.md                   # Resumen de Fase 1
│   └── HOTFIX_HANGUP_OUTGOING_v2.1.md     # Correcciones de hangup
│
├── 📂 Fase2-AudioRecorder/                # Grabador de audio para llamadas
│   ├── audio_recorder.py                  # Grabador de audio principal
│   ├── audio_manager.py                   # Gestor de archivos de audio
│   ├── test_fase2_audio.py                # Tests de audio
│   ├── test_manual_fase2.py               # Tests manuales
│   ├── test_complete_flows.py             # Tests de flujo completo
│   ├── RESUMEN_FASE_2_FINAL.md            # Resumen final de Fase 2
│   ├── INFORME_FINAL_FASE_2.md            # Informe completo
│   ├── FASE_2_PLANEACION.md               # Planificación
│   └── FASE_2_GUIA_RAPIDA.md              # Guía rápida
│
├── 📂 Fase3-AndroidApp/                   # Aplicación Android nativa
│   ├── [Estructura del proyecto Android]
│   └── [Compilación y instalación]
│
├── 📂 Documentacion/                      # Documentación general
│   ├── README.md                          # Introducción del proyecto
│   ├── INDICE.md                          # Índice general
│   ├── RESUMEN_EJECUTIVO.md               # Resumen ejecutivo
│   ├── PROYECTO_COMPLETO_RESUMEN.md       # Resumen completo
│   ├── ESTADO_ACTUAL_v2.1.md              # Estado actual
│   ├── GIT_CHEATSHEET.md                  # Guía Git
│   ├── QUICK_START.md                     # Inicio rápido
│   ├── TEST_REPORT.md                     # Reporte de tests
│   ├── MAGISK_ROOTING_GUIDE.md            # Guía de rooting
│   └── [Más documentación]
│
├── 📂 Herramientas/                       # Scripts y utilidades
│   ├── SETUP_WINDOWS.bat                  # Instalación en Windows
│   ├── START.bat                          # Script de inicio
│   ├── FASE_2_EJECUTAR.bat                # Ejecutor de Fase 2
│   ├── FASE_3_CREAR_PROYECTO.bat          # Creador de proyecto Android
│   ├── FASE_3_CREAR_ARCHIVOS.py           # Script de archivos
│   └── [Más utilidades]
│
├── 📂 audio/                              # Carpeta de grabaciones de audio
├── 📂 recordings/                         # Carpeta de grabaciones
├── 📂 logs/                               # Logs del sistema
├── 📂 android/                            # Recursos Android
├── 📂 magisk-setup/                       # Configuración de Magisk
├── 📂 scripts/                            # Scripts adicionales
├── 📂 __pycache__/                        # Cache de Python
│
├── .git/                                  # Repositorio Git
├── .gitignore                             # Ignore de Git
│
└── ESTRUCTURA_PROYECTO.md                 # Este archivo

```

## 📊 Fases del Proyecto

### ✅ Fase 1: Simulador de Llamadas
- **Estado:** Completada
- **Archivos:** `Fase1-Simulador/`
- **Descripción:** Simulador de llamadas telefónicas via telnet/ADB
- **Tests:** 4/4 pasados

### ✅ Fase 2: Grabador de Audio
- **Estado:** Completada
- **Archivos:** `Fase2-AudioRecorder/`
- **Descripción:** Grabador de audio para llamadas usando screenrecord
- **Tests:** 8/8 pasados
- **Salida:** Archivos MP4 de 273-373 KB

### 🟡 Fase 3: Aplicación Android Nativa
- **Estado:** En progreso (compilación)
- **Archivos:** `Fase3-AndroidApp/` + `C:\Desarrollo\AndroiCallApp/`
- **Descripción:** App nativa de Android para grabación de llamadas
- **Objetivo:** Pasos 1-4 (compilar e instalar)

## 🚀 Cómo Usar

1. **Iniciar Fase 1:**
   ```powershell
   cd .\Fase1-Simulador
   python call_simulator.py
   ```

2. **Ejecutar Fase 2:**
   ```powershell
   cd .\Fase2-AudioRecorder
   python test_complete_flows.py
   ```

3. **Compilar Fase 3:**
   ```powershell
   cd ..\Fase3-AndroidApp
   # [Instalar Android Studio y compilar]
   ```

## 📝 Notas

- La documentación está centralizada en `Documentacion/`
- Los scripts ejecutables están en `Herramientas/`
- Cada fase tiene su carpeta independiente
- El proyecto de Android Studio está en: `C:\Desarrollo\AndroiCallApp`
