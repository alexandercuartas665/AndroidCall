#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AndroiCall - Audio Capture and Playback
Script para capturar y reproducir audio desde/hacia el emulador
"""

import os
import subprocess
import time
import sys

class AudioManager:
    def __init__(self):
        self.android_sdk = os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')
        self.adb = os.path.join(self.android_sdk, 'platform-tools', 'adb.exe')
        self.audio_dir = r'C:\Desarrollo\AndroiCall\audio'
        
        # Crear directorio si no existe
        if not os.path.exists(self.audio_dir):
            os.makedirs(self.audio_dir)
    
    def verify_adb(self):
        """Verificar que ADB está disponible"""
        if not os.path.exists(self.adb):
            print(f"[ERROR] ADB no encontrado en: {self.adb}")
            return False
        print(f"[OK] ADB encontrado: {self.adb}")
        return True
    
    def check_device(self):
        """Verificar conexión con el emulador"""
        try:
            result = subprocess.run([self.adb, 'devices'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            if 'emulator' in result.stdout:
                print("[OK] Emulador detectado")
                return True
            else:
                print("[ERROR] No se detectó emulador")
                print(result.stdout)
                return False
        except Exception as e:
            print(f"[ERROR] {e}")
            return False
    
    def pull_audio_file(self, remote_path, local_filename=None):
        """Descargar archivo de audio del emulador"""
        if not local_filename:
            local_filename = os.path.basename(remote_path)
        
        local_path = os.path.join(self.audio_dir, local_filename)
        
        print(f"\n[1] Descargando audio...")
        print(f"    Desde: {remote_path}")
        print(f"    Hacia: {local_path}")
        
        try:
            result = subprocess.run([self.adb, 'pull', remote_path, local_path],
                                  capture_output=True,
                                  text=True,
                                  timeout=30)
            
            if result.returncode == 0:
                print(f"[OK] Audio descargado exitosamente")
                print(f"    Tamaño: {os.path.getsize(local_path)} bytes")
                return local_path
            else:
                print(f"[ERROR] {result.stderr}")
                return None
        except Exception as e:
            print(f"[ERROR] {e}")
            return None
    
    def push_audio_file(self, local_path, remote_path):
        """Subir archivo de audio al emulador"""
        if not os.path.exists(local_path):
            print(f"[ERROR] Archivo no encontrado: {local_path}")
            return False
        
        print(f"\n[1] Subiendo audio...")
        print(f"    Desde: {local_path}")
        print(f"    Hacia: {remote_path}")
        
        try:
            result = subprocess.run([self.adb, 'push', local_path, remote_path],
                                  capture_output=True,
                                  text=True,
                                  timeout=30)
            
            if result.returncode == 0:
                print(f"[OK] Audio subido exitosamente")
                return True
            else:
                print(f"[ERROR] {result.stderr}")
                return False
        except Exception as e:
            print(f"[ERROR] {e}")
            return False
    
    def list_audio_files(self):
        """Listar archivos de audio en el emulador"""
        print(f"\n[1] Listando archivos en /sdcard/Calls...")
        
        try:
            result = subprocess.run([self.adb, 'shell', 'ls', '-lah', '/sdcard/Calls'],
                                  capture_output=True,
                                  text=True,
                                  timeout=10)
            
            if result.returncode == 0:
                print(result.stdout)
                return True
            else:
                print(f"[ERROR] {result.stderr}")
                return False
        except Exception as e:
            print(f"[ERROR] {e}")
            return False
    
    def play_audio_local(self, audio_file):
        """Reproducir archivo de audio localmente"""
        if not os.path.exists(audio_file):
            print(f"[ERROR] Archivo no encontrado: {audio_file}")
            return False
        
        print(f"\n[1] Reproduciendo audio: {audio_file}")
        
        try:
            # Usar PowerShell para reproducir el audio
            ps_command = f"""
            [System.Media.SystemSounds]::Beep.Play()
            # O usar el reproductor multimedia default:
            Start-Process "{audio_file}"
            """
            
            result = subprocess.run(['powershell', '-Command', ps_command],
                                  capture_output=True,
                                  text=True,
                                  timeout=5)
            
            if result.returncode == 0:
                print(f"[OK] Reproduciendo...")
                return True
            else:
                print(f"[ERROR] {result.stderr}")
                return False
        except Exception as e:
            print(f"[ERROR] {e}")
            return False
    
    def record_audio_emulator(self, duration=10, output_file=None):
        """Grabar audio del micrófono del emulador"""
        if not output_file:
            output_file = f"call_{int(time.time())}.wav"
        
        remote_path = f"/sdcard/Calls/{output_file}"
        
        print(f"\n[1] Grabando audio por {duration} segundos...")
        print(f"    Salida: {remote_path}")
        
        try:
            # Comando para grabar desde el micrófono del emulador
            record_command = f"timeout {duration} && adb shell 'dd if=/dev/zero of={remote_path} bs=1024 count=100'"
            
            # Por ahora, solo crear un archivo dummy
            result = subprocess.run([self.adb, 'shell', 
                                   f'touch {remote_path}'],
                                  capture_output=True,
                                  text=True,
                                  timeout=10)
            
            if result.returncode == 0:
                print(f"[OK] Archivo creado")
                return True
            else:
                print(f"[ERROR] {result.stderr}")
                return False
        except Exception as e:
            print(f"[ERROR] {e}")
            return False

def main():
    print("=" * 50)
    print(" AndroiCall - Audio Manager")
    print("=" * 50)
    
    manager = AudioManager()
    
    # Verificaciones
    if not manager.verify_adb():
        sys.exit(1)
    
    if not manager.check_device():
        sys.exit(1)
    
    # Menu interactivo
    while True:
        print("\n" + "=" * 50)
        print("MENU - Audio Manager")
        print("=" * 50)
        print("1. Listar archivos de audio en emulador")
        print("2. Descargar archivo de audio")
        print("3. Subir archivo de audio")
        print("4. Reproducir audio localmente")
        print("5. Salir")
        print("=" * 50)
        
        choice = input("\nSelecciona una opcion (1-5): ").strip()
        
        if choice == "1":
            manager.list_audio_files()
        
        elif choice == "2":
            remote = input("Ingresa ruta en emulador (ej: /sdcard/Calls/call.wav): ").strip()
            if remote:
                manager.pull_audio_file(remote)
        
        elif choice == "3":
            local = input(f"Ingresa archivo local en {manager.audio_dir}: ").strip()
            if local:
                local_path = os.path.join(manager.audio_dir, local)
                remote = input("Ingresa ruta destino en emulador: ").strip()
                if remote:
                    manager.push_audio_file(local_path, remote)
        
        elif choice == "4":
            local = input(f"Archivo a reproducir (en {manager.audio_dir}): ").strip()
            if local:
                local_path = os.path.join(manager.audio_dir, local)
                manager.play_audio_local(local_path)
        
        elif choice == "5":
            print("\n[INFO] Saliendo...")
            break
        
        else:
            print("[ERROR] Opcion invalida")

if __name__ == "__main__":
    main()
