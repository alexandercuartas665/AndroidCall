#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AndroiCall - Simulador de Llamadas
Script para simular llamadas entrantes/salientes en emulador Android via telnet y ADB
"""

import socket
import time
import sys
import subprocess
import os

# Agregar ruta de Fase2 para importar audio_recorder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Fase2-AudioRecorder'))

from audio_recorder import AudioRecorder

class EmulatorController:
    def __init__(self, host='localhost', port=5554):
        self.host = host
        self.port = port
        self.socket = None
        
    def connect(self):
        """Conectar con el emulador"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            print(f"[OK] Conectado a emulador en {self.host}:{self.port}")
            
            # Leer token de autenticación
            auth_token_file = os.path.expandvars(r'%USERPROFILE%\.emulator_console_auth_token')
            try:
                with open(auth_token_file, 'r') as f:
                    token = f.read().strip()
                    print(f"[1] Autenticando...")
                    self.socket.sendall(f"auth {token}\n".encode())
                    time.sleep(0.3)
                    response = self.socket.recv(1024).decode()
                    if 'OK' in response:
                        print(f"[OK] Autenticación exitosa")
                    else:
                        print(f"[ADVERTENCIA] Respuesta inesperada: {response}")
            except FileNotFoundError:
                print(f"[ADVERTENCIA] No se encontró token, intentando sin autenticación")
            
            return True
        except Exception as e:
            print(f"[ERROR] No se pudo conectar: {e}")
            return False
    
    def send_command(self, command):
        """Enviar comando al emulador"""
        try:
            self.socket.sendall(f"{command}\n".encode())
            time.sleep(0.5)
            response = self.socket.recv(1024).decode()
            return response
        except Exception as e:
            print(f"[ERROR] Error al enviar comando: {e}")
            return None
    
    def simulate_incoming_call(self, phone_number):
        """Simular llamada entrante"""
        print(f"\n[Llamada Entrante] Simulando de: {phone_number}")
        response = self.send_command(f"gsm call {phone_number}")
        print(f"Respuesta: {response}")
        
    def accept_call(self, phone_number=None):
        """Aceptar llamada"""
        print(f"\n[Aceptar] Contestando llamada...")
        if phone_number:
            response = self.send_command(f"gsm accept {phone_number}")
        else:
            response = self.send_command("gsm list")
        print(f"Respuesta: {response}")
    
    def hangup_call(self, phone_number=None, is_outgoing=False):
        """Colgar llamada (entrante o saliente)"""
        print(f"\n[Colgar] Terminando llamada...")
        
        if is_outgoing:
            # Para llamadas salientes, usar KEYCODE_ENDCALL del emulador
            android_sdk = os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')
            adb = os.path.join(android_sdk, 'platform-tools', 'adb.exe')
            
            try:
                # KEYCODE_ENDCALL = 6
                cmd = [adb, 'shell', 'input', 'keyevent', '6']
                print(f"[Ejecutando] ADB KEYCODE_ENDCALL...")
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
                
                if result.returncode == 0:
                    print(f"[OK] Llamada colgada exitosamente")
                else:
                    print(f"[AVISO] {result.stderr.strip() if result.stderr else 'No se pudo colgar'}")
            except Exception as e:
                print(f"[ERROR] Error al colgar: {e}")
        else:
            # Para llamadas entrantes, usar gsm cancel por telnet
            if phone_number:
                response = self.send_command(f"gsm cancel {phone_number}")
            else:
                response = self.send_command("gsm list")
            print(f"Respuesta: {response}")
    
    def list_calls(self):
        """Listar llamadas activas"""
        print(f"\n[Listar] Llamadas activas:")
        response = self.send_command("gsm list")
        print(f"Respuesta: {response}")
    
    def outgoing_call(self, phone_number):
        """Simular llamada saliente usando ADB"""
        print(f"\n[Llamada Saliente] Iniciando llamada a: {phone_number}")
        print(f"================================")
        
        android_sdk = os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')
        adb = os.path.join(android_sdk, 'platform-tools', 'adb.exe')
        
        try:
            # Simular llamada saliente usando intent de Android
            cmd = [adb, 'shell', 'am', 'start', '-a', 'android.intent.action.CALL', '-d', f'tel:{phone_number}']
            print(f"[Ejecutando] Comando ADB...")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            
            if result.returncode == 0:
                print(f"[OK] Llamada saliente iniciada")
                print(f"   Numero: {phone_number}")
                print(f"   Estado: En progreso")
                print(f"")
                print(f"En el emulador deberias ver:")
                print(f"  - Pantalla de llamada activa")
                print(f"  - Numero marcado: {phone_number}")
                print(f"  - Opciones para colgar")
                print(f"")
                print(f"Usa opcion 3 para colgar esta llamada")
            else:
                print(f"[AVISO] Respuesta del emulador:")
                if result.stdout:
                    print(f"   {result.stdout.strip()}")
                if result.stderr:
                    print(f"   Error: {result.stderr.strip()}")
        except Exception as e:
            print(f"[ERROR] Error al simular llamada saliente: {e}")
    
    def disconnect(self):
        """Desconectar"""
        if self.socket:
            self.socket.close()
            print("[OK] Desconectado")

def main():
    print("=" * 50)
    print(" AndroiCall - Emulator Call Simulator")
    print("=" * 50)
    
    # Crear controlador
    controller = EmulatorController()
    
    # Conectar
    if not controller.connect():
        print("[ERROR] No se pudo conectar al emulador")
        sys.exit(1)
    
    # Variable para almacenar número actual
    current_phone = None
    call_type = None  # "incoming" o "outgoing"
    audio_recorder = None  # Controlador de audio
    
    # Menu interactivo
    while True:
        print("\n" + "=" * 50)
        print("MENU - Simulador de Llamadas")
        print("=" * 50)
        print("1. Simular LLAMADA ENTRANTE")
        print("2. Aceptar llamada")
        print("3. Colgar llamada")
        print("4. Simular LLAMADA SALIENTE")
        print("5. Listar llamadas activas")
        print("6. Descargar grabaciones")
        print("7. Salir")
        print("=" * 50)
        
        try:
            choice = input("\nSelecciona una opcion (1-7): ").strip()
        except EOFError:
            print("\n[INFO] Saliendo...")
            controller.disconnect()
            break
        
        if choice == "1":
            try:
                phone = input("Ingresa numero de telefono (ej: 5551234567): ").strip()
                if phone:
                    controller.simulate_incoming_call(phone)
                    current_phone = phone
                    call_type = "incoming"
                    # Iniciar grabación automática
                    audio_recorder = AudioRecorder(phone_number=phone)
                    audio_recorder.start_recording()
                else:
                    print("[ERROR] Numero invalido")
            except EOFError:
                print("\n[INFO] Saliendo...")
                controller.disconnect()
                break
        
        elif choice == "2":
            if current_phone:
                controller.accept_call(current_phone)
            else:
                print("[ERROR] Primero simula una llamada entrante")
        
        elif choice == "3":
            if current_phone:
                is_outgoing = (call_type == "outgoing")
                controller.hangup_call(current_phone, is_outgoing=is_outgoing)
                # Detener grabación
                if audio_recorder:
                    audio_recorder.stop_recording()
                current_phone = None
                call_type = None
            else:
                print("[ERROR] Primero simula una llamada")
        
        elif choice == "4":
            try:
                phone = input("Ingresa numero para llamada saliente (ej: 5551234567): ").strip()
                if phone:
                    controller.outgoing_call(phone)
                    current_phone = phone
                    call_type = "outgoing"
                    # Iniciar grabación automática
                    audio_recorder = AudioRecorder(phone_number=phone)
                    audio_recorder.start_recording()
                else:
                    print("[ERROR] Numero invalido")
            except EOFError:
                print("\n[INFO] Saliendo...")
                controller.disconnect()
                break
        
        elif choice == "5":
            controller.list_calls()
        
        elif choice == "6":
            if audio_recorder:
                audio_recorder.list_recordings()
                try:
                    download = input("\n¿Descargar grabaciones? (s/n): ").strip().lower()
                    if download == 's':
                        audio_recorder.pull_recording()
                except EOFError:
                    # Si no hay entrada (test), no descargar
                    pass
            else:
                print("[ADVERTENCIA] No hay grabaciones aún")
        
        elif choice == "7":
            print("\n[INFO] Saliendo...")
            controller.disconnect()
            break
        
        else:
            print("[ERROR] Opcion invalida")

if __name__ == "__main__":
    main()
