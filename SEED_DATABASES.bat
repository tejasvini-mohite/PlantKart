@echo off
title PlantKart - Polyglot Database Seeder (100 Items)
cd /d "%~dp0"
color 0E

echo =====================================================================
echo    PLANTKART: POLYGLOT DATABASE SEEDER (100 RECORDS)
echo    Populating MySQL (plantkart_sql) and MongoDB (plantkart_nosql)
echo =====================================================================
echo.

python database/generate_catalog.py
python database/seed_databases.py

echo.
echo =====================================================================
echo  Database Seeding Complete! 100 Products Ready.
echo =====================================================================
pause
