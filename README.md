# 🏦 Banking Fraud Detection System | Simulación de Motor de Scoring de Riesgo

## 📌 Resumen Ejecutivo

Este proyecto simula un motor de detección de fraude transaccional similar a los utilizados en bancos y fintech para evaluar el riesgo de operaciones con tarjeta de crédito en tiempo real.

Se implementa un pipeline completo de análisis que incluye:

- Generación de transacciones sintéticas
- Creación de variables de riesgo
- Cálculo de score de fraude
- Clasificación de riesgo

El sistema permite identificar transacciones potencialmente fraudulentas mediante reglas de negocio basadas en comportamiento transaccional.

---

## 🎯 Objetivo de Negocio

El objetivo principal es replicar el funcionamiento de un sistema de Fraud Risk Scoring utilizado para:

- Detectar fraude financiero
- Reducir pérdidas operativas
- Evaluar transacciones en tiempo real
- Priorizar revisiones manuales
- Proteger activos financieros

Este tipo de sistemas es crítico en bancos, procesadores de pago y fintech.

---

## 🧠 Arquitectura del Sistema

El flujo del sistema replica un pipeline real de análisis de riesgo:

Generación de Datos
↓
Creación de Variables de Riesgo
↓
Cálculo de Fraud Score
↓
Clasificación de Nivel de Riesgo
↓
Output para análisis o monitoreo


---

## 📊 Variables Analizadas

El modelo evalúa factores clave utilizados en sistemas reales de detección de fraude:

- monto_transaccion
- transacciones_ultimas_24h
- frecuencia_transacciones
- antiguedad_cliente
- comportamiento transaccional

Estas variables permiten construir indicadores de riesgo.

---

## ⚙️ Lógica de Scoring

El sistema calcula un Fraud Score entre 0 y 100 basado en reglas de negocio.

Ejemplo conceptual:

Score = riesgo_monto
+ riesgo_frecuencia
+ riesgo_comportamiento


Clasificación resultante:

| Score | Nivel de Riesgo |
|------|----------------|
| 0 – 30 | Bajo |
| 31 – 70 | Medio |
| 71 – 100 | Alto |

---

## 🧪 Dataset

Los datos son generados sintéticamente utilizando Faker para simular:

- Clientes
- Transacciones
- Comportamiento financiero

Esto permite replicar condiciones realistas sin utilizar datos sensibles.

---

## 🧰 Stack Tecnológico

- Python
- Pandas
- NumPy
- Faker
- VS Code
- Git / GitHub

---

## 📂 Estructura del Proyecto

        fraud_detection_project/
        
        ├── src/
        │ ├── generacion_datos.py
        │ ├── creacion_variables.py
        │ ├── score.py
        │ ├── nivel_riesgo.py
        │
        ├── data/
        │ 
        │
        ├── main.py
        ├── requirements.txt
        └── README.md


---


## 📈 Ejemplo de Output

| cliente_id | monto_transaccion | score | nivel_riesgo |
|------------|------------------|-------|---------------|
| 10231      | 45000            | 22    | Bajo |
| 87421      | 275000           | 81    | Alto |
| 33214      | 120000           | 54    | Medio |

---

## 🏦 Aplicación en el Mundo Real

Este tipo de sistemas es utilizado para:

- Autorización de tarjetas de crédito
- Prevención de fraude
- Monitoreo de transacciones
- Sistemas antifraude en tiempo real
- Análisis de comportamiento financiero

---

## 🚀 Skills Demostradas

Este proyecto demuestra competencias en:

- Data Analysis aplicado al sector financiero
- Fraud Analytics
- Feature Engineering
- Data Pipeline Design
- Modelado basado en reglas de negocio
- Estructuración de proyectos de datos

---

## 👨‍💻 Autor

Bruno Argañaraz  
Data Analyst | Python | SQL | Power BI  
Especialización en análisis de riesgo y datos financieros
