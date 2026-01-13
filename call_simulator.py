#!/usr/bin/env python3
"""
Cliente Python para AudioServer
Protocolo: TCP + JSON + PCM Audio
Comandos: START_RECORDING, STOP_RECORDING, PLAY_AUDIO, STREAM_AUDIO, GET_STATUS
"""

import socket
import struct
import json
import time
import sys
from pathlib import Path
from typing import Tuple, Optional
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AudioServerClient:
    def __init__(self, host: str, port: int, token: str = "androicall_token"):
        self.host = host
        self.port = port
        self.token = token
        self.socket = None
        self.connected = False
        
    def connect(self) -> bool:
        """Conecta al servidor AudioServer"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            
            # Enviar token
            self._send_message(self.token)
            response = self._receive_message()
            
            if "TOKEN_ACCEPTED" in response:
                self.connected = True
                logger.info(f"Conectado a {self.host}:{self.port}")
                return True
            else:
                logger.error(f"Token rechazado: {response}")
                self.socket.close()
                return False
                
        except Exception as e:
            logger.error(f"Error conectando: {e}")
            return False
    
    def disconnect(self):
        """Desconecta del servidor"""
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
            self.connected = False
            logger.info("Desconectado")
    
    def start_recording(self, duration_seconds: int = -1, output_format: str = "MP4") -> Tuple[bool, str]:
        """
        Inicia grabación en el servidor
        :param duration_seconds: duración en segundos (-1 = indefinido)
        :param output_format: formato de salida (MP4, WAV, RAW_PCM)
        :return: (éxito, id_grabación)
        """
        command = f"START_RECORDING:{duration_seconds}:{output_format}"
        response = self._send_command(command)
        
        if "RECORDING_STARTED" in response:
            recording_id = response.split(":")[-1]
            logger.info(f"Grabación iniciada: {recording_id}")
            return True, recording_id
        else:
            logger.error(f"Error iniciando grabación: {response}")
            return False, ""
    
    def stop_recording(self) -> Tuple[bool, Optional[str], int]:
        """
        Detiene grabación
        :return: (éxito, ruta_archivo, tamaño_bytes)
        """
        response = self._send_command("STOP_RECORDING")
        
        if "RECORDING_STOPPED" in response:
            parts = response.split(":")
            file_path = parts[2] if len(parts) > 2 else ""
            file_size = int(parts[3]) if len(parts) > 3 else 0
            logger.info(f"Grabación completada: {file_path} ({file_size} bytes)")
            return True, file_path, file_size
        else:
            logger.error(f"Error deteniendo grabación: {response}")
            return False, None, 0
    
    def play_audio(self, audio_type: str = "ringtone") -> bool:
        """
        Reproduce audio pregrabado en el teléfono
        :param audio_type: tipo de audio ("ringtone", "dial", "voice")
        :return: éxito
        """
        command = f"PLAY_AUDIO:{audio_type}"
        response = self._send_command(command)
        
        if "AUDIO_PLAYING" in response:
            logger.info(f"Reproduciendo: {audio_type}")
            return True
        else:
            logger.error(f"Error reproduciendo audio: {response}")
            return False
    
    def stream_audio_file(self, file_path: str, duration_ms: int = 5000) -> bool:
        """
        Envía archivo de audio al servidor para reproducción
        :param file_path: ruta del archivo PCM (44100Hz, 16-bit, mono)
        :param duration_ms: duración máxima
        :return: éxito
        """
        try:
            # Enviar comando con duración
            command = f"STREAM_AUDIO:{duration_ms}"
            self._send_message(command)
            
            # Enviar datos de audio en chunks
            with open(file_path, 'rb') as f:
                chunk_size = 4096
                bytes_sent = 0
                start_time = time.time()
                
                while True:
                    elapsed_ms = int((time.time() - start_time) * 1000)
                    if elapsed_ms > duration_ms:
                        break
                    
                    data = f.read(chunk_size)
                    if not data:
                        break
                    
                    # Enviar tamaño del chunk + datos
                    self.socket.sendall(struct.pack('!I', len(data)))
                    self.socket.sendall(data)
                    bytes_sent += len(data)
            
            logger.info(f"Audio enviado: {bytes_sent} bytes")
            response = self._receive_message()
            return "STREAMING_COMPLETE" in response
            
        except Exception as e:
            logger.error(f"Error enviando audio: {e}")
            return False
    
    def get_status(self) -> dict:
        """Obtiene estado del servidor"""
        response = self._send_command("GET_STATUS")
        
        try:
            if "STATUS:{" in response:
                json_str = response.split("STATUS:")[1]
                return json.loads(json_str)
        except:
            pass
        
        return {}
    
    def _send_message(self, message: str):
        """Envía mensaje UTF-8"""
        encoded = message.encode('utf-8')
        self.socket.sendall(struct.pack('!H', len(encoded)) + encoded)
    
    def _receive_message(self) -> str:
        """Recibe mensaje UTF-8"""
        try:
            length_data = self.socket.recv(2)
            if not length_data:
                return ""
            length = struct.unpack('!H', length_data)[0]
            data = self.socket.recv(length)
            return data.decode('utf-8')
        except:
            return ""
    
    def _send_command(self, command: str) -> str:
        """Envía comando y recibe respuesta"""
        self._send_message(command)
        return self._receive_message()


def simulate_call(client: AudioServerClient, duration_seconds: int = 10):
    """Simula una llamada completa"""
    logger.info("=== INICIANDO SIMULACIÓN DE LLAMADA ===")
    
    # 1. Reproducir ringtone (3 segundos)
    logger.info("1. Reproduciendo ringtone...")
    client.play_audio("ringtone")
    time.sleep(3)
    
    # 2. Iniciar grabación
    logger.info("2. Iniciando grabación...")
    success, recording_id = client.start_recording(duration_seconds, "MP4")
    if not success:
        logger.error("No se pudo iniciar grabación")
        return False
    
    # 3. Reproducir audio de voz (voz simulada durante la llamada)
    logger.info("3. Reproduciendo voz durante la llamada...")
    client.play_audio("voice")
    
    # 4. Esperar duración de llamada
    logger.info(f"4. Grabando durante {duration_seconds} segundos...")
    time.sleep(duration_seconds)
    
    # 5. Detener grabación
    logger.info("5. Deteniendo grabación...")
    success, file_path, file_size = client.stop_recording()
    
    # 6. Ver estado
    logger.info("6. Estado final del servidor:")
    status = client.get_status()
    logger.info(json.dumps(status, indent=2))
    
    logger.info("=== SIMULACIÓN COMPLETADA ===")
    return success


def main():
    if len(sys.argv) < 2:
        print("Uso: python call_simulator.py <ip_telefono> [puerto] [duracion_segundos]")
        print("Ejemplo: python call_simulator.py 192.168.1.100 5555 10")
        print("\nComandos disponibles:")
        print("  play <tipo>          - Reproducir audio (ringtone/dial/voice)")
        print("  record <segundos>    - Grabar durante N segundos")
        print("  status               - Ver estado del servidor")
        sys.exit(1)
    
    host = sys.argv[1]
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 5555
    
    client = AudioServerClient(host, port)
    
    if not client.connect():
        logger.error("No se pudo conectar al servidor")
        sys.exit(1)
    
    try:
        # Modo comando directo o simulación
        if len(sys.argv) > 3:
            # Modo simulación
            duration = int(sys.argv[3])
            simulate_call(client, duration)
        else:
            # Modo interactivo
            while True:
                cmd = input("\n> ").strip().split()
                
                if not cmd:
                    continue
                
                if cmd[0] == "play" and len(cmd) > 1:
                    client.play_audio(cmd[1])
                
                elif cmd[0] == "record" and len(cmd) > 1:
                    duration = int(cmd[1])
                    success, rec_id = client.start_recording(duration, "MP4")
                    time.sleep(duration + 1)
                    success, path, size = client.stop_recording()
                
                elif cmd[0] == "status":
                    status = client.get_status()
                    logger.info(json.dumps(status, indent=2))
                
                elif cmd[0] == "simulate":
                    duration = int(cmd[1]) if len(cmd) > 1 else 10
                    simulate_call(client, duration)
                
                elif cmd[0] == "exit" or cmd[0] == "quit":
                    break
                
                else:
                    print("Comando desconocido")
    
    except KeyboardInterrupt:
        logger.info("\nInterrumpido por usuario")
    
    finally:
        client.disconnect()


if __name__ == "__main__":
    main()
