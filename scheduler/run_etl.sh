#!/bin/bash
# run_etl.sh - Ejecutar ETL desde cron

PROJECT_DIR="/Volumes/HD/python/climaETL"
LOG_FILE="$PROJECT_DIR/log_$(date +%Y-%m-%d).log"

echo "============================" >> "$LOG_FILE"
echo "Ejecutando ETL: $(date)" >> "$LOG_FILE"

cd "$PROJECT_DIR" || exit 1

# 🔥 ACTIVAR EL ENTORNO VIRTUAL
source "$PROJECT_DIR/venv/bin/activate"

# Ejecutar Python del venv
python etl.py >> "$LOG_FILE" 2>&1

echo "Ejecución finalizada: $(date)" >> "$LOG_FILE"
echo "============================" >> "$LOG_FILE"
