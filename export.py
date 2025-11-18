# export.py
import os
import pandas as pd
from openpyxl import Workbook, load_workbook

def export_to_excel_sheet(df: pd.DataFrame, city: str, folder: str = "exports"):
    os.makedirs(folder, exist_ok=True)

    filename = os.path.join(folder, f"clima_{city}.xlsx")
    sheet_name = str(pd.Timestamp.now().date())

    # Si no existe el archivo, crear uno nuevo
    if not os.path.exists(filename):
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name

        # Escribir encabezados
        ws.append(df.columns.tolist())
        # Escribir datos
        for _, row in df.iterrows():
            ws.append(row.tolist())
        
        wb.save(filename)
        print(f"✔ Archivo creado: {filename}, hoja {sheet_name}")
        return

    # Si existe el archivo → abrirlo
    wb = load_workbook(filename)

    # Si no existe la hoja, crearla
    if sheet_name not in wb.sheetnames:
        ws = wb.create_sheet(title=sheet_name)
        ws.append(df.columns.tolist())  # encabezados
    else:
        ws = wb[sheet_name]

    # Insertar filas al final
    for _, row in df.iterrows():
        ws.append(row.tolist())

    wb.save(filename)
    print(f"✔ Datos agregados en {filename}, hoja {sheet_name}")
