# Hallazgos iniciales — 2026-11-25

- `ingenieriadegestion-web`: API contents devuelve 404 «This repository is empty». No es fuente oficial comprobada.
- `cartera-staging`: README declara portal estático, destino /cartera/ y rama main; esto no demuestra despliegue activo. No utilizar esa ruta para piloto porque puede estar en producción. No tocar su automatización.
- `respaldo-webs-hostinger`: README declara respaldo del 20/10/2026 y contiene HealthEye; repositorio mixto protegido, no modificar ni desplegar. Sus instrucciones de copiar a raíz public_html no son seguras para esta iniciativa.
- `coipo-orchestrator`: especificación MVP n8n/OAuth2 Gmail; no equivale a `ai-pr-orchestrator`, que describe revisión de PR con múltiples proveedores y claves API. No consolidar sin revisar implementación y dependencias.
- `maquina-orquestadora-gl-strategic`: README describe coordinación adaptativa; implementación pendiente de revisar.

## Diseño de piloto (no ejecutado)
Crear en el futuro un destino exclusivo, por ejemplo /laboratorio-deploy/ de ingenieriadegestion.cl, solo tras comprobar que no existe ni tiene dependencias y recibir autorización. Artefacto sintético independiente, sin datos ni enlaces a aplicaciones. No conectar repositorios mixtos, no usar main de cartera ni public_html raíz. Verificar HTTP y hash del artefacto, ausencia de archivos extra, respaldo y rollback. No activar workflows, webhooks ni credenciales en esta fase.

## Próxima iteración
Revisar manifiestos y workflows de orquestadores, luego familias de estándares y SAM. Registrar evidencia y mantener congelados repositorios con asociación incierta a HealthEye.
