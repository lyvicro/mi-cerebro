# Contribuir a la plantilla

Este repositorio comparte una estructura genérica. Tu cerebro personalizado, sus notas y sus resultados permanecen en tu copia privada o local.

## Un cambio revisable

1. Partí de una copia limpia de la plantilla y creá una rama para el cambio. No trabajes sobre tu copia personal para enviar un PR.
2. Usá ejemplos ficticios. No incluyas datos de clientes, alumnos, cuentas, operaciones reales, rutas de tu computadora ni archivos de credenciales.
3. Revisá `git status`, los archivos a incluir y el diff. Agregá solo lo pertinente; un archivo sin seguimiento no es automáticamente algo que deba publicarse.
4. Comprobá los enlaces y las rutas que cambiaste. Si renombrás una skill, actualizá el catálogo y las instrucciones que la llaman.
5. Describí qué problema resuelve el cambio y qué verificaste. No presentes una lectura de Markdown como si hubieras probado una instalación con todos los modelos y sistemas operativos.

## Control para mantener la plantilla pública

`scripts/check_template.py` es un control local para la **plantilla**, pensado para detectar errores de estructura y contenido que no debería incorporarse al material público. Seguí sus instrucciones y revisá sus resultados antes de publicar un cambio.

No es obligatorio para usar tu cerebro personal. No es un escáner universal de secretos, no revisa por sí solo toda tu cuenta de GitHub y no demuestra que el historial esté limpio. Un resultado sin hallazgos solo cubre las reglas y archivos que el control efectivamente revisa.

Antes de enviar un cambio público, revisá también [SECURITY.md](../SECURITY.md). Si encontrás un dato sensible, no lo copies en un issue o PR para demostrarlo.
