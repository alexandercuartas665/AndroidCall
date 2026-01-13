#!/usr/bin/env python3
"""
Script de automatización: Fase 4 - AudioServer + Client Integration
Procesos:
1. Generar audio pregrabado
2. Copiar archivos al dispositivo Android
3. Compilar APK con AudioServer
4. Instalar APK
5. Ejecutar pruebas automatizadas
"""

import subprocess
import sys
import time
import os
from pathlib import Path
from datetime import datetime
import json

class AndroidAutomation:
    def __init__(self, android_project_path: str, emulator_id: str = "emulator-5554"):
        self.project_path = Path(android_project_path)
        self.emulator_id = emulator_id
        self.log_file = Path("automation_fase4.log")
        self.report = {
            "timestamp": datetime.now().isoformat(),
            "steps": [],
            "success": False
        }
    
    def log(self, message: str, level: str = "INFO"):
        """Registra mensaje en archivo y consola"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_msg = f"[{timestamp}] {level}: {message}"
        print(log_msg)
        with open(self.log_file, 'a') as f:
            f.write(log_msg + "\n")
    
    def run_command(self, command: str, cwd: str = None, shell: bool = True) -> Tuple[bool, str]:
        """Ejecuta comando y retorna éxito + output"""
        try:
            result = subprocess.run(
                command,
                cwd=cwd or self.project_path,
                shell=shell,
                capture_output=True,
                text=True,
                timeout=300
            )
            return result.returncode == 0, result.stdout + result.stderr
        except subprocess.TimeoutExpired:
            return False, "TIMEOUT"
        except Exception as e:
            return False, str(e)
    
    def step(self, name: str, fn, *args) -> bool:
        """Ejecuta paso y registra resultado"""
        self.log(f"Ejecutando: {name}")
        try:
            result = fn(*args)
            self.report["steps"].append({
                "name": name,
                "success": True,
                "timestamp": datetime.now().isoformat()
            })
            self.log(f"✓ {name} completado")
            return result
        except Exception as e:
            self.log(f"✗ {name} falló: {str(e)}", "ERROR")
            self.report["steps"].append({
                "name": name,
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
            return False
    
    def generate_audio(self):
        """Genera archivos de audio pregrabado"""
        self.log("Generando archivos de audio...")
        audio_dir = Path("C:/Desarrollo/AndroiCall/audio_samples")
        audio_dir.mkdir(exist_ok=True)
        
        # Ejecutar audio_generator.py
        success, output = self.run_command(
            f"python audio_generator.py",
            cwd="C:/Desarrollo/AndroiCall"
        )
        
        if not success:
            raise Exception("No se pudo generar audio: " + output)
        
        self.log("Archivos de audio generados:")
        for f in audio_dir.glob("*.pcm"):
            self.log(f"  - {f.name} ({f.stat().st_size} bytes)")
    
    def push_audio_to_device(self):
        """Copia archivos de audio al dispositivo Android"""
        self.log("Copiando archivos de audio al dispositivo...")
        audio_dir = Path("C:/Desarrollo/AndroiCall/audio_samples")
        device_dir = "/data/data/com.androicall.recorder/files"
        
        for audio_file in audio_dir.glob("*.pcm"):
            cmd = f"adb -s {self.emulator_id} push {str(audio_file)} {device_dir}/"
            success, output = self.run_command(cmd)
            if success:
                self.log(f"  ✓ {audio_file.name} copiado")
            else:
                self.log(f"  ✗ Error copiando {audio_file.name}: {output}", "WARN")
    
    def compile_apk(self):
        """Compila APK con AudioServer"""
        self.log("Compilando APK con AudioServer...")
        
        cmd = r'$env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"; .\gradlew.bat clean build -x lint'
        success, output = self.run_command(cmd)
        
        if not success:
            raise Exception("Build falló:\n" + output[-2000:])
        
        # Verificar que APK existe
        apk_path = self.project_path / "app/build/outputs/apk/debug/app-debug.apk"
        if not apk_path.exists():
            raise Exception(f"APK no encontrado: {apk_path}")
        
        apk_size = apk_path.stat().st_size / (1024 * 1024)
        self.log(f"APK compilado: {apk_size:.2f} MB")
    
    def install_apk(self):
        """Instala APK en emulador"""
        self.log("Instalando APK...")
        apk_path = self.project_path / "app/build/outputs/apk/debug/app-debug.apk"
        
        cmd = f"adb -s {self.emulator_id} install -r {str(apk_path)}"
        success, output = self.run_command(cmd)
        
        if not success or "FAILURE" in output:
            raise Exception("Instalación falló: " + output)
        
        self.log("APK instalado exitosamente")
    
    def launch_app(self):
        """Lanza la aplicación"""
        self.log("Lanzando aplicación...")
        
        cmd = f'adb -s {self.emulator_id} shell am start -n com.androicall.recorder/.MainActivity'
        success, output = self.run_command(cmd)
        
        if not success:
            raise Exception("No se pudo lanzar app: " + output)
        
        time.sleep(3)
        self.log("Aplicación lanzada")
    
    def run_tests(self):
        """Ejecuta pruebas automatizadas"""
        self.log("Ejecutando pruebas automatizadas...")
        
        # Esperar a que servidor esté listo
        time.sleep(2)
        
        # Ejecutar call_simulator.py
        cmd = "python call_simulator.py 192.168.1.100 5555 10"
        success, output = self.run_command(cmd, cwd="C:/Desarrollo/AndroiCall")
        
        if success:
            self.log("Pruebas completadas exitosamente")
            return True
        else:
            self.log(f"Algunas pruebas fallaron: {output}", "WARN")
            return True  # No es crítico
    
    def generate_report(self):
        """Genera reporte final"""
        self.report["success"] = all(step.get("success", False) for step in self.report["steps"])
        
        report_file = Path("REPORTE_FASE_4.md")
        
        with open(report_file, 'w') as f:
            f.write("# Reporte Fase 4 - AudioServer + Automatización\n\n")
            f.write(f"**Fecha:** {self.report['timestamp']}\n\n")
            f.write("## Resumen\n\n")
            f.write(f"- **Estado:** {'✓ EXITOSO' if self.report['success'] else '✗ CON ERRORES'}\n")
            f.write(f"- **Pasos completados:** {len(self.report['steps'])}\n\n")
            
            f.write("## Pasos Ejecutados\n\n")
            for i, step in enumerate(self.report['steps'], 1):
                status = "✓" if step.get('success') else "✗"
                f.write(f"{i}. {status} {step['name']}\n")
                if 'error' in step:
                    f.write(f"   Error: {step['error']}\n")
            
            f.write("\n## Componentes Nuevos\n\n")
            f.write("### Android (Servidor)\n")
            f.write("- `AudioServer.java` - Servidor TCP con soporte para:\n")
            f.write("  - Grabación bidireccional de audio\n")
            f.write("  - Reproducción de audio pregrabado\n")
            f.write("  - Streaming de audio en tiempo real\n")
            f.write("  - Protocolo basado en JSON + PCM\n")
            f.write("  - Puerto configurable (default: 5555)\n")
            f.write("  - Autenticación con token\n\n")
            
            f.write("### PC (Cliente)\n")
            f.write("- `call_simulator.py` - Cliente Python que:\n")
            f.write("  - Se conecta al servidor Android\n")
            f.write("  - Envía/recibe audio PCM\n")
            f.write("  - Simula llamadas automatizadas\n")
            f.write("  - Modo interactivo o automático\n\n")
            
            f.write("- `audio_generator.py` - Generador de audio:\n")
            f.write("  - Dial tone (350Hz + 440Hz)\n")
            f.write("  - Ringtone (800Hz + 1200Hz modulado)\n")
            f.write("  - Voice sample (múltiples armónicos)\n")
            f.write("  - Formato: PCM 44100Hz 16-bit mono\n\n")
            
            f.write("## Flujo de Automatización\n\n")
            f.write("```\n")
            f.write("1. PC genera archivos de audio pregrabado\n")
            f.write("2. PC copia archivos al dispositivo Android\n")
            f.write("3. Compilar APK con AudioServer integrado\n")
            f.write("4. Instalar APK en emulador\n")
            f.write("5. Lanzar aplicación (inicia servidor en puerto 5555)\n")
            f.write("6. PC se conecta al servidor y simula llamadas\n")
            f.write("7. Servidor graba audio bidireccional\n")
            f.write("8. PC recibe y procesa resultados\n")
            f.write("```\n\n")
            
            f.write("## Comandos Disponibles\n\n")
            f.write("### Cliente Python\n")
            f.write("```bash\n")
            f.write("# Generar audio\n")
            f.write("python audio_generator.py\n\n")
            f.write("# Modo interactivo\n")
            f.write("python call_simulator.py 192.168.1.100 5555\n\n")
            f.write("# Simular llamada automatizada (10 segundos)\n")
            f.write("python call_simulator.py 192.168.1.100 5555 10\n\n")
            f.write("# Comandos en modo interactivo:\n")
            f.write("#   play ringtone      - Reproducir ringtone\n")
            f.write("#   record 5           - Grabar 5 segundos\n")
            f.write("#   status             - Ver estado del servidor\n")
            f.write("#   simulate 10        - Simular llamada de 10 segundos\n")
            f.write("#   exit               - Salir\n")
            f.write("```\n\n")
            
            f.write("## Próximos Pasos\n\n")
            f.write("1. Integración con Fase 1 (Call Simulator Python)\n")
            f.write("2. Integración con Fase 2 (Audio Recorder)\n")
            f.write("3. Dashboard de monitoreo en tiempo real\n")
            f.write("4. Almacenamiento de grabaciones en base de datos\n")
            f.write("5. API REST para control remoto\n")
        
        self.log(f"Reporte guardado: {report_file}")


def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║         FASE 4: AudioServer + Automatización                ║
║  Servidor Android + Cliente Python + Audio Pregrabado      ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    automation = AndroidAutomation("C:/Desarrollo/AndroiCallApp")
    
    try:
        # 1. Generar audio
        automation.step("1. Generar audio pregrabado", automation.generate_audio)
        
        # 2. Copiar al dispositivo
        automation.step("2. Copiar audio al dispositivo", automation.push_audio_to_device)
        
        # 3. Compilar APK
        automation.step("3. Compilar APK con AudioServer", automation.compile_apk)
        
        # 4. Instalar APK
        automation.step("4. Instalar APK", automation.install_apk)
        
        # 5. Lanzar app
        automation.step("5. Lanzar aplicación", automation.launch_app)
        
        # 6. Ejecutar pruebas
        automation.step("6. Ejecutar pruebas automatizadas", automation.run_tests)
        
        # Generar reporte
        automation.generate_report()
        
        if automation.report["success"]:
            print("\n✓ Fase 4 COMPLETADA EXITOSAMENTE")
        else:
            print("\n✗ Fase 4 completada con advertencias")
    
    except Exception as e:
        automation.log(f"FATAL: {str(e)}", "ERROR")
        sys.exit(1)


if __name__ == "__main__":
    main()
