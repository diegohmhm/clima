#!/bin/bash
# etl.sh - Script para ejecutar el ETL automáticamente desde cron

# Directorio de tu proyecto
PROJECT_DIR="/Volumes/HD/python/climaETL"

# Archivo de log
LOG_FILE="$PROJECT_DIR/log_$(date +%Y-%m-%d).log"  # Log por día

# Registrar fecha y hora de ejecución
echo "============================" >> "$LOG_FILE"
echo "Ejecutando ETL: $(date)" >> "$LOG_FILE"

# Cambiar al directorio del proyecto
cd "$PROJECT_DIR" || { echo "No se pudo acceder al directorio $PROJECT_DIR" >> "$LOG_FILE"; exit 1; }

# Ejecutar el script de Python y redirigir salida estándar y errores al log
/usr/bin/python3 etl.py >> "$LOG_FILE" 2>&1

# Mensaje de finalización
echo "Ejecución finalizada: $(date)" >> "$LOG_FILE"
echo "============================" >> "$LOG_FILE"
