import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

def generar_datos_transacciones(cantidad=5000):

    datos = []

    for i in range(cantidad):

        monto = np.random.exponential(scale=200)

        hora = np.random.randint(0, 24)

        transacciones_24h = np.random.poisson(2)

        antiguedad_cuenta = np.random.randint(10, 2000)

        transaccion_extranjera = np.random.choice([0,1], p=[0.9, 0.1])

        datos.append({
            "id_transaccion": i,
            "id_cliente": fake.uuid4(),
            "monto": round(monto,2),
            "hora": hora,
            "transaccion_ultimas_24h": transacciones_24h,
            "antiguedad_cuenta_dias": antiguedad_cuenta,
            "es_transaccion_extranjera": transaccion_extranjera
        })

    df = pd.DataFrame(datos)

    return df

