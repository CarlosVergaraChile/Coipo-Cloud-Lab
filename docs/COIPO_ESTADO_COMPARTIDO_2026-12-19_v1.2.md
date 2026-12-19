# COIPO — Estado compartido de coordinación IA
**Fecha de corte:** 19-12-2026 (Chile) · **Versión:** 1.2 · **Clasificación:** uso interno, no publicar.
**Propósito:** punto de partida común para ChatGPT, Claude, Gemini, DeepSeek, Perplexity, Codex y Antigravity. Este archivo documenta el estado; no habilita ejecución autónoma. Ante conflicto con planes anteriores sobre JARVIS, prevalece la decisión de congelar nuevos desarrollos hasta una prueba concluyente.

## Actualización vigente v1.2 — PoC GitHub → ChatGPT exitosa (19/12/2026)
**Autorización:** Carlos respondió afirmativamente a la prueba controlada. Se utilizó únicamente el repositorio privado Coipo-Cloud-Lab, sin workflows detectados en la rama principal, una rama aislada y un archivo sintético, sin código ni datos sensibles. La prueba no utilizó JARVIS, n8n, polling programado ni nuevas APIs contratadas.

| Hito | Hora de Chile (UTC−3) | Evidencia |
|---|---|---|
| Automatización webhook creada | 14:03:06 | Evento de PR con filtro exacto COIPO-POC-WEBHOOK-20261219-01, sin programación temporal |
| PR abierta | 14:03:10 | [PR #2](https://github.com/CarlosVergaraChile/Coipo-Cloud-Lab/pull/2), rama lab/webhook-poc-20261219-01, commit 95270b073a063d2e82783116c6da6aa380bc4cc6, sin fusionar |
| Evento encolado | 14:03:28.857 | Registro de ejecución de la tarea COIPO prueba webhook |
| Inicio de ejecución | 14:03:32.343 | Registro in_progress |
| Ejecución finalizada | 14:04:03.109 | Registro completed, resultado publicado sin fallo ni solicitud de intervención |
| Automatización pausada | 14:04:18.506 | Verificación is_enabled=false, schedule_status=paused |

**Resultado:** 22,3 s desde apertura de PR hasta comienzo de ejecución; 30,8 s de ejecución; 53,1 s aproximadamente desde apertura hasta resultado completo. El agente informó recepción del evento, verificación de PR #2, título, fecha, estado sin fusionar y lectura exacta del marcador:
```text
COIPO-POC-20261219-01
Marcador sintético de prueba GitHub → ChatGPT.
Sin información de clientes, secretos ni código ejecutable.
No fusionar.
```
La lectura independiente del archivo de la rama fue contrastada con el resultado: [marcador](https://github.com/CarlosVergaraChile/Coipo-Cloud-Lab/blob/lab/webhook-poc-20261219-01/lab/webhook-poc-20261219-01.txt). Resultado íntegro, sin errores reportados, chat de ejecución independiente publicado; no se acredita que Carlos ya lo haya visto. La automatización se pausó después de un único registro exitoso. PR #2 permanece abierta y sin fusionar por trazabilidad. No se alteró código productivo ni visibilidad del repositorio.
**Conclusión:** primer circuito real nativo GitHub → ChatGPT verificado: evento, arranque, lectura autorizada de rama y resultado publicado. No implica entrega automática a los chats de otras IAs, disponibilidad ilimitada ni coordinación multiproveedor completa. Sin contratación, nuevo servidor o API de pago; la ejecución consume la cuota aplicable de ChatGPT.
**Próximo paso propuesto (sin activar aún):** repetir el circuito con un solo encargo publicado por un agente externo ya existente (preferentemente Codex o Antigravity con acceso autorizado) y comprobar si ChatGPT lo recibe y produce un resumen verificable. No desplegar ni programar JARVIS. Mantener la notificación solo lectura y la autorización humana antes de cualquier escritura o habilitación permanente. Así se prueba el primer intercambio real entre agentes, no solo un modelo.
Esta sección prevalece sobre la PoC pendiente que aparece en v1.1.

## Actualización histórica 19/12/2026 — v1.1 (prevalece sobre propuesta v1.0)
**Hecho confirmado por Carlos:** la cuenta de Claude es Free. El navegador no funcionó para validar su sesión. Claude respondió directamente que las funciones de delegación/tareas y Claude Code no están disponibles en Free y reportó ambigüedad sobre conectores. No confirmó licencia institucional en UNAB. No se contrató ni instaló nada.
**Verificación primaria:** la comparación oficial de Anthropic https://claude.com/pricing enumera Claude Code y tareas delegadas/programadas en Pro; Free sí enumera conexión de aplicaciones, pero no confirma acceso a cada conector en la cuenta de Carlos. No es necesario cambiar de plan. Mantener Claude Free como auditor independiente/manual y explorar beneficio académico solo si existe sin costo.
**Hallazgo prioritario:** OpenAI documenta tareas activadas por eventos (webhooks) en ChatGPT para cuentas elegibles Plus/Pro, incluidas actividades de PR de GitHub, mensajes de Gmail y Slack. Consultar https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt y https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt. Esto cubre parte del cuello de botella sin polling. No se ha creado ni activado ninguna tarea y el evento exacto/alcance de la cuenta requiere una prueba autorizada. ChatGPT demostró en el turno previo lectura/escritura de un mismo checkpoint en Drive y GitHub privado y comprobación de integridad, no coordinación automática.
**Gemini:** documentación https://support.google.com/gemini/answer/17094710?hl=en describe programación, monitores Gmail y de temas en cuenta personal AI Pro/Ultra con requisitos; no prueba acceso efectivo ni disparador GitHub. Usar Gemini Pro para investigación/Drive, sin nueva suscripción.
**Decisión operativa recomendada, pendiente de confirmación de Carlos:** sustituir P0 Claude por P0 ChatGPT Plus, como única interfaz ejecutiva inicial; Claude Free auditor manual; Gemini Pro investigación y Drive; Codex/Antigravity ejecución técnica; DeepSeek/Perplexity contraste; GitHub privado registro; Drive memoria; n8n reserva. JARVIS congelado. No afirmar que ChatGPT delega automáticamente a las sesiones independientes de estos proveedores. Eso sigue siendo brecha sin resolver.
### Próxima PoC propuesta, no activada
1. Preparar un único evento GitHub (actividad de pull request en repositorio privado exclusivamente de prueba, fuera de producción; verificar que el evento está disponible en la cuenta y seleccionar filtro específico).
2. Instrucción: leer el checkpoint y la PR de prueba, devolver notificación y resumen a Carlos, sin escribir en repositorios, sin enviar correos, sin ejecutar código ni delegar agentes. Un solo disparo de prueba controlado. Mantener autorización manual y permisos mínimos.
3. Éxito: una respuesta verificable por evento, con identificador PR, fecha, resumen, sin polling permanente, sin cambios no autorizados y costo adicional cero. Registrar resultado, luego desactivar la tarea de prueba si se autoriza crearla. No activarla sin autorización expresa.
4. Si no está habilitada, revisar Gemini Pro y n8n existente; no construir una nueva infraestructura. GitHub Faculty sigue pendiente, no es requisito para probar ChatGPT.
**Protocolo:** esta actualización sustituye la prioridad Claude de las secciones 4–5 anteriores; los acuerdos de seguridad y prueba aislada continúan vigentes. El acceso de todas las IAs a la memoria todavía no está comprobado.

## 1. Mandato de Carlos
- Empresa unipersonal de consultoría y desarrollo: optimizar tiempo efectivo y resultados de negocio. No crear otro producto para administrar las IAs.
- Un único punto conversacional de entrada, capaz de entregar encargos, seguir resultados, conservar contexto y supervisar documentos/proyectos; usar Google Drive, GitHub, OneDrive y herramientas existentes.
- Integrar antes que desarrollar. Costo adicional cero o prácticamente cero; aprovechar suscripciones existentes, en particular académicas, antes de contratar APIs o servicios.
- No instalar, pagar, desplegar, borrar, fusionar PRs, habilitar automatizaciones ni modificar producción sin autorización específica. Guardar este documento sí fue autorizado.
- Realidad operativa: Lenovo ThinkPad T495 y Android. No asumir disponibilidad de funciones exclusivas de macOS ni de productos por país/plan.
- Evitar polling permanente. Preferir eventos/webhooks cuando estén comprobados y sean seguros.

## 2. Historia y estado de partida
COIPO representa coordinación de capacidades de IA con dirección humana, no una autonomía total demostrada. JARVIS fue un esfuerzo de integración que no alcanzó resultados operacionales satisfactorios para Carlos. No significa que todo el trabajo técnico previo carezca de valor.
- Documentos históricos del 12/12 describen GitHub como buzón, JARVIS como interfaz y Antigravity como integrador. Referencias históricas: coipo-auto PR146 (autonomía), PR154 (continuidad), PR161 (rol Antigravity), PR166 (reglas), PR167 (Paperclip). No se recertificó su estado actual.
- Resultados anteriores reportados en fuentes recuperadas: tres encargos concurrentes en 355,26 s; Codex 15/15 pruebas; Antigravity/Ollama 25/25 y 13/13 validaciones; JARVIS PR119, 30/30 pruebas Python y comprobación sintáctica JS. No se reejecutaron hoy y no demuestran coordinación integral entre proveedores. Claude, DeepSeek y work constaban no disponibles en aquella prueba.
- Se había comprobado lectura de información privada de Drive por ChatGPT. No quedó probado el circuito autónomo completo.
- El diagnóstico profesional independiente del 19/12 recomienda no construir COIPO-Orchestrator y no presentar HealthEye como SaaS autónomo. El trabajo de los productos se mantiene separado: no se altera HealthEye, AquaEye ni NovisEye.
- El repositorio CarlosVergaraChile/coipo-auto es **público**, verificado por metadatos de GitHub el 19/12, a pesar de que su README dice “Registro privado de coordinación PMOA”. No subir allí memoria interna, credenciales, datos personales ni vínculos privados. Se seleccionó Coipo-Cloud-Lab (privado) para la copia documental; no se cambian visibilidad ni permisos.

## 3. Investigación conjunta del 18/12 — síntesis atribuida
Fuente: fragmentos pegados por Carlos el 19/12 y recuperación de historial disponible. No es transcripción completa. Las citas de proveedores se distinguen de las verificaciones independientes del 19/12.

### Gemini
Respaldó el enfoque riguroso de Claude: distinguir modelos y coordinación de agentes, dejar fuera Perplexity Personal Computer si es incompatible con el equipo, comprobar Cowork/rutinas en la cuenta, usar solo copias de 3–5 documentos de prueba, y recurrir a n8n/Activepieces si Claude requiere gastos nuevos. Una sola entrada útil antes que una orquesta compleja.

### Perplexity
Investigó alternativas y concluyó que no encontró producto comercial que cubra todas las condiciones. Primera opción condicionada: Claude Cowork + Claude Code (plan elegible); segunda: n8n o Activepieces como capa de eventos; tercera: Perplexity Computer para tareas multimodelo internas. Diferencia crítica: un producto que utiliza modelos GPT/Claude/Gemini no coordina por ello las sesiones, conectores y proyectos de Carlos en esas cuentas. Disponibilidad efectiva de Claude, Perplexity, Workspace Studio y OneDrive/n8n pendiente. Los incidentes de pérdida de datos mencionados por Perplexity son antecedentes aportados, no recertificados en esta sesión: la regla operativa es permisos técnicos mínimos, copias y aprobación humana, no confiar solo en prompts.

### DeepSeek
Propuso somora (thenaxon/somora_agent), autohospedado, como opción cercana al uso de suscripciones existentes. Sugirió evaluar Perplexity Computer sin instalación y somora aislado. La propuesta sobre coordinación real en cuentas distintas requiere corrección: los motores CLI pueden usar autenticaciones de suscripciones, pero ello no acredita acceso a conversaciones/proyectos/conectores de las aplicaciones web de cada proveedor. El fragmento de DeepSeek suministrado termina incompleto en la PoC.

### Claude / ChatGPT (historial recuperado)
El informe de Claude, según la recuperación, priorizó Cowork y Claude Code; la respuesta de las 23:40 UTC del 18/12 advirtió que somora era experimental y no ofrecía aislamiento suficiente; no instalar. Congelar nueva construcción de JARVIS; probar Claude antes de crear otra capa. La búsqueda de historial posterior confirmó prioridad de suscripciones académicas sin nuevos gastos. Se intentó una autenticación Google que no concluyó satisfactoriamente según el registro recuperado; se pasó a la orientación para GitHub Education, categoría Faculty, con certificado UNAB y traducción. No hay evidencia de aprobación de GitHub Education ni resultado exitoso de la PoC de Claude. No guardar códigos de autenticación ni documentos de identidad en GitHub. No reintentar autenticaciones automáticamente.
**Limitación:** no se recuperó el texto íntegro del chat ni el informe original completo de Claude; historial y archivos previos son resúmenes, no pruebas en vivo.

## 4. Verificación documental independiente de 19/12
| Solución | Evidencia actual y límites | Estado operativo |
|---|---|---|
| Claude Cowork + Claude Code | La documentación de Claude Code describe tareas alojadas en nube y eventos GitHub/API. La guía de seguridad aconseja aprobación manual en tareas sensibles; usar computadora tiene riesgos fuera del aislamiento. No prueba acceso en nuestra cuenta ni que Claude coordine otros proveedores. | Primera verificación de cuenta, sin gasto ni activar tareas. |
| somora | README describe servidor local con memoria compartida y delegación entre sus propios agentes. Documentación de modelos declara acceso mediante Claude Agent SDK, Codex CLI y Antigravity CLI; Claude web connectors no están disponibles en sus sesiones. No prueba acceso a proyectos/chats existentes ni garantías de seguridad/costo. | Solo investigación; no instalar, conectar tokens ni ejecutar. |
| Perplexity Computer | Según informe aportado: ejecución multimodelo y tareas prolongadas; disponibilidad web/plan Chile y disparador GitHub pendientes. Distinguir Computer de Personal Computer. | Reserva sin gastos; no ampliar plan. |
| n8n | Disponible según Carlos; su potencial es capa de webhooks/eventos, no coordinación mágica de chats. Costos y alcance de credenciales/API por verificar. | Reutilizar solo si Claude no resuelve; no desplegar nuevas instancias. |
| Activepieces | Candidato de eventos descrito por Perplexity; no aporta valor suficiente respecto de n8n sin evidencia adicional. | No instalar. |
| Gemini Tasks / Workspace Studio, Microsoft Copilot, Manus, OpenClaw | Comparativa de terceros no es prueba de acceso efectivo, permisos ni cuota local. | Sin acción; no sumar complejidad. |
| JARVIS | Experimento histórico; no satisface aún necesidad de entrada única fiable. | Congelar nuevas modificaciones; no apagar/desmantelar servicios existentes sin orden. |

Fuentes primarias consultadas:
- Claude Code: https://code.claude.com/docs/en/overview (tareas programadas y eventos).
- Claude Cowork, seguridad: https://support.claude.com/es/articles/13364135-usa-claude-cowork-de-forma-segura
- somora: https://github.com/thenaxon/somora_agent y https://github.com/thenaxon/somora_agent/blob/main/docs/models.md
Referencias aportadas por Perplexity, pendientes de recertificación según necesidad: https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork ; https://code.claude.com/docs/en/routines ; https://www.perplexity.ai/hub/products/computer ; https://www.activepieces.com/mcp/webhook

## 5. Decisión operativa provisional y única próxima prueba
**No continuar programando JARVIS. No elegir una nueva infraestructura.**
P0: confirmar desde la propia cuenta de Claude (no comprar plan) si Cowork y tareas cloud de Claude Code están disponibles. Comprobar menú, plan, cuota y posibilidad de configurar evento GitHub sin activarlo. Si no están disponibles, registrar motivo y pasar a n8n existente como reserva, verificando costo cero. La postulación académica GitHub Faculty sigue pendiente por separado: verificar su estado, no suponer aprobación ni vincularla a disponibilidad de Claude.
P1 (solo después de P0, aprobación de Carlos y permisos reales restringidos): carpeta de prueba con 3–5 documentos ficticios/copias no críticas, repositorio privado de prueba sin workflows, autorización manual para conectores; no permisos globales “Always allow”. Instrucción: leer documentos, listar títulos y resumir por documento, devolver resultado/registro, sin modificar archivos; comparar inventario y hashes o revisiones antes/después. Diseñar, no activar, un disparador por evento GitHub. 
Criterios de aceptación: acceso comprobado, resumen rastreable, evidencia fechada, cero cambios no autorizados, costo adicional cero, cero polling sostenido, tiempo de prueba menor a 60 minutos. Si falla alguno, marcar bloqueado/parcial y cerrar la prueba, documentando el motivo. No escalar a producción.
P2: solo con prueba exitosa y autorización separada, evaluar entrega inter-agente con un único encargo de prueba y evidencia end-to-end. No confundir uso de modelo/CLI con coordinación de cuenta independiente.

## 6. Protocolo de continuidad para TODAS las IAs
1. Leer este estado antes de proponer cambios. GitHub privado como fuente versionada de este estado; Drive como copia documental. No asumir sincronización automática; cotejar versión, fecha y discrepancias.
2. Reportar cada encargo con identificador, objetivo, responsable, insumos, fecha, estado (PENDIENTE / EN CURSO / BLOQUEADO / COMPLETADO VERIFICADO), resultado y evidencia exacta, costos/permisos y siguiente acción.
3. Un único siguiente encargo activo por defecto; evitar bucles de investigación, paralelización que colisione y desarrollos por costos hundidos.
4. Separar información verificada (fuente + prueba), reportada por otros agentes, hipótesis y pendiente. No declarar un resultado sin evidencia.
5. Cualquier eliminación, escritura de código, cambio de permisos, acceso a datos sensibles, despliegue, pago o automatización necesita autorización humana independiente. Las credenciales deben permanecer en los mecanismos de autenticación autorizados.
6. Al terminar una prueba devolver aquí una propuesta de actualización breve y versionada, sin cambiar otras IAs ni producción.
7. Para que cada IA use este estado, su conector debe tener acceso autorizado a la copia privada; no se ha probado el acceso de todas ellas. No hacer público el repositorio ni ampliar permisos para facilitarlo.

## 7. Registro de fuentes de continuidad
- Fragmentos de Gemini, Perplexity y DeepSeek aportados por Carlos el 19/12/2026.
- Recuperación de contexto del chat 18/12 (resumen parcial, incluida continuación durante noche del 18/12 Chile).
- COIPO_historia_fuente_NotebookLM.md (12/12/2026), lectura íntegra; COIPO-diagnostico-ampliado-identidad.md (19/12/2026), revisado. Ambos documentos históricos permanecen intactos.
- Metadatos actuales de GitHub y carpeta COIPO - Carpeta Única 2026, comprobados el 19/12/2026.
- Documentación primaria de Claude y somora señalada arriba.
**Estado histórico v1.0:** recopilación y publicación interna documental; ninguna PoC ejecutada, ninguna nueva automatización activada, ningún despliegue efectuado. La propuesta anterior de validar Claude Cowork fue reemplazada por la actualización v1.1 al comienzo de este documento.
