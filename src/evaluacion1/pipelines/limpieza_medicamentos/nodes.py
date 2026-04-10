import pandas as pd
import numpy as np

def limpiar_consultas_node(df: pd.DataFrame) -> pd.DataFrame:
    """Nodo para procesar los datos de consultas médicas."""
    # 1. Limpieza de nombres de columnas
    df.columns = [col.strip().lower() for col in df.columns]
    
    # 2. Módulo A: Reparación de IDs (Secuencial)
    # Rellenamos los IDs vacíos para no perder la fila
    if 'id_consulta' in df.columns:
        df['id_consulta'] = df['id_consulta'].fillna(pd.Series(range(1, len(df) + 1))).astype('Int64')
    
    # 3. Módulo B: Fechas (Sin inventar datos)
    df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
    
    # 4. Limpieza de Costos (Elimina $, ~, aprox y maneja negativos)
    if 'costo' in df.columns:
        df['costo'] = df['costo'].astype(str).str.replace(r'[^\d.-]', '', regex=True)
        df['costo'] = pd.to_numeric(df['costo'], errors='coerce').fillna(0).abs()
    
    # 5. Texto y Especialidad
    text_cols = ['diagnostico_principal', 'diagnostico_secundario', 'especialidad']
    for col in text_cols:
        if col in df.columns:
            # Corrección de codificación y limpieza
            df[col] = df[col].astype(str).str.strip().str.upper()
            df[col] = df[col].replace(['NAN', 'NONE', ''], 'SIN REPORTE')
            
    return df

def limpiar_prescripciones_node(df: pd.DataFrame) -> pd.DataFrame:
    """Nodo para procesar los datos de medicamentos recetados."""
    # 1. Limpieza de medicamentos (Error de Losartán)
    df['medicamento'] = df['medicamento'].astype(str).str.strip().str.lower()
    df['medicamento'] = df['medicamento'].replace(r'losart.*n', 'losartan', regex=True)
    
    # 2. Costos unitarios
    df['costo_unitario'] = pd.to_numeric(df['costo_unitario'], errors='coerce').fillna(0)
    
    # 3. Limpieza de IDs
    # Usamos Int64 para que el ID sea entero pero acepte nulos si fuera necesario
    if 'id_consulta' in df.columns:
        df['id_consulta'] = pd.to_numeric(df['id_consulta'], errors='coerce').astype('Int64')
    
    # 4. Eliminar duplicados y nulos críticos
    # Si no sabemos a qué consulta pertenece o qué medicina es, se elimina.
    df = df.drop_duplicates().dropna(subset=['id_consulta', 'medicamento'])
    
    return df