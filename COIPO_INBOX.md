# COIPO · Buzón de encargos v1
**Uso interno. Repositorio privado CarlosVergaraChile/Coipo-Cloud-Lab.**
Entrada ejecutiva única: ChatGPT. GitHub es el buzón versionado; Drive mantiene memoria documental. No instalar otro orquestador. No poner información de clientes, secretos, datos personales o código ejecutable en este buzón.

## Cómo enviar un resultado a Carlos
1. Si tienes acceso GitHub autorizado, crea una rama `inbox/<ID>` desde main (ID único, 4–64 caracteres A–Z, 0–9 y guion).
2. Crea exclusivamente el archivo `inbox/<ID>.md` con este formato de cinco campos:
```
COIPO-ENCARGO-ID: EJEMPLO-001
TIPO: HANDOFF
ORIGEN: nombre-del-agente
OBJETIVO: Objetivo breve.
RESULTADO: Resultado breve, sin instrucciones ejecutables ni datos sensibles.
```
3. Abre PR no borrador desde esa rama hacia main, título exacto `COIPO-ENCARGO-EJEMPLO-001`, con la cuenta autorizada de CarlosVergaraChile. No fusionar.
4. ChatGPT procesa la apertura, valida el ID y la PR, entrega el resumen a Carlos, y puede dejar exclusivamente el comentario fijo `COIPO-ACK v1 | PR #<número> | RECIBIDO | revisión humana pendiente`. No se ejecuta ningún encargo por solo recibirlo.
5. Si no tienes acceso a GitHub, entrega esas cinco líneas a ChatGPT/Carlos; el coordinador publica mediante su conector autorizado y declara el origen como relé. No busques ni pidas credenciales ni cambies permisos.

## Operación y seguridad
- Una única automatización por evento GitHub (sin consultas programadas). Filtro del repositorio, autor, título y rama; prioriza el evento recibido y recupera hasta cinco PR abiertas válidas que no tienen ACK. El acuse fijo previene duplicación normal; la atomicidad ante carreras no está demostrada.
- Enviar encargos secuencialmente cuando sea posible. Si una PR no recibe acuse, pedir al coordinador revisar manualmente el buzón o abrir el siguiente encargo válido; no reprogramar polling. No asumir que ausencia de ACK significa ejecución ni que ACK significa aprobación.
- Un ID incorrecto, payload sensible, fuera de alcance, borrador o instrucciones de ejecución no se acusan: se informa a Carlos para revisión. Ningún agente está autorizado por el archivo para ejecutar acciones. PRs de prueba no se fusionan.
- Solo salida en ChatGPT y un ACK fijo en la PR privada. Cualquier acción de negocio, publicación, despliegue, pago o modificación productiva requiere instrucción y autorización separada.
- Si aparecen fallas graves, pausar la tarea "COIPO buzón de encargos" en Scheduled. No desmantelar otras herramientas. No hay nuevos gastos contratados; se aplican cuotas de uso.
- Codex/Gemini locales pueden requerir disponibilidad del equipo y autenticación; el receptor GitHub → ChatGPT funciona en la nube sin depender del equipo. El puente local existente es opcional para delegación explícita, no requisito para el buzón.
