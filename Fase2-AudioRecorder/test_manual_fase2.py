#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test Manual Fase 2: Prueba de grabación de llamada completa
Simula: Llamada entrante → Aceptar → Colgar → Descargar
"""

import time
import sys
import os

# Agregar ruta de Fase1 al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Fase1-Simulador'))

def main():
    print("=" * 70)
    print("TEST MANUAL FASE 2: GRABACIÓN DE LLAMADA COMPLETA")
    print("=" * 70)
    print()
    
    # Importar módulos
    print("[1/6] Importando módulos...")
    try:
        from call_simulator import EmulatorController
        from audio_recorder import AudioRecorder
        print("[✓] Módulos importados correctamente")
    except Exception as e:
        print(f"[✗] Error al importar: {e}")
        return False
    
    print()
    
    # Conectar al emulador
    print("[2/6] Conectando al emulador...")
    controller = EmulatorController()
    if not controller.connect():
        print("[✗] No se pudo conectar al emulador")
        return False
    print("[✓] Conectado correctamente")
    
    print()
    
    # Simular llamada entrante
    print("[3/6] Simulando llamada entrante...")
    phone_number = "5551234567"
    print(f"  Número: {phone_number}")
    
    # Iniciar grabación
    recorder = AudioRecorder(phone_number=phone_number)
    if not recorder.start_recording():
        print("[⚠] Advertencia al iniciar grabación, continuando...")
    else:
        print("[✓] Grabación iniciada")
    
    # Simular llamada
    controller.simulate_incoming_call(phone_number)
    time.sleep(1)
    
    print()
    
    # Aceptar llamada
    print("[4/6] Aceptando llamada...")
    controller.accept_call(phone_number)
    time.sleep(1)
    print("[✓] Llamada aceptada")
    
    print()
    
    # Simular duración de llamada
    print("[5/6] Simulando duración de llamada...")
    print("  Grabando... 5 segundos")
    for i in range(5, 0, -1):
        print(f"    {i}...", end=" ", flush=True)
        time.sleep(1)
    print("[✓] Tiempo simulado")
    
    print()
    
    # Colgar llamada
    print("[6/6] Colgando llamada...")
    controller.hangup_call(phone_number, is_outgoing=False)
    
    # Detener grabación
    if not recorder.stop_recording():
        print("[⚠] Advertencia al detener grabación")
    else:
        print("[✓] Grabación detenida")
    
    print()
    
    # Descargar grabación
    print("=" * 70)
    print("DESCARGANDO GRABACIÓN")
    print("=" * 70)
    
    if os.path.exists("/sdcard/Calls/Recordings"):
        print("[INFO] Listando grabaciones en emulador...")
        recorder.list_recordings()
    
    print()
    print("[DESCARGANDO] Archivo de grabación...")
    downloaded = recorder.pull_recording()
    
    if downloaded:
        print()
        print("=" * 70)
        print("[✓] PRUEBA EXITOSA")
        print("=" * 70)
        print()
        print(f"Archivo descargado en: {downloaded}")
        print()
        print("PRÓXIMOS PASOS:")
        print("1. Reproducir el archivo con VLC o Windows Media Player")
        print("2. Verificar que contiene video + audio de la llamada")
        print("3. Celebrar el éxito 🎉")
        print()
        return True
    else:
        print()
        print("=" * 70)
        print("[✗] FALLA AL DESCARGAR")
        print("=" * 70)
        print()
        print("Posibles problemas:")
        print("1. screenrecord en emulador (verificar con: adb shell screenrecord --help)")
        print("2. Directorio de almacenamiento")
        print("3. Permisos de escritura")
        print()
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n[⚠] Prueba cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n[✗] Error inesperado: {e}")
        sys.exit(1)
