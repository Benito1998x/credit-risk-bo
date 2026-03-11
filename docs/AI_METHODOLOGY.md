# Metodología Académica de Uso de Inteligencia Artificial
*Documento de Transparencia y Trazabilidad*

## 1. Declaración de Co-Autoría Asistida (Pair-Programming)
Este proyecto de Scoring Crediticio ha sido desarrollado utilizando asistencia de Inteligencia Artificial mediante **Antigravity IDE** y el modelo subyacente (LLM). La titularidad intelectual, el diseño de negocio y las directrices del proyecto pertenecen exclusivamente al autor humano. La IA se ha utilizado unívocamente como un motor de aceleración de código (Pair-Programmer) y simulador de arquitectura.

## 2. Marco de Orquestación: Las 5 Voces (Agent Teams)
Para garantizar la eliminación del sesgo algorítmico y el razonamiento plano, el desarrollo asistido no se basó en "prompts simples". Se diseñó una arquitectura de orquestación donde el código y las decisiones fueron filtradas por 5 *Skills* o perfiles académicos y técnicos distintos simulados por el LLM:

1.  **Agente de Ingeniería de Datos:** Responsable de la vectorización de Pandas/DuckDB y control DVC, garantizando un pipeline que no colapsa en memoria.
2.  **Agente de Ciencia de Datos:** Responsable de la explicabilidad del modelo y mitigación de caja negra mediante SHAP.
3.  **Agente de Ingeniería de Sistemas (MLOps):** Responsable de la contenedorización Docker y servicio FastAPI resiliente.
4.  **Agente Financiero:** Responsable de adaptar las métricas (AUC/Gini) al lenguaje de negocio de Basilea III y provisiones bancarias.
5.  **Agente Investigador Académico:** Responsable de exigir rigor reproducible en todos los pasos (Semillas fijadas, validaciones causales, zero Data Leakage).

## 3. Limitantes de la IA y Supervisión Humana
*   **Decisiones Finales:** Toda hipótesis sobre el uso de variables macroeconómicas bolivianas (Inflación BCB, Mora ASFI) fue inyectada direccionalmente por el autor humano.
*   **Validación:** Ningún output generado por las skills fue tomado como "Ground Truth". El código generado pasó obligatoriamente por un ciclo de QA manual y verificación contra la literatura académica financiera pertinente.

---
*Este documento exime al proyecto de caer en políticas universitarias o corporativas de "código fantasma" (Ghost-coding), transparentando el uso moderno de herramientas de vanguardia.*
