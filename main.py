from src.generacion_datos import generar_datos_transacciones
from src.creacion_variables import crear_variables
from src.reglas_fraude import calcular_score_fraude
from src.nivel_riesgo import asignar_nivel_riesgo

def main():

    print("Generando transacciones...")
    df = generar_datos_transacciones(5000)

    print("Creando variables de riesgo...")
    df = crear_variables(df)

    print("Calculando score de fraude...")
    df = calcular_score_fraude(df)

    print("Asignando nivel de riesgo...")
    df = asignar_nivel_riesgo(df)

    print(df)

    df.to_csv(
        "data/processed/analisis_fraude.csv",
        index=False
    )

    print("Archivo guardado en data/processed")

if __name__ == "__main__":
    main()