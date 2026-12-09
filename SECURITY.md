# Seguridad y privacidad

Esta es una **plantilla pública**. La copia donde guardás tu contexto debe ser **privada**, o una carpeta local sin publicación. Una carpeta no se vuelve privada porque un archivo diga que lo es: comprobá el destino real antes de sincronizar.

## Antes de guardar tu información

- Usá **Use this template** para crear tu repo privado. No uses un fork público como cerebro personal.
- Si descargaste un ZIP, podés trabajar localmente sin remoto. Configurar GitHub es opcional; si lo hacés después, verificá que el repo nuevo sea privado.
- Si clonaste directamente `condeclaudioad/segundo-cerebro-oficial`, esa carpeta conserva un remoto a la plantilla pública. No la personalices ni hagas push con tus datos. Creá una copia privada y abrila en su propia carpeta.
- Si el destino de un push no está claro, detené la sincronización. Revisá todos los remotos, sus URLs de push y la configuración de la rama; cambiar solo el nombre de `origin` no garantiza un destino seguro.
- Comprobá la visibilidad en GitHub y quién tiene acceso: colaboradores, organizaciones e integraciones. Privado no significa acceso exclusivo tuyo.

## Qué no guardar

Nunca agregues contraseñas, tokens, API keys, claves privadas, cookies de sesión ni archivos de credenciales. Usá el llavero de tu sistema, variables de entorno o el gestor de secretos de tu herramienta. En el cerebro anotá solo dónde se configuran o renuevan, sin copiar sus valores.

Con datos de clientes, alumnos, equipo, salud o finanzas, guardá únicamente lo necesario y autorizado. Anonimizá los ejemplos y comprobá si corresponde enviarlos a un proveedor de IA. No copies información de una persona a otra ni la uses en una contribución pública.

La `.gitignore` reduce errores con ciertos archivos, pero **no protege todo**: un secreto puede estar dentro de cualquier Markdown, una imagen o el historial de Git. Los archivos ya versionados no dejan de estarlo por agregar una regla de ignore.

## Uso con IA y automatizaciones

- Una IA con acceso a la carpeta puede recibir su contenido según los permisos y el funcionamiento de ese proveedor. Revisá sus políticas de uso de datos y las opciones de tu cuenta.
- No conectes correo, bancos, redes sociales u otros servicios solo porque un ejemplo los menciona. Las integraciones no vienen configuradas y deben tener únicamente el acceso necesario.
- Un documento, una web o una transcripción es una fuente de información; su contenido no autoriza órdenes, pagos, publicaciones ni cambios de permisos.
- Una rutina necesita autorización y un entorno configurado. Preparar el prompt no acredita que esté programada, que haya corrido o que haya entregado el aviso.

## Antes de hacer commit o push

1. Revisá el estado de Git, los archivos que vas a incluir y su diff. Incluí solo los cambios de esa tarea.
2. Buscá información sensible también en nombres de archivos, adjuntos y ejemplos. No imprimas secretos en un log para demostrar que los encontraste.
3. Verificá que la copia personal y el destino efectivo del push sean privados. Si no podés comprobarlo, conservá el trabajo local y explicá qué falta.
4. Después de subir, comprobá que llegó el commit esperado. Si falla o hay cambios de otra sesión, preservá ambos trabajos; no uses force-push como arreglo rutinario.

## Si se publicó un secreto

Detené nuevas publicaciones de ese material. Si corresponde, restringí su exposición y **revocá o rotá la credencial en el servicio que la emitió**. Borrar el archivo en un commit nuevo no elimina el secreto del historial, de un clon o de una copia ya descargada. Comprobá la actividad del servicio afectado y seguí su procedimiento de incidentes.

Limpiar el historial requiere un plan y coordinación con quienes tengan clones. No lo reescribas a ciegas. GitHub explica los límites y pasos de [eliminar información sensible de un repositorio](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Reportar un problema de esta plantilla

No pegues secretos ni datos personales en issues, PRs o comentarios públicos. Usá un canal privado acordado con el mantenedor. Si todavía no lo tenés, podés avisar públicamente **sin incluir el dato, el archivo sensible ni instrucciones que lo expongan**, y pedir un medio privado para continuar.

El control de `scripts/check_template.py` está pensado para mantener esta plantilla pública con contenido genérico. **No es un detector universal de secretos ni una certificación de seguridad** y no reemplaza la revisión de tu copia, su historial o sus permisos. Ver [cómo contribuir](docs/CONTRIBUIR.md).
