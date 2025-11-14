# export.py
import pandas as pd
import os
import openpyxl

def export_to_excel_sheet(df: pd.DataFrame, city: str, folder: str = "exports"):
    os.makedirs(folder, exist_ok=True)
    filename = os.path.join(folder, f"clima_{city}.xlsx")  # Un solo archivo por ciudad
    sheet_name = str(pd.Timestamp.now().date())            # Nombre de la hoja: la fecha de hoy
    
    if os.path.exists(filename):
        book = openpyxl.load_workbook(filename)
        writer = pd.ExcelWriter(filename, engine='openpyxl')
        writer.book = book
        # Si la hoja ya existe, agregar filas al final
        if sheet_name in writer.book.sheetnames:
            startrow = writer.book[sheet_name].max_row
            df.to_excel(writer, index=False, header=False, startrow=startrow, sheet_name=sheet_name)
        else:
            df.to_excel(writer, index=False, sheet_name=sheet_name)
        writer.save()
        writer.close()
    else:
        # Crear archivo nuevo y la hoja de hoy
        df.to_excel(filename, index=False, sheet_name=sheet_name)
    
    print(f"Datos exportados a {filename}, hoja {sheet_name}")
