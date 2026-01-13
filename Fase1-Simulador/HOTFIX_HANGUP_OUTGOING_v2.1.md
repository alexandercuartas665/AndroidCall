# Fix de Colgar Llamadas Salientes - v2.1

## Problema Original
Cuando el usuario hacía una llamada saliente (opción 4) e intentaba colgarla (opción 3), recibía el error:
```
[ERROR] Primero simula una llamada
```

## Causa Raíz
1. **Llamadas entrantes** se iniciaban vía telnet (GSM console commands)
2. **Llamadas salientes** se iniciaban vía ADB (Android Intent)
3. El código solo guardaba `current_phone` para ambos tipos, pero:
   - La opción 3 (colgar) usaba `gsm cancel` de telnet
   - Esto NO funciona para llamadas iniciadas vía ADB

## Solución Implementada

### 1. Agregar variable para rastrear tipo de llamada
```python
current_phone = None       # Número actual
call_type = None           # "incoming" o "outgoing"
```

### 2. Guardar tipo en cada opción
- **Opción 1** (entrante): `call_type = "incoming"`
- **Opción 4** (saliente): `call_type = "outgoing"`

### 3. Mejorar función `hangup_call()`
```python
def hangup_call(self, phone_number=None, is_outgoing=False):
    if is_outgoing:
        # Usar ADB: input keyevent 6 (KEYCODE_ENDCALL)
        cmd = [adb, 'shell', 'input', 'keyevent', '6']
    else:
        # Usar telnet: gsm cancel
        response = self.send_command(f"gsm cancel {phone_number}")
```

### 4. Pasar el tipo al colgar
```python
elif choice == "3":
    if current_phone:
        is_outgoing = (call_type == "outgoing")
        controller.hangup_call(current_phone, is_outgoing=is_outgoing)
```

## Resultados de Tests
```
TEST 1: Incoming Call Flow (Simular -> Aceptar -> Colgar)  ✅ PASS
TEST 2: Outgoing Call Flow (Simular -> Colgar)             ✅ PASS
TEST 3: Multiple Calls (Incoming -> Outgoing)              ✅ PASS
TEST 4: Error Handling (No hay llamada activa)             ✅ PASS

4/4 tests PASSED ✅
```

## Cambios en Archivos
- `call_simulator.py`:
  - Mejorada función `hangup_call()` con parámetro `is_outgoing`
  - Agregada variable `call_type` en `main()`
  - Actualizado manejo de opciones 1, 3 y 4

## Validación
- ✅ Llamadas entrantes -> Aceptar -> Colgar (funciona)
- ✅ Llamadas salientes -> Colgar (funciona)
- ✅ Múltiples llamadas en secuencia (funciona)
- ✅ Manejo de errores (funciona)

## Estado Actual
**v2.1** - Sistema de llamadas completamente funcional
- ✅ Opción 1: Simular llamada entrante
- ✅ Opción 2: Aceptar llamada
- ✅ Opción 3: Colgar llamada (ambos tipos)
- ✅ Opción 4: Simular llamada saliente
- ✅ Opción 5: Listar llamadas activas
- ✅ Opción 6: Salir

---
Fecha: 2024
