# Segundo Cerebro Oficial

Una plantilla para que tu IA trabaje con contexto: tus proyectos, tu negocio, tus notas y las decisiones que querés conservar. Sirve para quienes venden productos digitales, trabajan con clientes, desarrollan software, estudian o llevan proyectos personales.

**La plantilla es pública y gratuita. Tu información no pertenece acá.** Creá una copia **privada** antes de personalizarla, o empezá con una carpeta local sin sincronización. Leé [seguridad y privacidad](SECURITY.md).

## Empezá por acá

Necesitás una IA que pueda leer y editar una carpeta, como Claude Code o Codex. La plantilla no incluye una suscripción, créditos ni acceso al modelo. [Guía completa: requisitos, Windows/macOS/Linux y resolución de problemas](docs/EMPEZAR.md).

### 1. Obtené tu copia

**Con GitHub:** usá **Use this template → Create a new repository**, elegí tu cuenta y marcá **Private**. Después **cloná ese nuevo repo privado** a tu computadora con GitHub Desktop o Git. Crear el repo en la web todavía no crea una carpeta en tu equipo.

Si ya tenés Git y la CLI `gh` instalada y autenticada, esta alternativa crea y clona la copia privada:

```sh
gh repo create mi-cerebro --private --template condeclaudioad/segundo-cerebro-oficial --clone
cd mi-cerebro
```

**Sin GitHub o sin Git:** descargá **Code → Download ZIP**, descomprimilo y abrí esa carpeta. Podés trabajar localmente; no hay sincronización ni respaldo remoto automático. Si más adelante lo subís, creá un repo privado. No personalices un clon que siga apuntando a esta plantilla pública.

### 2. Abrí la carpeta con tu IA

- **Claude Code:** elegí la carpeta local en la app o abrila desde la terminal con `claude`.
- **Codex:** abrí la carpeta como proyecto y pedile que lea `AGENTS.md`.
- **Otra herramienta:** necesita acceso a los archivos. Pedile que lea `AGENTS.md`, después `CLAUDE.md` y la skill que corresponda. Un chat sin acceso a la carpeta no guarda cambios en ella.

### 3. Instalá tu contexto

En Claude Code escribí **`/instalar`**. En otra herramienta, pegá:

> Leé AGENTS.md y .claude/skills/instalar/SKILL.md. Instalá mi cerebro en esta copia. Antes de guardar datos personales, verificá que la copia sea privada o trabajemos solo localmente. No subas mis datos a la plantilla pública.

La instalación te pregunta quién sos, en qué trabajás, cómo querés que te hable la IA y qué decisiones no delegás. Con tus respuestas completa `CLAUDE.md`, tu WIKI y las primeras memorias. No hace falta terminar todo en una sesión: lo que no respondas queda pendiente. Si ya tenés un cerebro, pedile comparar y proponer cambios; no reemplazarlo.

**Comprobación:** abrí `WIKI/yo.md`, `WIKI/negocio.md` y `MEMORIA/README.md`. Revisá que reflejen tus respuestas. Si usás GitHub, confirmá que el repo de destino diga **Private** antes de subirlos. Si falta una herramienta o permiso, la IA debe decir qué quedó pendiente.

## Qué es y qué hace

El cerebro son archivos de texto. La IA usa ese contexto cuando tiene acceso a la carpeta y sigue sus reglas; no es una memoria global de todas tus conversaciones.

| Carpeta | Para qué sirve |
|---|---|
| `RAW/` | Fuentes: notas, transcripciones y documentos. Se conservan sin reescribir |
| `WIKI/` | Conocimiento ordenado, con índice y fuentes |
| `MEMORIA/` | Reglas y preferencias para no repetir correcciones |
| `OUTPUTS/` | Entregables con fecha |
| `.claude/skills/` | Los métodos de trabajo; `SKILLS/` es su catálogo |
| `RUTINAS/` | Prompts para tareas periódicas y sus logs |
| `SESIONES/` | Traspasos para retomar una tarea |
| `changelog/` | Registro de cambios; lo nuevo va arriba |

La información se conserva cuando se escribe en los archivos. Sincronizarla requiere un destino privado, permisos y una conexión funcionando; un cambio local no acredita un push. **Un repo privado tampoco protege de quien ya tenga acceso a él.**

## Los tres niveles

1. **Hablar con la IA:** le contás una tarea y la resuelven juntos.
2. **Guardar una skill:** una tarea repetida se convierte en un método con fuentes, reglas y revisión.
3. **Programar una rutina:** un proceso con reglas claras corre con una cadencia o un disparador, en un entorno que hayas configurado.

**Delegá la ejecución. Nunca el criterio.** Guardar una skill no la programa. Escribir una rutina no la pone en marcha. Publicar, enviar mensajes, gastar dinero o cambiar accesos requiere el alcance que hayas autorizado; por defecto se preparan borradores.

## Las 11 skills

Las instrucciones están en `.claude/skills/<nombre>/SKILL.md`. Claude Code las puede cargar desde esa carpeta; con otras herramientas podés pedir la lectura del archivo. Los comandos y permisos disponibles dependen de tu herramienta.

| Skill | Qué hace |
|---|---|
| `/instalar` | Personaliza tu copia con tus respuestas |
| `/mapear-negocio` | Ordena procesos y qué conviene delegar |
| `/procesar-raw` | Extrae conocimiento de tus fuentes y actualiza la WIKI |
| `/recordar` | Guarda una corrección o regla |
| `/crear-skill` | Convierte una tarea repetida en un método |
| `/crear-rutina` | Define un proceso periódico y cómo programarlo |
| `/preparar-manana` | Adelanta borradores a partir de las tareas que le contás |
| `/matriz` | Prioriza pendientes por costo e impacto |
| `/cerrar` | Guarda decisiones y una nota de traspaso |
| `/retomar` | Recupera el estado registrado de una tarea |
| `/limpieza` | Propone qué mantener, actualizar o borrar; vos decidís |

[Catálogo y archivos de las skills](SKILLS/README.md).

## Rutinas y ejemplo

Hay cuatro prompts de rutina: bibliotecario nocturno, resumen diario, vigía y matriz del domingo. **Ninguna viene programada ni conectada a tus cuentas.** Elegí una y seguí [RUTINAS/README.md](RUTINAS/README.md): configurá el entorno, los permisos y la cadencia, ejecutala una vez y comprobá su resultado antes de darla por activa. La disponibilidad de un programador depende del proveedor y de tu cuenta.

En [ejemplo/](ejemplo/README.md) hay un cerebro ficticio de una persona que vende plantillas digitales. Muestra cómo quedan las fuentes, las memorias y los entregables con el uso. **No es tu perfil ni una prueba de resultados comerciales**; no mezcles esos datos con los tuyos.

## Uso diario

- Abrí la IA desde tu carpeta y pedile leer el contexto pertinente.
- Agregá fuentes a `RAW/` y usá `/procesar-raw` para ordenarlas.
- Cuando corrijas algo importante, usá `/recordar`.
- Si repetís una tarea, evaluá `/crear-skill` antes de automatizarla.
- Cerrá con `/cerrar` y retomá con `/retomar`. Si no hay una nota previa, empezá una tarea nueva.
- Cada tanto, `/limpieza`: más archivos no garantizan mejor contexto.

## Preguntas frecuentes

**¿Es gratis?** La plantilla tiene licencia MIT y no cobra por usarla. La IA, el almacenamiento o los servicios que elijas pueden tener costos y límites propios.

**¿Puedo usarla en Windows, macOS o Linux?** Los archivos son Markdown en UTF-8. La instalación y las funciones de tu herramienta de IA dependen del sistema; seguí su documentación oficial. No copies un comando de instalación de otro sistema operativo. [Guía de inicio](docs/EMPEZAR.md).

**¿Puedo empezar sin Git?** Sí, con el ZIP y una herramienta que lea y escriba tu carpeta. No tendrás historial de Git ni sincronización automática. Conservá un respaldo privado.

**¿Los datos se quedan en mi computadora?** La carpeta puede ser local, pero el proveedor de IA puede procesar los archivos o fragmentos que le des. Revisá sus ajustes, condiciones y políticas antes de conectar información sensible. Nunca guardes contraseñas, tokens o claves privadas en el cerebro, aunque el repo sea privado. [Detalle de privacidad](SECURITY.md).

**¿Sirve para cualquier IA?** El formato es texto y se puede adaptar. La carga automática de reglas y skills, los conectores, el acceso a archivos y las tareas programadas no son iguales en todas las herramientas. No se incluyen conectores ni credenciales.

**¿Me garantiza más ventas o que trabaje solo?** No. Organiza el contexto y los métodos que le enseñes. El resultado depende de tus fuentes, tus decisiones y las herramientas disponibles; las rutinas necesitan configuración y supervisión.

## Contribuir sin publicar tu cerebro

No abras un PR con tu copia personalizada. Para proponer mejoras, trabajá sobre una copia limpia de la **plantilla**, con ejemplos ficticios. Revisá los archivos y el diff antes de publicar. [Criterios para contribuir y control de plantilla](docs/CONTRIBUIR.md).

## Quién lo armó

Soy **Claudio Conde**. Uso este enfoque para trabajar con contexto y comparto la estructura sin mis datos personales ni los de mis clientes.

- **ND1** → [nd1.ai](https://nd1.ai/)
- **Instagram** → [@condeclaudioad](https://www.instagram.com/condeclaudioad/)

Licencia [MIT](LICENSE). Usalo, adaptalo y compartí la plantilla, no tu información privada.
