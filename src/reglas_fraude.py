def calcular_score_fraude (df):

    df['score_fraude']= (
        df['monto_alto']*40 +
        df['transaccion_madrugrada']*20 +
        df['alta_frecuencia'] *25 +
        df['es_transaccion_extranjera']*30+
        df['cuenta_nueva']* 15
    )

    return df
