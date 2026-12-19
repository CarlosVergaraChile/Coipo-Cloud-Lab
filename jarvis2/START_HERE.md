# JARVIS 2.0 — Registro maestro inicial
Fecha: 2026-12-19. Estado: diseño, no desplegado.
Autoridad: Carlos Vergara del Río. Aprobó rediseño desde fundamentos, continuidad entre proveedores y registro persistente.
## Decisiones
- Preservar JARVIS actual; trabajar en rama jarvis-2 aislada.
- Recuperar literalmente las 13 reglas originales de Harvey/JARVIS; no sustituirlas por reconstrucciones. Regla 14: Pareto, estabilizar soluciones suficientemente buenas sin sacrificar requisitos críticos.
- Núcleo ligero, eficaz, eficiente, independiente de ChatGPT; Google Cloud candidato, no decisión arquitectónica congelada.
- Contrapartes prioritarias Gemini y DeepSeek; considerar Claude, Codex, Grok, Manus, Perplexity y AI Studio según capacidades verificadas.
- No gastos adicionales sin autorización. No credenciales ni datos sensibles en registros. No modificar producción.
## Protocolo de relevo
Leer este archivo y los registros versionados antes de trabajar. Registrar cada avance con fecha, agente, tarea, decisión, evidencia, bloqueo y próximo paso. No declarar pruebas no ejecutadas. Si cambia el agente, continuar desde último commit; no depender del historial de chat. Usar ramas separadas para trabajo paralelo y revisión cruzada. No asumir que todos los agentes tienen acceso: verificarlo.
## Estado y evidencia
JARVIS Cloud Run consultado 17:32 UTC: 2 workers online de 3, 95 tareas completadas, 39 fallidas acumuladas, 0 pendientes. Memoria consultada: 0 reglas y 0 hechos. Buzón GitHub activo; recepción efectiva y recuperación aún por verificar.
## Próximo paso exacto
Recuperar las 13 reglas originales y conceptos desde repositorios, Drive y conversaciones; registrar fuentes. Solicitar diseños independientes a Gemini y DeepSeek, comparar antes de implementar. Crear CONSTITUTION.md, ARCHITECTURE.md, STATE.md, DECISIONS.md, LESSONS.md, TASKS.json y TESTS.md conforme se recuperen datos; este archivo es el registro inicial canónico.
## Aceptación
Operación sin ChatGPT y sin Lenovo para tareas esenciales; tres proveedores independientes; revisión cruzada; persistencia y reasignación; reglas compartidas; control de costos; prueba real HealthEye. Pareto no permite omitir requisitos críticos.
