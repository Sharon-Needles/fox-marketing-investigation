@echo off
:: ============================================================
::  Fox Marketing Investigation — Windows Launcher
::  Double-click this file to open the investigation dashboard
:: ============================================================
title Fox Marketing Investigation

echo.
echo  ====================================================
echo   Fox Marketing / Muhammad Umair Investigation
echo   Opening dashboard in your default browser...
echo  ====================================================
echo.

:: Open the main dashboard
start "" "%~dp0OPEN_ME.html"

:: Small delay then open the interactive network graph as well
timeout /t 2 /nobreak >nul
start "" "%~dp0visualizations\network_interactive.html"

echo  Dashboard opened in browser.
echo.
echo  Files in this repo:
echo    OPEN_ME.html                    ^<-- Main dashboard (start here)
echo    visualizations\network_interactive.html  ^<-- Network graph only
echo    visualizations\network.png      ^<-- Static image (print-ready)
echo    visualizations\network.svg      ^<-- High-res vector image
echo    maltego\entities.csv            ^<-- Import into Maltego
echo    burp\scope.json                 ^<-- Import into Burp Suite
echo    reports\MASTER_INVESTIGATION_REPORT.txt
echo    reports\ABUSE_REPORT_TEMPLATE.txt
echo.
echo  To rebuild graphs after adding new data:
echo    Run build_graph.bat (requires Python 3)
echo.
pause
