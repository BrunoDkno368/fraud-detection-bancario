def asignar_nivel_riesgo(df):
    def nivel (score):
        if score >= 70:
            return 'ALTO'
        elif score >= 40:
            return 'MEDIO'
        else :
            return 'BAJO'


    df['nivel_riesgo']= df['score_fraude'].apply(nivel)

    df['fraude_flag'] = df['score_fraude'].apply(
        lambda x:1 if x>= 70 else 0
    )

    return df