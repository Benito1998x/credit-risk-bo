# Backlog y Tareas: Sprint 1 (Infraestructura, Datos y Academia)

## EPI-1: Setup del Laboratorio Académico (Investigador & MLOps)
- [x] Configuración de Entorno Virtual (`.venv`) y archivo `requirements.txt` base (dvc, mlflow, pandas, fastapi, uvicorn, bs4, requests).
- [x] Inicialización de Git (`git init`), `.gitignore`, commit inicial y enlace a GitHub.
- [x] Creación de artefacto `docs/AI_METHODOLOGY.md` declarando a los 5 skills como co-pilotos del proyecto para cumplir normativa anti-plagio universitario.
- [ ] Conectar **DagsHub** al repositorio de GitHub (`Benito1998x/credit-risk-bo`).
- [ ] Configurar tracking remoto interactivo: `dvc remote add origin [DAGSHUB_URL]` y `mlflow set_tracking_uri([DAGSHUB_URL])`.

## EPI-2: Ingesta Inmutable (Ingeniería de Datos)
- [ ] Uso de API Kaggle (`~/.kaggle/kaggle.json` requerido) para descargar masivamente los splits de *Home Credit Default Risk 2018*.
- [ ] Aplicar `dvc add` sobre la carpeta `data/raw` vaciando los CSVs masivos. Push de DVC.
- [ ] Construcción de script `src/data/download_macro_bo.py` (Scraper) que ataque BCB y ASFI. Salida = `data/external/macro_bolivia.csv`.

## EPI-3: Walking Skeleton (Ingeniería de Sistemas)
- [ ] Creación de `src/api/main.py` (FastAPI Hello World con endpoint de salud).
- [ ] Creación de un `Dockerfile` hiper-ligero (Python 3.11 Slim) que exponga este FastAPI.
- [ ] Prueba local de Docker (`docker build` y `docker run`) verificando puerto 8000 activo.
- [ ] Despliegue de este contenedor en el Server Oracle Free Tier y verificación vía IP pública.

## EPI-4: Alineación de Reglas de Join (Data Science)
- [ ] Creación del draft `docs/plan/temporal_join_rules.md` dictando cómo se emparejará el cliente `X` del mes relativo `Y` de Kaggle con la inflación/mora del mes calendario real Boliviano (ej. Marzo 2026).
