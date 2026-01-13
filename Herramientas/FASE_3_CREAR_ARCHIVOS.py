#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Fase 3 - Generador de archivos para CallRecorder App
Crea la estructura completa de la aplicación Android
"""

import os
import sys

def create_file(path, content):
    """Crear archivo con contenido"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[✓] Creado: {path}")

def main():
    base_path = "c:\\Desarrollo\\AndroiCallApp"
    
    if not os.path.exists(base_path):
        print(f"[ERROR] Proyecto Android no encontrado en: {base_path}")
        print("[INFO] Por favor crea el proyecto en Android Studio primero")
        print("[INFO] Ejecuta: FASE_3_CREAR_PROYECTO.bat")
        return False
    
    print("=" * 70)
    print("GENERADOR DE ARCHIVOS - FASE 3 CallRecorder")
    print("=" * 70)
    print()
    
    # CallRecorder.java
    callrecorder_java = '''package com.androicall.recorder;

import android.content.Context;
import android.media.MediaRecorder;
import java.io.File;
import java.io.IOException;

public class CallRecorder {
    private MediaRecorder mediaRecorder;
    private String recordingPath;
    private boolean isRecording = false;
    
    public CallRecorder(Context context) {
        // Constructor
    }
    
    public void startRecording(String phoneNumber) {
        try {
            // Crear nombre del archivo
            String timestamp = java.text.SimpleDateFormat
                .getInstance()
                .format(new java.util.Date());
            
            recordingPath = "/sdcard/AndroiCall/Recordings/" + 
                          phoneNumber + "_" + timestamp + ".m4a";
            
            // Crear directorio
            new File(recordingPath).getParentFile().mkdirs();
            
            // Configurar MediaRecorder
            mediaRecorder = new MediaRecorder();
            mediaRecorder.setAudioSource(MediaRecorder.AudioSource.MIC);
            mediaRecorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
            mediaRecorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
            mediaRecorder.setAudioSamplingRate(44100);
            mediaRecorder.setAudioBitRate(192000);
            mediaRecorder.setOutputFile(recordingPath);
            
            mediaRecorder.prepare();
            mediaRecorder.start();
            
            isRecording = true;
            
            android.util.Log.d("CallRecorder", "Grabación iniciada: " + recordingPath);
            
        } catch (IOException e) {
            android.util.Log.e("CallRecorder", "Error al grabar: " + e.getMessage());
        }
    }
    
    public void stopRecording() {
        if (isRecording && mediaRecorder != null) {
            try {
                mediaRecorder.stop();
                mediaRecorder.release();
                mediaRecorder = null;
                isRecording = false;
                
                android.util.Log.d("CallRecorder", "Grabación detenida");
                
            } catch (Exception e) {
                android.util.Log.e("CallRecorder", "Error al detener: " + e.getMessage());
            }
        }
    }
    
    public boolean isRecording() {
        return isRecording;
    }
    
    public String getRecordingPath() {
        return recordingPath;
    }
}
'''
    
    # CallReceiver.java
    callreceiver_java = '''package com.androicall.recorder;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.telephony.TelephonyManager;
import android.util.Log;

public class CallReceiver extends BroadcastReceiver {
    private static CallRecorder callRecorder;
    private static String lastNumber = "";
    
    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent.getAction();
        
        if (TelephonyManager.ACTION_PHONE_STATE_CHANGED.equals(action)) {
            String state = intent.getStringExtra(TelephonyManager.EXTRA_STATE);
            String incomingNumber = intent.getStringExtra(TelephonyManager.EXTRA_INCOMING_NUMBER);
            
            if (TelephonyManager.EXTRA_STATE_RINGING.equals(state)) {
                // Llamada entrante
                lastNumber = incomingNumber;
                startRecording(context, incomingNumber);
                
            } else if (TelephonyManager.EXTRA_STATE_OFFHOOK.equals(state)) {
                // Llamada en progreso
                if (callRecorder != null && !callRecorder.isRecording()) {
                    startRecording(context, lastNumber);
                }
                
            } else if (TelephonyManager.EXTRA_STATE_IDLE.equals(state)) {
                // Llamada terminada
                stopRecording();
            }
        } else if (Intent.ACTION_NEW_OUTGOING_CALL.equals(action)) {
            // Llamada saliente
            String number = intent.getStringExtra(Intent.EXTRA_PHONE_NUMBER);
            lastNumber = number;
            startRecording(context, number);
        }
    }
    
    private void startRecording(Context context, String phoneNumber) {
        if (callRecorder == null) {
            callRecorder = new CallRecorder(context);
        }
        callRecorder.startRecording(phoneNumber);
        Log.d("CallReceiver", "Grabación iniciada para: " + phoneNumber);
    }
    
    private void stopRecording() {
        if (callRecorder != null) {
            callRecorder.stopRecording();
            Log.d("CallReceiver", "Grabación detenida");
        }
    }
}
'''
    
    # FileManager.java
    filemanager_java = '''package com.androicall.recorder.utils;

import java.io.File;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Locale;

public class FileManager {
    private static final String RECORDINGS_DIR = "/sdcard/AndroiCall/Recordings/";
    
    public static String getRecordingPath(String phoneNumber) {
        String timestamp = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.US)
            .format(new Date());
        return RECORDINGS_DIR + phoneNumber + "_" + timestamp + ".m4a";
    }
    
    public static File[] getRecordings() {
        File dir = new File(RECORDINGS_DIR);
        if (!dir.exists()) {
            dir.mkdirs();
        }
        return dir.listFiles();
    }
    
    public static void deleteRecording(String filename) {
        File file = new File(RECORDINGS_DIR + filename);
        if (file.exists()) {
            file.delete();
        }
    }
    
    public static long getFileSize(File file) {
        return file.length();
    }
    
    public static String formatFileSize(long bytes) {
        if (bytes <= 0) return "0 B";
        final String[] units = new String[] { "B", "KB", "MB", "GB" };
        int digitGroups = (int) (Math.log10(bytes) / Math.log10(1024));
        return String.format("%.1f %s", 
            bytes / Math.pow(1024, digitGroups), 
            units[digitGroups]);
    }
}
'''
    
    # MainActivity.java
    mainactivity_java = '''package com.androicall.recorder;

import androidx.appcompat.app.AppCompatActivity;
import android.os.Bundle;
import android.widget.ListView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.TextView;
import android.Manifest;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import android.content.pm.PackageManager;
import java.io.File;
import java.util.ArrayList;

public class MainActivity extends AppCompatActivity {
    private ListView recordingsList;
    private ArrayAdapter<String> adapter;
    private ArrayList<String> recordings;
    
    private static final int PERMISSION_REQUEST_CODE = 100;
    private static final String[] REQUIRED_PERMISSIONS = {
        Manifest.permission.READ_PHONE_STATE,
        Manifest.permission.RECORD_AUDIO,
        Manifest.permission.WRITE_EXTERNAL_STORAGE,
        Manifest.permission.READ_EXTERNAL_STORAGE
    };
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        
        // Verificar permisos
        if (!hasAllPermissions()) {
            ActivityCompat.requestPermissions(this, REQUIRED_PERMISSIONS, 
                PERMISSION_REQUEST_CODE);
        }
        
        // Inicializar UI
        recordingsList = findViewById(R.id.recordingsList);
        recordings = new ArrayList<>();
        adapter = new ArrayAdapter<>(this, android.R.layout.simple_list_item_1, recordings);
        recordingsList.setAdapter(adapter);
        
        // Botón para actualizar lista
        Button refreshButton = findViewById(R.id.refreshButton);
        refreshButton.setOnClickListener(v -> loadRecordings());
        
        // Cargar grabaciones
        loadRecordings();
    }
    
    private boolean hasAllPermissions() {
        for (String permission : REQUIRED_PERMISSIONS) {
            if (ContextCompat.checkSelfPermission(this, permission)
                != PackageManager.PERMISSION_GRANTED) {
                return false;
            }
        }
        return true;
    }
    
    private void loadRecordings() {
        recordings.clear();
        File dir = new File("/sdcard/AndroiCall/Recordings/");
        if (dir.exists() && dir.isDirectory()) {
            File[] files = dir.listFiles();
            if (files != null) {
                for (File file : files) {
                    recordings.add(file.getName());
                }
            }
        }
        adapter.notifyDataSetChanged();
        
        TextView statusText = findViewById(R.id.statusText);
        statusText.setText("Grabaciones: " + recordings.size());
    }
    
    @Override
    public void onRequestPermissionsResult(int requestCode, 
        String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == PERMISSION_REQUEST_CODE) {
            loadRecordings();
        }
    }
}
'''
    
    # activity_main.xml
    activity_main_xml = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="16dp">
    
    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="CallRecorder"
        android:textSize="24sp"
        android:textStyle="bold"
        android:gravity="center"
        android:layout_marginBottom="16dp" />
    
    <TextView
        android:id="@+id/statusText"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Grabaciones: 0"
        android:textSize="16sp"
        android:layout_marginBottom="16dp" />
    
    <Button
        android:id="@+id/refreshButton"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Actualizar" />
    
    <ListView
        android:id="@+id/recordingsList"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:layout_marginTop="16dp" />
    
</LinearLayout>
'''
    
    # AndroidManifest.xml fragment
    manifest_fragment = '''
    <!-- PERMISOS REQUERIDOS PARA FASE 3 -->
    <uses-permission android:name="android.permission.READ_PHONE_STATE" />
    <uses-permission android:name="android.permission.READ_CALL_LOG" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.PROCESS_OUTGOING_CALLS" />
    
    <!-- EN <application> -->
    <receiver android:name=".CallReceiver"
        android:exported="false">
        <intent-filter>
            <action android:name="android.intent.action.PHONE_STATE" />
            <action android:name="android.intent.action.NEW_OUTGOING_CALL" />
        </intent-filter>
    </receiver>
'''
    
    # Crear archivos
    java_path = os.path.join(base_path, "app", "src", "main", "java", "com", "androicall", "recorder")
    utils_path = os.path.join(java_path, "utils")
    layout_path = os.path.join(base_path, "app", "src", "main", "res", "layout")
    
    print("[CREANDO] Archivos Java...")
    create_file(os.path.join(java_path, "CallRecorder.java"), callrecorder_java)
    create_file(os.path.join(java_path, "CallReceiver.java"), callreceiver_java)
    create_file(os.path.join(java_path, "MainActivity.java"), mainactivity_java)
    create_file(os.path.join(utils_path, "FileManager.java"), filemanager_java)
    
    print("[CREANDO] Archivos de recursos...")
    create_file(os.path.join(layout_path, "activity_main.xml"), activity_main_xml)
    
    print()
    print("[INFO] Instrucciones para AndroidManifest.xml:")
    print(manifest_fragment)
    
    print()
    print("=" * 70)
    print("[✓] ARCHIVOS CREADOS EXITOSAMENTE")
    print("=" * 70)
    print()
    print("[PRÓXIMOS PASOS]")
    print()
    print("1. En Android Studio:")
    print("   - Abre AndroidManifest.xml")
    print("   - Agrega los permisos del fragmento de arriba")
    print("   - Agrega el receiver en <application>")
    print()
    print("2. En app/build.gradle:")
    print("   - Verifica que targetSdk = 30 (o superior)")
    print("   - Agrega: implementation 'androidx.appcompat:appcompat:1.6.0'")
    print()
    print("3. Compila y prueba:")
    print("   Build → Make Project")
    print("   Run → Run 'app'")
    print()
    print("4. Prueba manual:")
    print("   - Instala APK en emulador")
    print("   - Abre la app")
    print("   - Simula una llamada")
    print("   - Verifica que aparezca en la lista de grabaciones")
    print()
    
    return True

if __name__ == "__main__":
    if main():
        sys.exit(0)
    else:
        sys.exit(1)
