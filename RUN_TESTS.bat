@echo off
title PlantKart - Automated Test Suite (31 Tests)
cd /d "%~dp0"
color 0B

echo =====================================================================
echo    PLANTKART: AUTOMATED TEST SUITE (ADBT MINI-PROJECT)
echo    Running 31 Unit, Integration, Polyglot, and Route Tests
echo =====================================================================
echo.

python -m unittest discover -s tests -v

echo.
echo =====================================================================
echo  Testing Complete!
echo =====================================================================
pause
