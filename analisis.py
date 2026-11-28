import pandas as pd
import sqlite3

# Cargar nuestro dataset
df = pd.read_csv("olist_order_payments_dataset.csv")

# Mostrar las primeras 5 filas
print(df.head(10))


import pandas as pd
from pathlib import Path


# =====================================================
# PROYECTO: OLIST - ANALISIS DE DATOS
# FASE 1: LIMPIEZA Y PREPARACION DE DATOS
# DATASET: olist_order_payments_dataset.csv
# =====================================================


# =====================================================
# 1. CARGA DEL DATASET
# =====================================================

print("\n========== 1. CARGA DEL DATASET ==========")

# Obtener la ruta donde se encuentra este archivo Python
ruta = Path(__file__).parent / "olist_order_payments_dataset.csv"

# Verificar que el archivo exista
if not ruta.exists():
    raise FileNotFoundError(
        f"No se encontro el archivo: {ruta}"
    )

# Leer el archivo CSV
df = pd.read_csv(ruta)

# Crear una copia para conservar los datos originales
df_original = df.copy()

print("Dataset cargado correctamente")
print(f"Archivo: {ruta.name}")


# =====================================================
# 2. EXPLORACION INICIAL
# =====================================================

print("\n========== 2. EXPLORACION INICIAL ==========")

# Mostrar las primeras cinco filas
print("\n--- PRIMERAS CINCO FILAS ---")
print(df.head())

# Mostrar las ultimas cinco filas
print("\n--- ULTIMAS CINCO FILAS ---")
print(df.tail())

# Obtener cantidad de filas y columnas
print("\n--- DIMENSIONES DEL DATASET ---")
print(f"Filas: {df.shape[0]}")
print(f"Columnas: {df.shape[1]}")

# Obtener nombres de las columnas
print("\n--- NOMBRES DE LAS COLUMNAS ---")
print(df.columns.tolist())

# Informacion general del dataset
print("\n--- INFORMACION GENERAL ---")
df.info()

# Tipos de datos
print("\n--- TIPOS DE DATOS ---")
print(df.dtypes)


# =====================================================
# 3. IDENTIFICACION DE VALORES NULOS
# =====================================================

print("\n========== 3. VALORES NULOS ==========")

# Contar valores nulos por columna
print("\n--- CANTIDAD DE VALORES NULOS ---")
print(df.isnull().sum())

# Calcular porcentaje de valores nulos
print("\n--- PORCENTAJE DE VALORES NULOS ---")
porcentaje_nulos = (df.isnull().mean() * 100).round(2)
print(porcentaje_nulos)

# Total de valores nulos en todo el dataset
print("\n--- TOTAL DE VALORES NULOS ---")
print(df.isnull().sum().sum())


# =====================================================
# 4. IDENTIFICACION DE DUPLICADOS
# =====================================================

print("\n========== 4. REGISTROS DUPLICADOS ==========")

# Contar filas completamente duplicadas
duplicados = df.duplicated().sum()

print(f"Cantidad de filas duplicadas: {duplicados}")

# Mostrar algunos registros duplicados
print("\n--- EJEMPLOS DE DUPLICADOS ---")
print(df[df.duplicated(keep=False)].head(10))


# =====================================================
# 5. REVISION DE VARIABLES
# =====================================================

print("\n========== 5. REVISION DE VARIABLES ==========")

# Revisar metodos de pago
print("\n--- TIPOS DE PAGO ---")
print(df["payment_type"].value_counts(dropna=False))

# Revisar estadisticas de valores de pago
print("\n--- ESTADISTICAS DE PAYMENT_VALUE ---")
print(df["payment_value"].describe())

# Revisar estadisticas de cuotas
print("\n--- ESTADISTICAS DE PAYMENT_INSTALLMENTS ---")
print(df["payment_installments"].describe())

# Revisar secuencia de pagos
print("\n--- ESTADISTICAS DE PAYMENT_SEQUENTIAL ---")
print(df["payment_sequential"].describe())

# Identificar pagos negativos o iguales a cero
print("\n--- PAGOS NO POSITIVOS ---")

pagos_no_positivos = df[df["payment_value"] <= 0]

print(f"Cantidad de registros: {len(pagos_no_positivos)}")
print(pagos_no_positivos.head(10))


# =====================================================
# 6. ESTANDARIZACION DE NOMBRES DE COLUMNAS
# =====================================================

print("\n========== 6. ESTANDARIZACION ==========")

# Convertir nombres de columnas a minusculas
# Eliminar espacios y reemplazarlos por guiones bajos

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
)

print("\n--- COLUMNAS ESTANDARIZADAS ---")
print(df.columns.tolist())


# =====================================================
# 7. LIMPIEZA DE VARIABLES DE TEXTO
# =====================================================

print("\n========== 7. LIMPIEZA DE TEXTO ==========")

# Identificar columnas de texto
columnas_texto = df.select_dtypes(include="object").columns

# Eliminar espacios al inicio y al final
for columna in columnas_texto:
    df[columna] = df[columna].map(
        lambda valor: valor.strip()
        if isinstance(valor, str)
        else valor
    )

print("Limpieza de espacios completada")


# =====================================================
# 8. CONVERSION DE TIPOS DE DATOS
# =====================================================

print("\n========== 8. CONVERSION DE TIPOS ==========")

# Columnas que deberian ser numericas
columnas_numericas = [
    "payment_sequential",
    "payment_installments",
    "payment_value"
]

# Verificar que existan las columnas necesarias
columnas_faltantes = [
    columna for columna in columnas_numericas
    if columna not in df.columns
]

if columnas_faltantes:
    raise ValueError(
        f"Faltan columnas necesarias: {columnas_faltantes}"
    )

# Convertir las columnas a formato numerico
for columna in columnas_numericas:

    # Guardar los valores antes de convertir
    valores_anteriores = df[columna].copy()

    # Convertir a formato numerico
    df[columna] = pd.to_numeric(
        df[columna],
        errors="coerce"
    )

    # Identificar valores que no pudieron convertirse
    conversiones_fallidas = (
        valores_anteriores.notna() &
        df[columna].isna()
    ).sum()

    print(
        f"{columna}: {conversiones_fallidas} "
        "valores no pudieron convertirse"
    )

print("\n--- NUEVOS TIPOS DE DATOS ---")
print(df.dtypes)


# =====================================================
# 9. NUEVA REVISION DE VALORES NULOS
# =====================================================

print("\n========== 9. REVISION DESPUES DE CONVERTIR ==========")

print("\n--- VALORES NULOS ACTUALIZADOS ---")
print(df.isnull().sum())

print("\n--- TOTAL DE VALORES NULOS ---")
print(df.isnull().sum().sum())


# =====================================================
# 10. COMPARACION DE DATOS ORIGINALES Y ACTUALES
# =====================================================

print("\n========== 10. COMPARACION FINAL ==========")

print("\n--- DATASET ORIGINAL ---")
print(f"Filas: {df_original.shape[0]}")
print(f"Columnas: {df_original.shape[1]}")

print("\n--- DATASET ACTUAL ---")
print(f"Filas: {df.shape[0]}")
print(f"Columnas: {df.shape[1]}")

print("\n--- TIPOS DE DATOS FINALES ---")
print(df.dtypes)

print("\n--- DUPLICADOS FINALES ---")
print(df.duplicated().sum())


import sqlite3
from pathlib import Path

# Crear carpeta para nuestra base de datos
base_dir = Path(__file__).resolve().parent

carpeta_db = base_dir / "data" / "database"
carpeta_db.mkdir(parents=True, exist_ok=True)

# Crear base de datos
ruta_db = carpeta_db / "olist.db"

# Conectar y guardar nuestros datos
with sqlite3.connect(ruta_db) as conexion:

    df.to_sql(
        "stg_olist_order_payments",
        conexion,
        if_exists="replace",
        index=False
    )

print("Base de datos creada correctamente")
print("Ubicacion:", ruta_db.resolve())
