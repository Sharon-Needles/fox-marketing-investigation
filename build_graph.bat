@echo off
:: ============================================================
::  Fox Marketing Investigation — Rebuild Network Graphs
::  Regenerates network.png, network.svg, network_interactive.html
::  Requires: Python 3 + graphviz (pip install graphviz)
:: ============================================================
title Rebuild Fox Marketing Network Graphs

echo.
echo  ====================================================
echo   Fox Marketing — Rebuild Network Graphs
echo  ====================================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  ERROR: Python not found.
    echo  Download from https://www.python.org/downloads/
    echo  Make sure to check "Add Python to PATH" during install.
    echo.
    pause
    exit /b 1
)

echo  Python found. Checking dependencies...
echo.

:: Install graphviz Python package if needed
python -c "import graphviz" >nul 2>&1
if %errorlevel% neq 0 (
    echo  Installing graphviz package...
    pip install graphviz
)

:: Check Graphviz system install
dot -V >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo  WARNING: Graphviz system executable not found.
    echo  Download from https://graphviz.org/download/
    echo  Install it and add to PATH, then re-run this script.
    echo.
    echo  The interactive HTML will still be generated without it.
    echo  (PNG/SVG output requires the Graphviz system install.)
    echo.
)

echo  Running build_graph.py...
echo.
cd /d "%~dp0"
python visualizations\build_graph.py

if %errorlevel% equ 0 (
    echo.
    echo  SUCCESS — graphs rebuilt:
    echo    visualizations\network.png
    echo    visualizations\network.svg
    echo    visualizations\network_interactive.html
    echo.
    echo  Opening updated graph...
    start "" "%~dp0visualizations\network_interactive.html"
) else (
    echo.
    echo  ERROR: build_graph.py failed. Check output above.
)

echo.
pause
