# Planeación Detallada de Sprints: Sistema de Scoring Boliviano
**Mesa Redonda de Orquestación**

Este documento detalla el esfuerzo exacto por iteración, producto del debate entre las 4 perspectivas técnicas (Datos, Ciencia, MLOps, Finanzas). Cada Sprint tiene un **Goal**, el "Definition of Done (DoD)" explícito, y la justificación en impacto para tu empleabilidad y defensa académica.

---

## 🗣️ 1. Perspectiva General (Planteamiento del Arquitecto)
El proyecto es ambicioso y se dividirá en 7 Sprints (1-2 semanas cada uno). El desafío principal es que los sistemas que involucran Machine Learning y Finanzas pueden atascarse en la etapa de EDA por meses si no hay restricciones. Se ha forzado una distribución donde cada Sprint emite un entregable de código tangible y otro de negocio/académico.

---

## 📅 SPRINT 1: Infraestructura y Recuperación de Datos (Data & MLOps Lead)
*   **Voz del Ing. de Datos:** No podemos analizar nada hasta que Python, DVC y MLflow estén conectados y los datos descargados.
*   **Voz del Ing. de Sistemas:** Exijo que el "Walking Skeleton" (El Docker base) se construya hoy, porque las redes en Bolivia, o los firewalls de Oracle Cloud pueden bloquearnos después y perderíamos semanas.
*   **Tareas Detalladas:**
    1.  Configurar Virtual Environment (`venv`), `.gitignore` y Github Repo.
    2.  Inicializar DVC (`dvc init`) y MLflow (`mlflow ui`).
    3.  Descargar CSVs de Kaggle internamente y hacer su respectivo commit en DVC.
    4.  Escribir el script `src/data/download_macro_bo.py` usando `requests/bs4` para jalar inflación, cambio y TRe del Banco Central (BCB) y tasas de ASFI.
    5.  Escribir el `Dockerfile` base con FastAPI `{"status": "ok"}` y asegurar su build.
*   **DoD (Definition of Done):** El container de Docker corre exitosamente y los datos están listos en `data/raw` sin seguimiento en git (solo en DVC). Unificación temporal en script lista.

---

## 📅 SPRINT 2: La Exploración "Bolivianizada" y el Filtro (Data Science Lead)
*   **Voz del Científico de Datos:** Nos ahogaremos en 120 variables si no filtramos rápido.
*   **Voz del Ing. Financiero:** Quiero ver cómo la mora cambia cuando el dólar o la inflación en Bolivia sube.
*   **Tareas Detalladas:**
    1.  Cruzar el dataset base con las series de tiempo del BCB/ASFI mediante un ID de tiempo sintético.
    2.  Análisis exhaustivo de valores nulos (NaN) y outliers financieros (Salarios > P99).
    3.  Aplicar un filtro inicial por varianza para eliminar features muertos.
    4.  Redactar el reporte académico inicial (Jupyter Book) visualizando el comportamiento de las features con el Target.
*   **DoD:** Creación física del documento `lista_variables_candidatas_v1.txt` (Drop de al menos un 30% del dataset original) y visualizaciones EDA exportables a PDF.

---

## 📅 SPRINT 3: Ingeniería de Variables WoE/IV (Data Science & Finanzas)
*   **Voz del Científico de Datos:** Hay que transformar variables categóricas complejas (ej. Profesión) a numéricas lineales usando Weight of Evidence (WoE).
*   **Voz del Ing. Financiero:** El WoE me asegura que Basilea III aprobará el modelo, porque cada variable tendrá un "score" penalizador o premiador explicable.
*   **Tareas Detalladas:**
    1.  Aplicar algoritmos de *Fine Classing* y *Coarse Classing* a las variables continuas.
    2.  Calcular Métrica Information Value (IV) para cada variable y descartar las que tengan IV < 0.02.
    3.  Empaquetar la selección en un `scikit-learn Pipeline` o Feature Store ligero guardado por MLflow.
*   **DoD:** Pipeline de features entrenado y versionado como artefacto pickle. Listado final de variables retenidas para modelado.

---

## 📅 SPRINT 4: Champion Model y Scorecard (Finanzas & Data Science)
*   **Voz del Ing. Financiero:** Un "riesgo del 8% de mora" no se entiende en ventas. Necesito que el modelo devuelva un número del 300 al 850 (Score FICO).
*   **Tareas Detalladas:**
    1.  Entrenar el modelo baseline: Regresión Logística.
    2.  Hacer el map de regresión logística log-odds a los Puntos FICO usando PDO (Points to Double Odds) = 20 o 50.
    3.  Registrar métricas regulatorias: Gini Coefficient, KS-Statistic y ROC-AUC.
*   **DoD:** El modelo Regresión Logística y la Scorecard tabular están registrados en el registry de MLflow. ROC-AUC documentado > 0.70.

---

## 📅 SPRINT 5: Challenger Model y Explicabilidad SHAP (Data Science)
*   **Voz del Científico de Datos:** El XGBoost subirá el AUC 3 o 4 puntos, pero tenemos que abrirlo con SHAP. 
*   **Tareas Detalladas:**
    1.  Optimizar un XGBoost usando Tree Parzen Estimators (Optuna).
    2.  Construir Explicador Integrado usando `shap.TreeExplainer`.
    3.  Simular Calibración del Cut-off (Business Impact): ¿Qué porcentaje de morosos evitamos y qué porcentaje de clientes sanos rechazamos por error si el corte es 600 puntos?
*   **DoD:** Reporte `shap_analysis.md`, hiperparámetros óptimos en MLflow, y cálculo del impacto en negocio del Cut-off.

---

## 📅 SPRINT 6: Empaquetando la Inteligencia (Ing. Sistemas & Ing. Datos)
*   **Voz del Ing. de Sistemas:** El modelo ya no es código, ahora es un servicio.
*   **Tareas Detalladas:**
    1.  Retomar el "Walking Skeleton" del Sprint 1, inyectar el modelo pickeleado de MLflow al Docker container.
    2.  Desarrollar el endpoint `/predict` con validación estricta de `Pydantic` Schema.
    3.  Desarrollar endpoint `/explain` que retorne el array de impactos SHAP para renderizar en UI.
    4.  Pruebas de estrés de latencia.
*   **DoD:** Los endpoints de FastAPI reciben un JSON simulado y retornan un Score (Ej. 650) en menos de 500ms y pasan la validación de Test Unitarios (`pytest`). 

---

## 📅 SPRINT 7: Despliegue, Académico y Portafolio (Todos los Agentes)
*   **Voz del Arquitecto (Lead):** Es hora de presentarte al mundo. Esto tiene que brillar en tu CV.
*   **Tareas Detalladas:**
    1.  Levantar el contenedor en la máquina virtual Ubuntu LTS de Oracle Cloud (Free Tier).
    2.  Compilar el reporte escrito de investigación / tesis con la justificación de la variable temporal Boliviana.
    3.  Crear el archivo `AI_METHODOLOGY.md` explicitando el uso de Antigravity IDE y orquestación de Agentes.
    4.  Escribir el README perfecto para Github (Badges, Architecture Diagram, GIF del funcionamiento).
*   **DoD:** Github finalizado, modelo en la nube resolviendo peticiones reales desde cualquier Postman, y proyecto documentado como el pilar principal de tu portafolio laboral orientando a Riesgos e IA.
