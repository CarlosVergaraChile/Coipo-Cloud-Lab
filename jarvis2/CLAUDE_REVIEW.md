# Claude review
Task TASK-20261219174646-7bae30
Reported SHA256 98cc780274d2bcfc01843dd81e7bdd06d2bb5366d10eaefa98fb4861dddb4ca8
Review of summary, not full Gemini text.

**Auditoría de la propuesta JARVIS 2 (GitHub Issues/Actions)**

No tengo el texto de la propuesta, así que audito el diseño tal como lo describe tu resumen.

**Fallos críticos**

1. **Cuota de Actions.** Las colas y despachos en Actions consumen minutos y cuota. En repos privados esa cuota es limitada y su saldo es difícil de consultar de forma fiable. Si el despacho depende de ella, la regla "cuota desconocida bloquea gasto" puede dejar el sistema parado, o gastar sin saberlo.
2. **TTL de leases sin reloj fiable.** Issues no ofrece compare-and-swap. Dos workers pueden reclamar la misma tarea a la vez, porque etiquetas y comentarios no son atómicos. Además, los desfases de reloj y los reintentos de Actions pueden hacer que un lease venza mientras la tarea sigue en ejecución.
3. **Idempotencia task+revision.** La clave solo sirve si se comprueba antes del efecto externo. Si no hay una marca de "ya ejecutado" que se escriba de forma atómica, un reintento duplica el efecto.
4. **Auditoría determinista.** Los comentarios de Issues se pueden editar, así que no son un registro inmutable. Sin una cadena de hashes (SHA-256) y un commit firmado, la auditoría no se puede verificar.
5. **Independencia de ChatGPT y Lenovo.** Si GitHub es el único bus, se convierte en un punto único de fallo. Además, el equipo Lenovo no puede ser el único worker que ejecuta las tareas.
6. **Producción intacta.** Falta una barrera técnica. Los workflows con permisos de escritura o secretos podrían tocar Hostinger o Cloud Run. Hace falta una lista blanca de acciones y `permissions: read` por defecto.

**Alternativa mínima**

- **Cola y lease:** un archivo JSON por tarea en una rama `queue/`. El lease se toma con un push fast-forward, que es atómico, y lleva `expires_at` y `owner`.
- **Idempotencia:** la clave `task_id+rev` se registra en el commit antes del efecto.
- **Auditoría:** un log append-only con cadena de hashes en el mismo repositorio.
- **Despacho:** sin Actions. Un script local, `pmoa/agent_mailbox.py` o un cron, sondea la cola. Actions queda solo para CI de lectura.
- **Gasto:** un flag `budget_known` en cada tarea. Si es falso, la tarea se bloquea en estado `blocked`.
- **Independencia:** cualquier agente (ChatGPT o Lenovo) puede leer y escribir la cola mediante git. Ninguno es obligatorio.
