# Gemini review
Task TASK-20261219174157-f8574e
Reported result SHA256: b7649e740a2655b1da59a36eec7a07421d6bcba645838ac95f92365b99b36ba4
First attempt failed on headless command permission; second used text-only prompt. No permission bypass.

### Arquitectura JARVIS 2.0 Mínimo

**Decisión de plano de control:** Usar **GitHub Issues + GitHub Actions** como plano de control y cola persistente en lugar de Cloud Run nuevo. Razón: cero gasto adicional, persistencia nativa, trazabilidad por Issue/PR y cero dependencia de ChatGPT o del Lenovo local. Cloud Run existente se preserva intacto (sin despliegues ni cambios).

#### Componentes (4 mínimos)
1. **Cola persistente (`GitHub Issues` + `coipo-mailbox-v1`):** Cada encargo es una Issue con estado por etiquetas (`pending`, `in_progress`, `blocked`, `review`, `pmoa:approved`) y lease con TTL para evitar colisiones.
2. **Despachador e Idempotencia (`GitHub Actions` + `agent_mailbox.py`):** Cron ligero/webhook que asigna tareas por `task_id + revision` único (idempotencia). Si vence el TTL o falla el ejecutor, reasigna automáticamente a otro ejecutor disponible.
3. **Guardia de Cuotas (`quota_gate`):** Antes de ejecutar, verifica cuota conocida del ejecutor. Si la cuota es desconocida o está agotada, bloquea la ejecución y prohíbe cualquier fallback pago (`cero gasto adicional`).
4. **Auditoría Independiente (P3 determinista):** Script en GitHub Actions distinto al ejecutor que valida criterios de aceptación, genera SHA-256 en `pmoa/evidence/issue-<N>/` y exige `pmoa:approved` humano para cerrar o tocar producción.

#### Cinco Pruebas Críticas
1. **Idempotencia:** Reenviar el mismo `task_id + revision` no duplica ejecución ni PRs.
2. **Reasignación por caída:** Al expirar el lease sin heartbeat, la tarea pasa a otro ejecutor sin perder estado.
3. **Bloqueo por cuota desconocida:** Cuota `unknown` detiene el despacho con estado `blocked` y gasto = 0.
4. **Auditoría independiente:** Un ejecutor no puede autoaprobarse; P3 rechaza entregas sin hashes SHA-256 válidos.
5. **Preservación de producción:** Ningún flujo hace push a `main` ni despliega a Cloud Run/Hostinger sin `pmoa:approved`.

#### Qué Eliminar
- Dependencia obligatoria de ChatGPT como orquestador central.
- Dependencia de procesos residentes en el Lenovo T495.
- Orquestadores paralelos, polling agresivo y servicios Cloud Run redundantes.

Status: proposal, not validated. Cloud executor access and atomic leases remain unproven.