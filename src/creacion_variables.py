def crear_variables(df):

    df['monto_alto'] = (df['monto']> 1000).astype(int)

    df['transaccion_madrugrada'] = df['hora'].apply(
        lambda x:1 if x> 0 and x < 5 else 0
    )

    df['alta_frecuencia'] = (
        df['transaccion_ultimas_24h']>5
    ).astype(int)

    df['cuenta_nueva'] = (
        df['antiguedad_cuenta_dias'] <90
    ).astype(int)

    return df