
param([string]$Port = "auto")
mpremote connect $Port soft-reset
mpremote fs cp -r kit :/
mpremote fs cp -r drivers :/
mpremote fs cp -r examples :/
mpremote run :/kit/main.py
