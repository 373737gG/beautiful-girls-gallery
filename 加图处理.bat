@echo off
rem Add-image daily tool: PNG->lossless WebP + missing thumbnails. ASCII only (no chcp needed).
cd /d "%~dp0"
python -X utf8 "%~dp0add_images.py"
pause
