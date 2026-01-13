#!/bin/bash
# Script para instalar SuperSU en emulador Android API 16

echo "======================================"
echo "  SuperSU Installation for API 16"
echo "======================================"

# SuperSU v2.82 es compatible con API 16
# Puedes descargar desde:
# 1. GitHub: https://github.com/phhusson/Superuser/releases
# 2. APK Mirror: https://www.apkmirror.com/apk/chainfire/supersu/

echo ""
echo "[INSTRUCCIONES MANUALES]"
echo ""
echo "1. Descargar SuperSU v2.82 APK desde:"
echo "   https://github.com/phhusson/Superuser/releases/download/v2.82/SuperSU-v2.82.zip"
echo ""
echo "2. Extraer el ZIP y obtener: SuperSU.apk"
echo ""
echo "3. Copiar a: c:\Desarrollo\AndroiCall\magisk-setup\"
echo ""
echo "4. Luego ejecutar:"
echo "   adb install -r SuperSU.apk"
echo "   adb reboot"
echo ""
echo "5. Cuando reinicie, abre SuperSU Manager"
echo ""
echo "6. Verifica:"
echo "   adb shell su -c 'whoami'"
echo "   (Debe devolver: root)"
echo ""
echo "======================================"
