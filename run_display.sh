#!/usr/bin/env bash
set -euo pipefail

cd /home/pi/e-ink-functionality
.venv/bin/python -m display_control.picture_generator
.venv/bin/python -m display_control.printer
