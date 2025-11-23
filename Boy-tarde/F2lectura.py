import pandas as pd
import os

# ================================
# CONFIGURACIÓN
# ================================
RUTA_EXCEL = r"C:\Users\user\OneDrive\Un-Boy\crypto_base.xlsm"
HOJA = "Datos"

# ================================
# FUNCIÓN: Cargar Excel
# ================================
def cargar_excel():
    if not os.path.exists(RUTA_EXCEL):
        print("\n❌ ERROR: No se encontró el archivo Excel en la ruta indicada.")
        return None

    try:
        df = pd.read_excel(RUTA_EXCEL, sheet_name=HOJA)
        df["FechaHora"] = pd.to_datetime(df["FechaHora"], errors="coerce")
        df = df.dropna(subset=["FechaHora"])  
        df = df.sort_values("FechaHora")
        return df
    except Exception as e:
        print("\n❌ Error leyendo el Excel:", e)
        return None

# ================================
# FILTROS ÚTILES
# ================================

def mostrar_ultimo(df):
    print("\n=== 📌 Último registro capturado ===")
    print(df.tail(1))

def filtrar_precio(df):
    try:
        valor = float(input("\nIngrese el precio mínimo a filtrar: "))
        res = df[df["Precio"] > valor]
        print(f"\n=== Registros con precio mayor a {valor} ===")
        print(res)
    except:
        print("Valor inválido.")

def filtrar_variacion_positiva(df):
    print("\n=== 📈 Variación positiva (mercado subiendo) ===")
    print(df[df["Var%24h"] > 0])

def filtrar_por_fecha(df):
    try:
        f1 = input("\nDesde (AAAA-MM-DD): ")
        f2 = input("Hasta (AAAA-MM-DD): ")
        res = df[(df["FechaHora"] >= f1) & (df["FechaHora"] <= f2)]
        print(f"\n=== Registros entre {f1} y {f2} ===")
        print(res)
    except:
        print("Fechas inválidas.")

def ultimos_n(df):
    try:
        n = int(input("\n¿Cuántos últimos registros desea ver?: "))
        print(df.tail(n))
    except:
        print("Valor inválido.")

# ================================
# MENÚ INTERACTIVO
# ================================
def menu(df):
    while True:
        print("""
======================================
📊 ANALIZADOR DE EXCEL (PROTOTIPO)
======================================
1. Ver último registro
2. Filtrar por precio mínimo
3. Ver variación positiva
4. Filtrar por rango de fechas
5. Ver últimos N registros
0. Salir
""")

        op = input("Seleccione una opción: ")

        if op == "1":
            mostrar_ultimo(df)
        elif op == "2":
            filtrar_precio(df)
        elif op == "3":
            filtrar_variacion_positiva(df)
        elif op == "4":
            filtrar_por_fecha(df)
        elif op == "5":
            ultimos_n(df)
        elif op == "0":
            print("\nSaliendo...")
            break
        else:
            print("Opción no válida.")

# ================================
# PROGRAMA PRINCIPAL
# ================================
if __name__ == "__main__":
    print("\nCargando datos desde el Excel...")
    df = cargar_excel()

    if df is not None:
        print("✔️ Datos cargados correctamente.")
        menu(df)
    else:
        print("No se pudo iniciar el analizador.")
