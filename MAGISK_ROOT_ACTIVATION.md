# 🔓 ACTIVAR ROOT EN MAGISK - Pasos Rápidos

## ¿Por qué necesitamos root?

Para grabar audio, necesitamos acceso a los dispositivos de audio del emulador (`/dev/snd/`). Magisk proporciona esto.

---

## ✅ PASOS PARA ACTIVAR ROOT

### 1️⃣ Abre Magisk Manager en el emulador

```
En la pantalla de inicio busca: "Magisk" 
(la app con el logo azul)
```

### 2️⃣ Ve a la sección "Superuser"

```
Menú inferior:
- Home
- Superuser  ← HAZ CLICK AQUÍ
- Logs  
- Modules
```

### 3️⃣ Dale permisos si te lo pide

```
Si ves alguna app esperando permiso,
HAZ CLICK EN ELLA y dale acceso.
```

### 4️⃣ Verifica que root está activo

En PowerShell:

```powershell
adb shell su -c "whoami"
```

**Resultado esperado:** `root`

---

## 🧪 TEST RÁPIDO

Después de activar, ejecuta:

```powershell
cd c:\Desarrollo\AndroiCall
python test_fase2_audio.py
```

Debería pasar todos los 8 tests. ✓

---

## ❌ SI NO FUNCIONA

### Opción A: Reiniciar emulador
```powershell
adb reboot
# Espera 30 segundos a que reinicie
```

### Opción B: Verificar Magisk está instalado
En Magisk Manager > Home, debería decir:

```
App: v30.6 (Installed)
Installed: v30.6
```

### Opción C: Forzar reinicio del sistema
```powershell
adb shell reboot -p
# Espera a que se apague y reinicia:
adb start-server
```

---

## ✨ ALTERNATIVA SIN ROOT

Si no logras activar root, aún así podemos grabar usando:
- Métodos directos con MediaRecorder (más lento)
- Pulseaudio si está disponible

Pero **con root es mucho más eficiente**.

---

## 📝 PRÓXIMO PASO

Una vez que `whoami` devuelve `root`:

```powershell
python test_fase2_audio.py
```

Y verás:
```
✓ PASÓ: 1. Conexión ADB
✓ PASÓ: 2. Acceso Root (Magisk)
✓ PASÓ: 3. Import AudioRecorder
✓ PASÓ: 4. Init AudioRecorder
✓ PASÓ: 5. Crear directorio emulador  ← AQUÍ PASARÁ
✓ PASÓ: 6. Import en call_simulator.py
✓ PASÓ: 7. Menú actualizado
✓ PASÓ: 8. Sintaxis Python

✓ TODOS LOS TESTS PASARON
```

---

## 🚀 CUANDO FUNCIONE TODO

```powershell
# 1. Hacer commit
git add .
git commit -m "feat: Root activado en Magisk - Tests pasando"

# 2. Crear documento de progreso
# 3. Preparar para pruebas manuales

```

---

**¿Ya lo hiciste? Dime cuándo `adb shell su -c "whoami"` devuelva `root` ✓**
