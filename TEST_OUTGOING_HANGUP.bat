@echo off
REM Quick test script to verify outgoing call hangup works
REM This script demonstrates the fixed functionality

setlocal enabledelayedexpansion
cd /d "%~dp0"

echo.
echo ======================================================
echo   ANDROICALL - Test de Llamada Saliente + Colgar
echo ======================================================
echo.
echo Este test verifica que:
echo   1. Se puede iniciar una llamada saliente (Opcion 4)
echo   2. Se puede colgar la llamada (Opcion 3)
echo.
echo Presiona cualquier tecla para iniciar el test...
pause >nul

echo.
echo [INFO] Iniciando test...
echo.

REM Run the test with automatic inputs
REM 4 = Outgoing call
REM 5551234567 = Phone number
REM 3 = Hangup
REM 6 = Exit
powershell -NoProfile -Command "^
  `$inputs = '4', '5551234567', '3', '6'; ^
  `$process = [System.Diagnostics.Process]::new(); ^
  `$process.StartInfo.FileName = 'python'; ^
  `$process.StartInfo.Arguments = 'call_simulator.py'; ^
  `$process.StartInfo.UseShellExecute = `$false; ^
  `$process.StartInfo.RedirectStandardInput = `$true; ^
  `$process.StartInfo.RedirectStandardOutput = `$true; ^
  `$process.Start(); ^
  `$input_stream = `$process.StandardInput; ^
  `$output_stream = `$process.StandardOutput; ^
  foreach (`$line in `$inputs) { `$input_stream.WriteLine(`$line); } ^
  `$input_stream.Close(); ^
  `$output = `$output_stream.ReadToEnd(); ^
  Write-Host `$output; ^
  `$process.WaitForExit(); ^
  if (`$output -like '*[OK] Llamada colgada exitosamente*') { ^
    Write-Host ''; ^
    Write-Host '[SUCCESS] Test passed! Hangup works!' -ForegroundColor Green; ^
  } else { ^
    Write-Host ''; ^
    Write-Host '[FAILURE] Test did not complete as expected' -ForegroundColor Red; ^
  }
"

echo.
echo ======================================================
echo Test completado
echo ======================================================
echo.
pause
