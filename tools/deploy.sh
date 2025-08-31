
#!/usr/bin/env bash
set -e
PORT=${1:-auto}
mpremote connect $PORT soft-reset
mpremote fs cp -r kit :/
mpremote fs cp -r drivers :/
mpremote fs cp -r examples :/
mpremote run :/kit/main.py
