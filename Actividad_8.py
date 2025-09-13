# Función para cargar datas

# Esta función permite cargar diferentes tipos de archivos en un DataFrame de pandas.
# El algoritmo detecta la extensión del archivo (.csv, .xlsx, .json, .html).
# Según la extensión aplica la función correspondiente:
#   - CSV -> pd.read_csv
#   - XLSX -> pd.read_excel
#   - JSON -> pd.read_json
#   - HTML -> pd.read_html (devuelve una lista de tablas)
# Si la extensión no está soportada, lanza un error.
def cargar_dataset(archivo):
    import pandas as pd
    import os
    """
    Carga un archivo en un DataFrame según su extensión.
    Soporta: CSV, XLSX, JSON y HTML.
   
    """
    extension = os.path.splitext(archivo)[1].lower()

    if extension == '.csv':
        return pd.read_csv(archivo)
    elif extension == '.xlsx':
        return pd.read_excel(archivo)
    elif extension == '.json':
        return pd.read_json(archivo)
    elif extension == '.html':
        return pd.read_html(archivo)  # devuelve lista de tablas
    else:
        raise ValueError(f"Formato de archivo no soportado: {extension}")


# Sustituir nulos con forward fill (ffill) 

# Esta función reemplaza valores nulos usando "ffill".
# El método ffill ("forward fill") rellena cada NaN con el último valor válido hacia arriba.
# Es útil en series temporales donde el último dato conocido se arrastra hacia adelante.
def imputar_ffill(df):
    """
    Sustituye valores nulos con el método forward-fill (ffill).
    Rellena cada NaN con el último valor válido encontrado hacia arriba.
    """
    return df.ffill()


# Sustituir nulos con backward fill (bfill)

# Similar a ffill, pero hacia el otro lado.
# El método bfill ("backward fill") rellena cada NaN con el siguiente valor válido hacia abajo.
# Es útil cuando se quiere usar el valor siguiente como referencia.
def imputar_bfill(df):
    """
    Sustituye valores nulos con el método backward-fill (bfill).
    Rellena cada NaN con el siguiente valor válido encontrado hacia abajo.
    """
    return df.bfill()


# Sustituir nulos con un string concreto (solo columnas string)

# Esta función está pensada para variables categóricas o de texto.
# Identifica las columnas tipo "object/string/category".
# Convierte categorías a string para evitar conflictos.
# Reemplaza todos los NaN con un texto específico (por defecto "Sin registro").
# Se usa cuando queremos dejar explícito que falta un dato categórico.
def imputar_string(df, texto="Sin registro"):
    """
    Rellena NaN SOLO en columnas de texto (object/string/category)
    usando un string definido (por defecto: "Sin registro").
    """
    df_out = df.copy()
    cols_str = df_out.select_dtypes(include=['object', 'string', 'category']).columns

    for c in cols_str:
        if pd.api.types.is_categorical_dtype(df_out[c]):
            df_out[c] = df_out[c].astype('string')

    df_out[cols_str] = df_out[cols_str].fillna(texto)
    return df_out


# Sustituir nulos con promedio (solo numéricas) 

# Este método calcula el promedio de cada columna numérica.
# Los NaN se reemplazan por ese promedio.
# Mantiene la media de la distribución, pero puede distorsionar si hay outliers.
def imputar_promedio(df):
    """
    Rellena NaN en columnas numéricas con el promedio de cada columna.
    """
    df_out = df.copy()
    num_cols = df_out.select_dtypes(include='number').columns
    df_out[num_cols] = df_out[num_cols].fillna(df_out[num_cols].mean(numeric_only=True))
    return df_out


# Sustituir nulos con mediana (solo numéricas) 

# Este método calcula la mediana de cada columna numérica.
# Reemplaza los NaN por la mediana, que es más robusta frente a valores atípicos.
# Recomendado cuando existen outliers en los datos.
def imputar_mediana(df):
    """
    Rellena NaN en columnas numéricas con la mediana de cada columna.
    """
    df_out = df.copy()
    num_cols = df_out.select_dtypes(include='number').columns
    df_out[num_cols] = df_out[num_cols].fillna(df_out[num_cols].median(numeric_only=True))
    return df_out


#Sustituir nulos con constante (solo numéricas) 

# Este método reemplaza NaN en columnas numéricas con un valor fijo (por defecto 0).
# Es útil cuando queremos representar la ausencia con un valor explícito.
# Sin embargo, puede introducir sesgos si no se usa con cuidado.
def imputar_constante(df, valor=0):
    """
    Rellena NaN en columnas numéricas con un valor constante (por defecto 0).
    """
    df_out = df.copy()
    num_cols = df_out.select_dtypes(include='number').columns
    df_out[num_cols] = df_out[num_cols].fillna(valor)
    return df_out


# Identificación de valores nulos

# Esta función genera un resumen de los valores faltantes en el DataFrame.
# Paso a paso:
#   1. Cuenta cuántos NaN hay por columna.
#   2. Calcula el porcentaje de nulos por columna respecto al total de filas.
#   3. Devuelve un DataFrame "por_columna" con esos datos ordenados de mayor a menor.
#   4. También calcula el total de nulos en todo el DataFrame y su porcentaje global.
#   5. Devuelve un diccionario "por_dataframe" con esos totales.
# Se usa para diagnóstico inicial de la calidad de los datos.
def resumen_nulos(df):
    """
    Genera un resumen de los valores nulos en el DataFrame.
    Devuelve:
      - DataFrame 'por_columna' con número y porcentaje de nulos por columna
      - Diccionario 'por_dataframe' con total de nulos en el DataFrame
    """
    n_filas = len(df)
    nulos_col = df.isna().sum()
    pct_col = (nulos_col / n_filas * 100).round(2)

    por_columna = pd.DataFrame({
        'n_nulos': nulos_col,
        'pct_nulos': pct_col
    }).sort_values('n_nulos', ascending=False)

    total_nulos = int(nulos_col.sum())
    pct_total = round((total_nulos / (n_filas * df.shape[1]) * 100), 2) if df.size else 0.0

    por_dataframe = {
        'total_nulos_dataframe': total_nulos,
        'pct_nulos_dataframe': pct_total,
        'filas': n_filas,
        'columnas': df.shape[1]
    }

    return por_columna, por_dataframe
# Crear un archivo de columnas pares dentro del data frame







