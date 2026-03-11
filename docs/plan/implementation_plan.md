# Plan de Implementación: Sistema de Scoring Crediticio en Contexto Boliviano

## Descripción del Proyecto
Desarrollo de un sistema end-to-end de Scoring Crediticio (Probabilidad de Default - PD) diseñado para el entorno financiero y microfinanciero de Bolivia. El sistema utiliza datos masivos internacionales (Home Credit) adaptados estadísticamente al contexto macroeconómico boliviano actual mediante la ingesta de indicadores del Banco Central de Bolivia (BCB) y la Autoridad de Supervisión del Sistema Financiero (ASFI). 

## Objetivos
*   **Construir un motor dual de Scoring:** Un modelo "Champion" transparente (Regresión Logística + Scorecard FICO Baseilínea) y un modelo "Challenger" (XGBoost) explicable mediante SHAP.
*   **Demostrar gobernanza MLOps:** Desplegar el sistema en Oracle Cloud Free Tier mediante FastAPI y Docker, versionando los datos (DVC) y trazando los experimentos (MLflow).
*   **Transparencia de IA:** Asegurar la trazabilidad absoluta del código construido utilizando Antigravity IDE (Agentes de IA Orquestados).

## Justificación
### 1. Justificación Laboral (Portafolio)
Los bancos y fintechs buscan perfiles que no solo corran modelos en Jupyter Notebooks, sino que dominen el ciclo de vida del dato. Desplegar una API documentada, utilizar DVC para el versionado y evidenciar el uso de IA como "programador par" (Pair-Programming) posiciona al candidato como un Ingeniero de Machine Learning moderno y Senior.
### 2. Justificación Académica
El uso de aprendizaje automático en riesgo crediticio a menudo choca con regulaciones debido a su opacidad (cajas negras). Este proyecto aporta valor académico al proponer una metodología de *Domain Adaptation* (transferencia de riesgo global a un escenario macroeconómico local boliviano), documentada bajo rigor científico y reproducible, cumpliendo los preceptos de validación de Basilea III.

---

## Metodología: DS-Scrum Ágil
Se aplicará una adaptación de CRISP-DM mezclada con iteraciones ágiles de Scrum, estructurada para proyectos de Data Science:

*   **Sprints:** Ciclos cortos y funcionales. Cada Sprint debe entregar un artefacto funcionando (ej. un notebook EDA, un endpoint API, un reporte PDF).
*   **Definition of Done (DoD):** Nada está completo si el código no está en Git, el experimento no está en MLflow y el dato no está atado a DVC.
*   **Revisión Inter-Agentes:** Al final de cada iteración, el arquitecto líder consultará a los 4 *Skills* orquestados (Ciencia, Datos, Sistemas, Finanzas) para validar la calidad de la entrega.

---

## Plan de Ejecución Ágil Corregido (Próximos Pasos)

### ÉPICA 1: Fundamentos de Datos y Walking Skeleton MLOps
*Basado en la corrección de Sistemas (Fail Fast) y Datos (Join Temporal).*

#### Sprint 1: Infraestructura MLOps, Adquisición de Datos y Despliegue Base
- **[NUEVO]** `config/project_config.yaml`: Archivo centralizado de parámetros.
- Inicialización de Repositorio Git, DVC (para Kaggle Home Credit) y servidor local MLflow.
- **[NUEVO]** `src/data/download_macro_bo.py`: Script de scraping para BCB/ASFI.
- **[CRÍTICO] Docker Walking Skeleton:** Creación inmediata del `Dockerfile` base con FastAPI respondiendo un endpoint `/health` y prueba de despliegue en Oracle Cloud ARM A1.
- **[NUEVO]** Unificación Base (Join Temporal): Definir script para alinear tiempos de Home Credit (2018) con series de tiempo macroeconómicas.

#### Sprint 2: Exploración de Datos (EDA) Académico y Feature Selection
- Análisis univariado y bivariado estructurado en Jupyter Book/MkDocs para trazabilidad académica.
- **[CRÍTICO]** Entregable obligatorio: Diccionario de variables depurado (`lista_variables_candidatas_v1.txt`) basado en calidad y distribución, eliminando el ruido inicial.
- Documentación de hallazgos para revisión literatura / Tesis.

### ÉPICA 2: Modelado Champion y Challenger (Futuro)
*Basado en la corrección de Ciencia de Datos e impacto Financiero.*
- **Sprint 3 (Feature Engineering):** Pipeline WoE / Coarse Classing. Filtro estricto: retener solo variables con **Information Value (IV) > 0.02**.
- **Sprint 4 (PD Baseline):** Entrenamiento Regresión Logística, Calibración de Scorecard (300-850 puntos). 
- **Sprint 5 (Modelado Avanzado):** Entrenamiento XGBoost, Reporte Explicabilidad SHAP y **Calibración del Punto de Corte (Cut-off rate)** para impacto en negocio (Cálculo esperado de Aprobación vs Mora).

### ÉPICA 3: Expansión de Servicios y Portafolio (Futuro)
- **Sprint 6:** Expansión del API en Oracle Cloud (Inyectar el modelo pickle al Walking Skeleton del Sprint 1, añadir endpoint `/predict` y `/explain`).
- **Sprint 7:** Dashboard de monitoreo, documentación académica AI_METHODOLOGY y reporte financiero final para despliegue de portafolio web.
