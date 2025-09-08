#!/usr/bin/env bash
python3 -m pip install --upgrade pip pyinstaller
pyinstaller --noconfirm --onefile --name TeleBotStudio app/main.py
