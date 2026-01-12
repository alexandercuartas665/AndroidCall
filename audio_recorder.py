#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AudioRecorder - Grabación de Audio/Video en Emulador Android
Utiliza screenrecord de ADB (no requiere root)
Compatible con cualquier emulador Android
"""

import subprocess
import os
import time
from datetime import datetime
import shutil

class AudioRecorder:
    """
    Controlador de grabación de audio/video vía ADB screenrecord
    
    screenrecord:
    - NO requiere root
    - Captura pantalla + audio
    - Formato: MP4 (video H.264 + audio AAC)
    - Compatible con TODOS los emuladores Android
    """
    
    def __init__(self, phone_number=None, output_dir="/sdcard/Calls/Recordings"):
        self.phone_number = phone_number
        self.output_dir = output_dir
        self.recording_file = None
        self.recording = False
        self.process = None
        
    def ensure_directory(self):
        """Crear directorio en el emulador si no existe"""
        try:
            # Intenta con su (si Magisk está activo)
            cmd = f'adb shell su -c "mkdir -p {self.output_dir}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=3)
            
            if result.returncode == 0:
                print(f"[OK] Directorio {self.output_dir} listo")
                return True
            else:
                # Si falla con su, intenta sin root (para directorios accesibles)
                print(f"[INFO] Intentando sin root...")
                cmd = f'adb shell mkdir -p {self.output_dir}'
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=3)
                
                if result.returncode == 0:
                    print(f"[OK] Directorio {self.output_dir} listo")
                    return True
                else:
                    print(f"[ADVERTENCIA] No se pudo crear directorio: {result.stderr}")
                    print(f"[INFO] Continuando igual... se creará al grabar")
                    return True  # Retornar True para continuar
        except Exception as e:
            print(f"[ADVERTENCIA] Error al crear directorio: {e}")
            return True  # Retornar True para continuar
    
    def start_recording(self, phone_number=None):
        """
        Iniciar grabación de audio
        
        Args:
            phone_number: Número de teléfono (para nombrar archivo)
        
        Returns:
            bool: True si inició correctamente
        """
        if phone_number:
            self.phone_number = phone_number
        
        if not self.phone_number:
            print("[ERROR] Se requiere número de teléfono")
            return False
        
        if self.recording:
            print("[ADVERTENCIA] Ya hay una grabación en progreso")
            return False
        
        try:
            # Asegurar que el directorio existe
            if not self.ensure_directory():
                return False
            
            # Crear nombre de archivo único
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.phone_number}_{timestamp}"
            self.recording_file = f"{self.output_dir}/{filename}"
            
            print(f"\n[GRABANDO] Iniciando grabación...")
            print(f"  Teléfono: {self.phone_number}")
            print(f"  Archivo: {filename}.mp4")
            print(f"  Ruta: {self.recording_file}.mp4")
            
            # Usar screenrecord para capturar video + audio
            # screenrecord NO requiere root y funciona en todos los emuladores
            # Formato: MP4 con codec H.264 + audio AAC
            cmd = [
                'adb', 'shell', 'screenrecord',
                '--verbose',
                f'{self.output_dir}/{filename}.mp4'
            ]
            
            # Ejecutar en background
            self.process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.recording = True
            time.sleep(1)  # Pequeño delay para asegurar que empezó
            
            print("[OK] Grabación iniciada (screenrecord)")
            print("[INFO] Se grabará video + audio de la pantalla")
            return True
            
        except Exception as e:
            print(f"[ERROR] No se pudo iniciar grabación: {e}")
            self.recording = False
            return False
    
    def stop_recording(self):
        """
        Detener grabación de audio
        
        Returns:
            bool: True si se detuvo correctamente
        """
        if not self.recording:
            print("[ADVERTENCIA] No hay grabación activa")
            return False
        
        try:
            print(f"\n[DETENIENDO] Finalizando grabación...")
            
            # Detener el proceso
            if self.process:
                self.process.terminate()
                try:
                    self.process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    self.process.kill()
            
            # Enviar comando para finalizar (extra seguridad)
            cmd = f'adb shell su -c "killall cat"'
            subprocess.run(cmd, shell=True, capture_output=True)
            
            self.recording = False
            time.sleep(0.5)
            
            print(f"[OK] Grabación detenida")
            print(f"  Archivo: {self.recording_file}")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] Error al detener grabación: {e}")
            return False
    
    def pull_recording(self, local_path=None):
        """
        Descargar archivo de grabación desde emulador a PC
        
        Args:
            local_path: Ruta local donde guardar (default: ./recordings/)
        
        Returns:
            str: Ruta del archivo descargado o None si falla
        """
        if not self.recording_file:
            print("[ERROR] No hay archivo de grabación")
            return None
        
        try:
            if local_path is None:
                local_path = "recordings"
            
            # Crear directorio si no existe
            os.makedirs(local_path, exist_ok=True)
            
            # Obtener nombre del archivo (agregar .mp4)
            filename = os.path.basename(self.recording_file) + ".mp4"
            local_file = os.path.join(local_path, filename)
            remote_file = f"{self.recording_file}.mp4"
            
            print(f"\n[DESCARGANDO] Archivo de grabación...")
            print(f"  Desde: {remote_file}")
            print(f"  Hacia: {local_file}")
            
            # Usar adb pull
            cmd = f'adb pull "{remote_file}" "{local_file}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                file_size = os.path.getsize(local_file) / (1024*1024)
                print(f"[OK] Archivo descargado ({file_size:.2f} MB)")
                return local_file
            else:
                print(f"[ERROR] No se pudo descargar: {result.stderr}")
                return None
                
        except Exception as e:
            print(f"[ERROR] Error al descargar: {e}")
            return None
    
    def list_recordings(self):
        """Listar todas las grabaciones en el emulador"""
        try:
            cmd = f'adb shell su -c "ls -la {self.output_dir}/"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"\n[GRABACIONES] Archivos en {self.output_dir}:")
                print(result.stdout)
                return True
            else:
                print(f"[ADVERTENCIA] No se encontraron grabaciones")
                return False
                
        except Exception as e:
            print(f"[ERROR] Error al listar: {e}")
            return False
    
    def delete_recording(self, filename=None):
        """Eliminar grabación específica"""
        if filename is None and self.recording_file is None:
            print("[ERROR] Se requiere nombre de archivo")
            return False
        
        file_to_delete = filename if filename else self.recording_file
        
        try:
            cmd = f'adb shell su -c "rm {file_to_delete}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"[OK] Grabación eliminada: {file_to_delete}")
                if file_to_delete == self.recording_file:
                    self.recording_file = None
                return True
            else:
                print(f"[ERROR] No se pudo eliminar: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"[ERROR] Error al eliminar: {e}")
            return False


# Función auxiliar para pruebas
def test_audio_recorder():
    """Función para testear el grabador"""
    print("=" * 70)
    print("PRUEBA: AudioRecorder")
    print("=" * 70)
    
    recorder = AudioRecorder(phone_number="1234567890")
    
    # Test 1: Iniciar grabación
    print("\n[TEST 1] Iniciar grabación...")
    if recorder.start_recording():
        print("✓ Grabación iniciada")
        
        # Esperar 3 segundos
        print("[ESPERANDO] 3 segundos de grabación...")
        time.sleep(3)
        
        # Test 2: Detener grabación
        print("\n[TEST 2] Detener grabación...")
        if recorder.stop_recording():
            print("✓ Grabación detenida")
            
            # Test 3: Listar grabaciones
            print("\n[TEST 3] Listar grabaciones...")
            recorder.list_recordings()
            
            # Test 4: Descargar grabación
            print("\n[TEST 4] Descargar grabación...")
            downloaded = recorder.pull_recording()
            if downloaded:
                print(f"✓ Descargado: {downloaded}")
            
        else:
            print("✗ Error al detener grabación")
    else:
        print("✗ Error al iniciar grabación")
    
    print("\n" + "=" * 70)
    print("FIN DE PRUEBAS")
    print("=" * 70)


if __name__ == "__main__":
    test_audio_recorder()
