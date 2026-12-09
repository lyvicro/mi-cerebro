---
name: instalar
description: Instala el segundo cerebro para una persona nueva. Le hace preguntas con opciones sobre ella, su negocio y cómo trabaja, completa CLAUDE.md, crea WIKI/yo.md, WIKI/negocio.md y sus primeras memorias, verifica el destino privado o el modo local y deja los archivos listos. Usar con /instalar, "instalá mi cerebro", "empezar" o cuando CLAUDE.md todavía tiene llaves dobles {{ASÍ}}.
argument-hint: "[opcional: una sección para rehacer, ej. \"negocio\"]"
---

# /instalar — tu cerebro con contexto propio

Objetivo: que al terminar, la persona tenga **su** cerebro (no una plantilla) y haya resuelto una primera cosa real con él.

## 0 · Verificá el destino ANTES de pedir datos

Esta skill personaliza una copia para una persona. Si te pidieron auditar o mejorar la plantilla pública, **no instales ni completes sus placeholders**.

- Si los campos del perfil de `CLAUDE.md` ya están completos, ofrecé rehacer solo la sección indicada. No pises una instalación ni mezcles datos entre carpetas.
- Primero resolvé dónde se guardará el cerebro. Ofrecé: **A) copia privada en GitHub**; **B) solo local por ahora**. No recolectes respuestas personales en la plantilla pública mientras se resuelve.
- **A · GitHub privado:** si existen Git y una copia local, inspeccioná `git remote -v`, `git remote get-url --push --all origin` y las configuraciones de destino (`branch.<rama>.pushRemote`, `remote.pushDefault`, `url.*.pushInsteadOf`). Identificá la cuenta/repo efectiva y verificá `PRIVATE` con `gh repo view <cuenta/repo> --json nameWithOwner,visibility` o el panel de GitHub. Si no podés comprobarlo, frená la personalización y guiá a crear/clonar una copia privada. Nunca basta con que la URL sea distinta de la plantilla.
- Si la URL es `condeclaudioad/segundo-cerebro-oficial`, otro repo público, un fork público o un destino desconocido, **no escribas datos ni hagas push**. Guiá a `Use this template → Create a new repository → Private`, después clonar **esa copia**. No cambies la visibilidad del recurso público para resolverlo. No alcanza renombrar `origin` a `plantilla`: puede quedar como destino de push.
- **B · Solo local:** usá una carpeta nueva descargada como ZIP (sin `.git`) o una copia sin remotos de push. Si la carpeta actual tiene remotos públicos/desconocidos, guiá a la carpeta ZIP nueva antes de personalizar. No inicialices Git ni sincronices por inferencia. No hace falta cuenta GitHub ni `gh` para este modo.
- No instales programas, conectes proveedores ni copies credenciales como parte de estas comprobaciones. Si falta una herramienta, explicá la alternativa de [docs/EMPEZAR.md](../../../docs/EMPEZAR.md) y continuá local cuando corresponda.

## 1 · Bienvenida (3 líneas, no más)

> Vamos a armar tu segundo cerebro. Son 3 tandas de preguntas cortas, casi todas con opciones. Con eso tu IA ya sabe quién sos, qué hacés y qué decisiones no delegás nunca.

## 2 · Las preguntas — en 3 tandas, con opciones y tu recomendación

Si tu herramienta tiene un selector de opciones (por ejemplo `AskUserQuestion` en Claude Code), usalo. Si no, numeradas en texto, para que conteste tipo `1B 2A 3C`. **Siempre una opción marcada como (reco) y siempre "otra" para escribir libre.** Nunca más de 4 preguntas por tanda.

**Tanda 1 · Vos**
1. ¿Cómo te llamo? *(libre)*
2. ¿En qué zona horaria vivís? A) Buenos Aires / Montevideo · B) Ciudad de México · C) Bogotá / Lima · D) Madrid · E) otra
3. ¿Cómo querés que te hable? A) Directo y corto: veredicto + acción, el detalle en archivos **(reco)** · B) Explicativo, paso a paso · C) Depende de la tarea
4. ¿En qué idioma trabajamos? A) Español **(reco si escribió en español)** · B) Inglés · C) Mezcla

**Tanda 2 · Tu actividad o proyecto**
1. ¿Qué tipo de negocio tenés? A) Productos digitales (cursos, ebooks, plantillas) · B) Servicios / agencia / consultoría · C) Software / app · D) Ecommerce físico · E) Creador de contenido · F) Todavía no tengo, estoy arrancando · G) Estudio, trabajo o proyecto personal (sin ventas)
2. ¿En qué etapa estás? Si hay negocio: A) Idea · B) Primeras ventas/testeo · C) Oferta validada · D) Estable. Si es personal/estudio/trabajo: A) Empezando · B) En marcha · C) Quiero ordenar o mejorar un sistema existente.
3. En una línea: **qué vendés y a quién, o cuál es el objetivo de tu proyecto.** *(libre — ofrecé un ejemplo: "plantillas de finanzas para freelancers que cobran en dólares")*
4. Solo si hay clientes: ¿por dónde llegan? *(varias; si no aplica, saltá esta pregunta)* A) Anuncios pagos · B) Contenido orgánico (IG, TikTok, YouTube) · C) Referidos · D) Prospección directa · E) Marketplaces · F) Todavía ninguno

**Tanda 3 · Cómo trabajás**
1. ¿Con qué IA trabajás? A) Claude Code **(reco: a la mayoría le alcanza)** · B) Codex · C) Las dos · D) Otra IA con acceso autorizado a archivos
2. ¿Qué decisiones NO querés delegar nunca? *(varias)* A) Precios y ofertas · B) Qué se publica con mi nombre · C) Mensajes a clientes (la IA deja borrador, yo envío) · D) Devoluciones y plata · E) Cuánto se gasta en anuncios · F) Contratar o despedir · G) otra
3. Confirmá el modo elegido en el paso 0: A) Copia privada verificada en GitHub · B) Solo local por ahora. No vuelvas a pedir permisos ya resueltos; si cambia el destino, volvé a verificarlo antes de sincronizar.
4. ¿Qué es lo que más repetís en la semana? *(libre, opcional — es la semilla de tu primera skill)*

## 3 · Escribí

1. **`CLAUDE.md`**: reemplazá cada `{{...}}` con sus respuestas, en una línea cada uno; en el título de la sección, cambiá "(lo completa `/instalar`; el detalle vive en" por "(detalle en". **Borrá el bloque de aviso** que empieza con *"¿Ves llaves dobles…"*. No cambies nada más del archivo.
2. **`RAW/AAAA-MM-DD-instalacion.md`**: las respuestas tal cual, como *"declaración de <nombre> del <fecha>"*. Es la fuente de todo lo que sigue.
3. **`WIKI/yo.md`**: quién es, zona, tono, herramientas, decisiones que no delega, lo que más repite. Con link a la fuente.
4. **`WIKI/negocio.md`**: tipo, etapa, qué vende, a quién, canales, y una sección **"Lo que todavía no sé"** con los huecos (precio, números, oferta principal…). Anotá el objetivo que la persona declaró según su actividad. No impongas un negocio, un ritmo de testeo ni campañas a quien estudia, vende servicios o todavía está explorando. Si falta ese dato, queda pendiente.
5. **`MEMORIA/`**: tres memorias con el formato de `MEMORIA/README.md`:
   - `zona-horaria.md` (regla): toda hora en su zona.
   - `como-hablarme.md` (preferencia): el tono elegido.
   - `decisiones-que-no-delego.md` (regla): la lista, con *"la IA prepara, yo decido"*.
   Sumalas al índice de `MEMORIA/README.md`.
6. **`WIKI/index.md`**: convertí las filas de `yo.md` y `negocio.md` en links (`[yo](yo.md)`, `[negocio](negocio.md)`) y sacá el "(nace con…)". En Temas, sacá el "_(vacío…)_".
7. **`changelog/AAAA-MM.md`** (mes actual): creá el archivo con `# Changelog — <mes> <año>` y la primera entrada **arriba**: *"Instalé mi segundo cerebro"* + archivos creados.

## 4 · Verificá antes de decir "listo"

- Buscá `{{` en `CLAUDE.md`: no deben quedar placeholders del perfil ni el aviso inicial. Podés usar la búsqueda del editor; `rg`/`grep` son opcionales. No reemplaces placeholders de ejemplos o instrucciones por datos inventados.
- Reabrí `WIKI/yo.md`, `WIKI/negocio.md` y una memoria. Si algo no coincide con lo que contestó, corregilo.

## 5 · Guardado y sincronización

- **Solo local:** guardá los archivos y reabrilos. No hace falta Git; no corras `git init`, commit ni push sin que la persona elija ese flujo. Indicá "instalado local, sin sincronización".
- **Copia privada verificada:** aplicá `CLAUDE.md`, sección Sincronización y privacidad, también en esta primera subida. Revisá archivos y diff; prepará únicamente los archivos de la instalación que acabás de crear/modificar, sin `git add -A` indiscriminado. Commit después de revisar lo preparado, y push solo al destino privado explícito verificado. No incluyas cambios ajenos ni credenciales.
- **Todavía no hay copia privada:** la instalación en GitHub no está lista. Ofrecé crear la copia con `gh repo create <nombre> --private --template condeclaudioad/segundo-cerebro-oficial --clone` si `gh` ya existe y está autenticado, o con los pasos web de `docs/EMPEZAR.md`. Ejecutalo si la persona autorizó crear esa copia. Verificá el resultado privado y abrí esa carpeta antes de personalizar; nunca uses la carpeta pública como destino provisional de datos.
- Un error de autenticación o red no se resuelve publicando ni ampliando permisos. Conservá el trabajo local, explicá el bloqueo y no declares un push que no ocurrió.

## 6 · El primer valor (no lo dejes con una carpeta vacía)

Cerrá con 3 opciones:
- **A) Mapear tu negocio en los 3 niveles** con `/mapear-negocio` **(reco: en 10 minutos sabés qué automatizar primero)**
- **B) Tirar algo a `RAW/`** (una nota, una transcripción) y correr `/procesar-raw`
- **C) Convertir lo que más repetís en tu primera skill** con `/crear-skill` *(si contestó la pregunta 3.4, nombrá esa tarea)*

Y una línea sobre `ejemplo/`: *"En `ejemplo/` tenés un cerebro ficticio con 3 meses de uso, para ver a dónde se llega. Podés borrarlo cuando quieras."*

## Reglas

- No inventes respuestas. Si deja algo vacío, queda como *"pendiente"* en `negocio.md`.
- Nada de datos sensibles: si pega una key o una contraseña, no la guardes y avisale.
- Toda la instalación en el idioma que eligió.
