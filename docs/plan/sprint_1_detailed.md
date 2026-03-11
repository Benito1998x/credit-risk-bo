# Detalle de Ejecución: Sprint 1 (Infraestructura, Datos y Academia)
*Orquestación expandida a 5 Agentes (Incluyendo Investigador Académico)*

**Objetivo del Sprint:** Garantizar que el entorno sea un laboratorio científico inviolable. Ni una sola línea de código para modelado se escribirá hasta que la infraestructura en la nube, el control de versiones (Data + Code + Experiments) y la extracción automatizada de datos (BCB/ASFI) estén funcionando y auditados.

---

## 🗣️ Mesa Redonda: Debate de Tareas del Sprint 1

**Agente Investigador (Academia):** 
> *"Para que esto sirva para una tesis, debe haber un 'Cuaderno de Laboratorio'. MLflow fungirá como esto, pero necesito un artefacto que registre nuestra metodología de IA:* `docs/AI_METHODOLOGY.md`*. Además, los datos crudos originales de Kaggle NUNCA deben sobreescribirse; deben ser inmutables (read-only) tras el* `dvc add`*."*

**Agente de Ingeniería de Datos (Pipelines):** 
> *"De acuerdo. Yo crearé la estructura del proyecto hoy mismo (Carpetas `data/raw`, `src`, `notebooks`). Mi peso principal en este Sprint será el script `src/data/download_macro_bo.py`. Necesito extraer por lo menos el valor del Dólar y la Inflación del Banco Central de Bolivia para poder hacer el join después."*

**Agente de MLOps / Sistemas (Infraestructura):** 
> *"No esperaremos a la semana 8 para probar Oracle Cloud. En este Sprint 1 crearé el `Dockerfile` básico con FastAPI (Walking Skeleton). Y redactaré el `docker-compose.yml`. Así, si Oracle Free Tier nos deniega la instancia ARM, pivoteamos a AWS de inmediato y no perdemos la tesis."*

**Agente de Ciencia de Datos (Modelado):** 
> *"Mi trabajo en este Sprint 1 es definir la lógica de **alineación temporal**. El dataset de Kaggle (Home Credit) no tiene años exactos. Diseñaré la regla de anclaje: ej. 'Simulation Year = 2018', para que MLOps y Datos construyan las reglas de join con el histórico macroeconómico."*

**Agente Financiero (Negocio):** 
> *"Excelente. Asegúrense de que el script de scraping baje la Tasa Informativa (TRe) y las Resoluciones ASFI sobre Cartera en Mora. Sin eso, el proyecto es puro código sin alma financiera boliviana."*

---

## 📋 Backlog de Tareas (Tickets para el Usuario y Antigravity)

A continuación, la lista granular de tareas (To-Do) para ejecutar en la máquina local o entorno cloud durante los próximos días:

### EPI-1: Setup del Laboratorio Académico (Investigador & MLOps)
1.  [ ] Configuración de Entorno Virtual (`.venv`) y archivo `requirements.txt` base (dvc, mlflow, pandas, fastapi, uvicorn, bs4, requests).
2.  [ ] Inicialización de Git (`git init`) y configuración estricta de un `.gitignore` para no subir `.env` ni `data/`.
3.  [ ] Creación de artefacto `docs/AI_METHODOLOGY.md` declarando a los 5 skills como co-pilotos del proyecto para cumplir normativa anti-plagio universitario.
4.  [ ] Configuración de MLOps: `mlflow ui` local inicializado.
5.  [ ] Configuración DVC: `dvc init` y establecimiento del remote storage (Storage Local temporal, preparándolo para Cloud DVC).

### EPI-2: Ingesta Inmutable (Ingeniería de Datos)
6.  [ ] Uso de API Kaggle (`~/.kaggle/kaggle.json` requerido) para descargar masivamente los splits de *Home Credit Default Risk 2018*.
7.  [ ] Aplicar `dvc add` sobre la carpeta `data/raw` vaciando los CSVs masivos. Push de DVC.
8.  [ ] Construcción de script `src/data/download_macro_bo.py` (Scraper) que ataque BCB y ASFI. Salida = `data/external/macro_bolivia.csv`.

### EPI-3: Walking Skeleton (Ingeniería de Sistemas)
9.  [ ] Creación de `src/api/main.py` (FastAPI Hello World con endpoint de salud).
10. [ ] Creación de un `Dockerfile` hiper-ligero (Python 3.11 Slim) que exponga este FastAPI.
11. [ ] Prueba local de Docker (`docker build` y `docker run`) verificando puerto 8000 activo.
12. [ ] (Tarea al usuario): Despliegue de este contenedor en el Server Oracle Free Tier y verificación vía IP pública.

### EPI-4: Alineación de Reglas de Join (Data Science)
13. [ ] Creación del draft `docs/plan/temporal_join_rules.md` dictando cómo se emparejará el cliente `X` del mes relativo `Y` de Kaggle con la inflación/mora del mes calendario real Boliviano (ej. Marzo 2026).

---
**Nota al Analista Humano:** Este plan maximiza tu control y trazabilidad. Si ejecutas en orden, al final de la semana tendrás despliegue real en Oracle, datos versionados, un esqueleto de backend y el cimiento de la Tesis/Portafolio listo. 
¿Empezamos por EPI-1 ejecutando bash local?
