#!/usr/bin/env python3
"""
Test suite for complete call flows
Tests both incoming and outgoing call scenarios
"""

import subprocess
import sys
import os

# Ruta a call_simulator en Fase1
CALL_SIMULATOR = os.path.join(os.path.dirname(__file__), '..', 'Fase1-Simulador', 'call_simulator.py')

def run_test(name, inputs, expected_keywords):
    """Run a test and check for expected keywords in output"""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    
    try:
        proc = subprocess.Popen(
            [sys.executable, CALL_SIMULATOR],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        
        stdout, _ = proc.communicate(input=inputs, timeout=15)
        
        # Check for expected keywords
        all_found = True
        for keyword in expected_keywords:
            if keyword in stdout:
                print(f"  [OK] Found: '{keyword}'")
            else:
                print(f"  [FAIL] Missing: '{keyword}'")
                all_found = False
        
        if all_found:
            print(f"\n[PASS] {name}")
            return True
        else:
            print(f"\n[FAIL] {name}")
            print("\n--- Output ---")
            lines = stdout.split('\n')
            for line in lines[-30:]:
                print(line)
            return False
            
    except Exception as e:
        print(f"[ERROR] {name}: {e}")
        return False

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    tests = [
        (
            "Incoming Call Flow: Simular -> Aceptar -> Colgar",
            "1\n5551111111\n2\n3\n6\n",
            [
                "[Llamada Entrante] Simulando de: 5551111111",
                "[Aceptar] Contestando llamada",
                "[Colgar] Terminando llamada",
                "[INFO] Saliendo"
            ]
        ),
        (
            "Outgoing Call Flow: Simular -> Colgar",
            "4\n5552222222\n3\n6\n",
            [
                "[Llamada Saliente] Iniciando llamada a: 5552222222",
                "[OK] Llamada saliente iniciada",
                "[Colgar] Terminando llamada",
                "[OK] Llamada colgada exitosamente",
                "[INFO] Saliendo"
            ]
        ),
        (
            "Multiple Calls: Incoming -> Outgoing",
            "1\n5551111111\n2\n3\n4\n5553333333\n3\n6\n",
            [
                "[Llamada Entrante] Simulando de: 5551111111",
                "[OK] Llamada saliente iniciada",
                "[OK] Llamada colgada exitosamente",
                "[INFO] Saliendo"
            ]
        ),
        (
            "Error Handling: Try hangup without active call",
            "3\n6\n",
            [
                "[ERROR] Primero simula una llamada",
                "[INFO] Saliendo"
            ]
        )
    ]
    
    results = []
    for name, inputs, keywords in tests:
        results.append(run_test(name, inputs, keywords))
    
    # Summary
    print(f"\n\n{'='*60}")
    print("TEST SUMMARY")
    print(f"{'='*60}")
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("[SUCCESS] All tests passed!")
        return 0
    else:
        print(f"[FAILURE] {total - passed} test(s) failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
