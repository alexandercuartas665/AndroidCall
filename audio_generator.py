#!/usr/bin/env python3
"""
Generador de audio pregrabado para el cliente AudioServer
Genera archivos PCM 44100Hz 16-bit mono
"""

import numpy as np
import wave
import os
from pathlib import Path

class AudioGenerator:
    SAMPLE_RATE = 44100
    DURATION = 3  # segundos
    
    @staticmethod
    def generate_sine_tone(frequency: float, duration: float, sample_rate: int = 44100) -> np.ndarray:
        """Genera onda sinusoidal a frecuencia específica"""
        samples = np.arange(sample_rate * duration)
        wave_data = np.sin(2 * np.pi * frequency * samples / sample_rate)
        return (wave_data * 32767).astype(np.int16)
    
    @staticmethod
    def generate_dial_tone(duration: float = 3, sample_rate: int = 44100) -> np.ndarray:
        """
        Genera tono de marcado (DTMF)
        Combinación de 350 Hz + 440 Hz
        """
        samples = np.arange(sample_rate * duration)
        
        # Frecuencias DTMF
        f1 = 350  # Hz
        f2 = 440  # Hz
        
        tone1 = np.sin(2 * np.pi * f1 * samples / sample_rate)
        tone2 = np.sin(2 * np.pi * f2 * samples / sample_rate)
        
        combined = (tone1 + tone2) / 2  # Mezclar
        return (combined * 32767 * 0.8).astype(np.int16)  # 80% amplitud para evitar clipping
    
    @staticmethod
    def generate_ringtone(duration: float = 3, sample_rate: int = 44100) -> np.ndarray:
        """
        Genera ringtone (timbre de teléfono)
        Frecuencias: 800 Hz + 1200 Hz con modulación
        """
        samples = np.arange(sample_rate * duration)
        
        f1 = 800   # Hz
        f2 = 1200  # Hz
        
        tone1 = np.sin(2 * np.pi * f1 * samples / sample_rate)
        tone2 = np.sin(2 * np.pi * f2 * samples / sample_rate)
        
        # Modulación: encendido/apagado cada 500ms
        envelope = np.where((samples // (sample_rate // 2)) % 2 == 0, 1, 0.7)
        
        combined = ((tone1 + tone2) / 2) * envelope
        return (combined * 32767 * 0.7).astype(np.int16)
    
    @staticmethod
    def generate_voice_sample(duration: float = 3, sample_rate: int = 44100) -> np.ndarray:
        """
        Genera muestra de voz sintética
        Combinación de múltiples frecuencias con envolvente
        """
        samples = np.arange(sample_rate * duration)
        
        # Múltiples armónicos para simular voz
        frequencies = [150, 300, 450, 600, 750]
        voice = np.zeros(len(samples))
        
        for i, freq in enumerate(frequencies):
            amplitude = 1 / (i + 1)  # Amplitud decrece para armónicos
            voice += amplitude * np.sin(2 * np.pi * freq * samples / sample_rate)
        
        # Envolvente: modulación lenta
        envelope = 0.5 + 0.5 * np.sin(2 * np.pi * 2 * samples / sample_rate)
        
        combined = (voice / len(frequencies)) * envelope
        return (combined * 32767 * 0.6).astype(np.int16)
    
    @staticmethod
    def save_pcm(audio_data: np.ndarray, filename: str, sample_rate: int = 44100):
        """Guarda array numpy como archivo PCM raw 16-bit"""
        audio_bytes = audio_data.tobytes()
        with open(filename, 'wb') as f:
            f.write(audio_bytes)
        print(f"Guardado: {filename} ({len(audio_bytes)} bytes)")
    
    @staticmethod
    def save_wav(audio_data: np.ndarray, filename: str, sample_rate: int = 44100):
        """Guarda array numpy como archivo WAV"""
        with wave.open(filename, 'w') as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(audio_data.tobytes())
        print(f"Guardado: {filename}")


def main():
    output_dir = Path("C:/Desarrollo/AndroiCall/audio_samples")
    output_dir.mkdir(exist_ok=True)
    
    print("Generando archivos de audio pregrabado...")
    print(f"Sample rate: {AudioGenerator.SAMPLE_RATE} Hz")
    print(f"Duración: {AudioGenerator.DURATION} segundos")
    print(f"Directorio: {output_dir}\n")
    
    # 1. Dial tone
    print("1. Generando dial tone...")
    dial_tone = AudioGenerator.generate_dial_tone(AudioGenerator.DURATION)
    AudioGenerator.save_pcm(dial_tone, str(output_dir / "dial_tone_44100.pcm"))
    AudioGenerator.save_wav(dial_tone, str(output_dir / "dial_tone_44100.wav"))
    
    # 2. Ringtone
    print("\n2. Generando ringtone...")
    ringtone = AudioGenerator.generate_ringtone(AudioGenerator.DURATION)
    AudioGenerator.save_pcm(ringtone, str(output_dir / "ringtone_44100.pcm"))
    AudioGenerator.save_wav(ringtone, str(output_dir / "ringtone_44100.wav"))
    
    # 3. Voice sample
    print("\n3. Generando voice sample...")
    voice = AudioGenerator.generate_voice_sample(AudioGenerator.DURATION)
    AudioGenerator.save_pcm(voice, str(output_dir / "voice_sample_44100.pcm"))
    AudioGenerator.save_wav(voice, str(output_dir / "voice_sample_44100.wav"))
    
    print("\n✓ Archivos generados exitosamente")
    print(f"\nArchivos disponibles en: {output_dir}")
    print("  - dial_tone_44100.pcm")
    print("  - ringtone_44100.pcm")
    print("  - voice_sample_44100.pcm")
    print("\nCopiar estos archivos a /data/data/com.androicall.recorder/files/ en el dispositivo Android")


if __name__ == "__main__":
    main()
