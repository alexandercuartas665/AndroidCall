#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AndroiCall - Main Menu
Script central para acceder a todas las funcionalidades
"""

import subprocess
import os
import sys
import time

class AndroiCallMainMenu:
    def __init__(self):
        self.project_root = r'c:\Desarrollo\AndroiCall'
        self.fase1_dir = os.path.join(self.project_root, 'Fase1-Simulador')
        self.fase2_dir = os.path.join(self.project_root, 'Fase2-AudioRecorder')
        self.audio_dir = os.path.join(self.project_root, 'audio')
        
        # Agregar rutas al path
        sys.path.insert(0, self.fase1_dir)
        sys.path.insert(0, self.fase2_dir)
        
    def clear_screen(self):
        """Limpiar pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_banner(self):
        """Mostrar banner principal"""
        print("""
        ╔══════════════════════════════════════════════════════╗
        ║                                                      ║
        ║              🎙️  AndroiCall Project  🎙️             ║
        ║         Android Emulator Call & Audio Capture        ║
        ║                                                      ║
        ║            Version 1.0 - Fase 1 Completada          ║
        ║                                                      ║
        ╚══════════════════════════════════════════════════════╝
        """)
    
    def show_status(self):
        """Mostrar estado del sistema"""
        print("\n📊 ESTADO DEL SISTEMA")
        print("=" * 50)
        
        android_sdk = os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')
        adb = os.path.join(android_sdk, 'platform-tools', 'adb.exe')
        
        # Verificar ADB
        if os.path.exists(adb):
            print("✅ ADB: Instalado")
            try:
                result = subprocess.run([adb, 'devices'], 
                                      capture_output=True, 
                                      text=True, 
                                      timeout=5)
                if 'emulator' in result.stdout:
                    print("✅ Emulador: Conectado")
                else:
                    print("⚠️  Emulador: No conectado (inicia desde Android Studio)")
            except:
                print("⚠️  Emulador: No alcanzable")
        else:
            print("❌ ADB: No encontrado")
        
        # Verificar carpeta de audio
        if os.path.exists(self.audio_dir):
            count = len(os.listdir(self.audio_dir))
            print(f"✅ Carpeta Audio: {self.audio_dir} ({count} archivos)")
        else:
            print(f"❌ Carpeta Audio: No existe")
        
        print("=" * 50)
    
    def run_call_simulator(self):
        """Ejecutar simulador de llamadas"""
        print("\n🎙️  SIMULADOR DE LLAMADAS")
        print("=" * 50)
        try:
            subprocess.run([sys.executable, os.path.join(self.fase1_dir, 'call_simulator.py')])
        except Exception as e:
            print(f"Error: {e}")
        input("\nPresiona Enter para volver al menú...")
    
    def run_audio_manager(self):
        """Ejecutar gestor de audio"""
        print("\n🎵 GESTOR DE AUDIO")
        print("=" * 50)
        try:
            subprocess.run([sys.executable, os.path.join(self.fase2_dir, 'audio_manager.py')])
        except Exception as e:
            print(f"Error: {e}")
        input("\nPresiona Enter para volver al menú...")
    
    def start_emulator(self):
        """Iniciar emulador"""
        print("\n📱 INICIAR EMULADOR")
        print("=" * 50)
        print("Abre Android Studio y:")
        print("1. Device Manager (esquina superior derecha)")
        print("2. Haz clic en el Play button (▶) en tu AVD")
        print("3. Espera 2-3 minutos a que cargue")
        print("\nO ejecuta el script:")
        print(f"  cd {self.project_root}\\scripts")
        print("  cmd /c start_emulator.bat")
        input("\nPresiona Enter cuando el emulador esté listo...")
    
    def verify_installation(self):
        """Verificar instalación"""
        print("\n✅ VERIFICAR INSTALACIÓN")
        print("=" * 50)
        
        checks = []
        
        # Java
        try:
            result = subprocess.run(['java', '-version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            checks.append(("Java 17", "✅" if "17" in result.stderr else "⚠️"))
        except:
            checks.append(("Java 17", "❌"))
        
        # Android SDK
        android_sdk = os.path.expandvars(r'%LOCALAPPDATA%\Android\Sdk')
        checks.append(("Android SDK", "✅" if os.path.exists(android_sdk) else "❌"))
        
        # ADB
        adb = os.path.join(android_sdk, 'platform-tools', 'adb.exe')
        checks.append(("ADB", "✅" if os.path.exists(adb) else "❌"))
        
        # Python
        try:
            result = subprocess.run([sys.executable, '--version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            checks.append(("Python 3", "✅" if "3" in result.stdout or "3" in result.stderr else "⚠️"))
        except:
            checks.append(("Python 3", "❌"))
        
        # Proyecto
        checks.append(("Proyecto", "✅" if os.path.exists(self.project_root) else "❌"))
        
        print("\nComponentes Instalados:")
        for item, status in checks:
            print(f"  {status} {item}")
        
        input("\nPresiona Enter para volver...")
    
    def show_documentation(self):
        """Mostrar documentación"""
        print("\n📚 DOCUMENTACIÓN")
        print("=" * 50)
        print("\nArchivos disponibles:\n")
        print("1. README.md - Guía de uso principal")
        print("2. RESUMEN_FASE1.md - Resumen de lo completado")
        print("3. MAGISK_ROOTING_GUIDE.md - Cómo rootear para captura de audio")
        print("\nVolver al menú principal")
        input("\nPresiona Enter...")
    
    def main(self):
        """Loop principal del menú"""
        while True:
            self.clear_screen()
            self.show_banner()
            self.show_status()
            
            print("\n📋 MENU PRINCIPAL")
            print("=" * 50)
            print("1. 🎙️  Simulador de Llamadas")
            print("2. 🎵 Gestor de Audio")
            print("3. 📱 Iniciar Emulador")
            print("4. ✅ Verificar Instalación")
            print("5. 📚 Documentación")
            print("6. 🚪 Salir")
            print("=" * 50)
            
            choice = input("\nSelecciona una opción (1-6): ").strip()
            
            if choice == "1":
                self.clear_screen()
                self.run_call_simulator()
            elif choice == "2":
                self.clear_screen()
                self.run_audio_manager()
            elif choice == "3":
                self.clear_screen()
                self.start_emulator()
            elif choice == "4":
                self.clear_screen()
                self.verify_installation()
            elif choice == "5":
                self.clear_screen()
                self.show_documentation()
            elif choice == "6":
                print("\n👋 Hasta luego!")
                break
            else:
                print("\n❌ Opción no válida")
                input("Presiona Enter para intentar de nuevo...")

if __name__ == "__main__":
    menu = AndroiCallMainMenu()
    menu.main()
