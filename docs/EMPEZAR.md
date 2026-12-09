# Empezar: una copia que sea tuya

Elegí entre una copia privada en GitHub o una carpeta local. Las dos usan los mismos archivos; solo la primera prepara la sincronización con GitHub.

## Qué necesitás

| Para… | Necesitás |
|---|---|
| Leer la plantilla | Un navegador o un editor de texto |
| Usarla con IA | Una herramienta con permiso para leer y editar tu carpeta, y el acceso al modelo que esa herramienta requiera |
| Trabajar solo localmente | El ZIP descomprimido; Git y GitHub no son obligatorios |
| Guardar versiones con Git | Git instalado y una identidad de autor configurada |
| Sincronizar con GitHub | Tu cuenta, un repo privado, autenticación y permiso sobre ese repo |
| Usar el atajo `gh` | La CLI de GitHub instalada y autenticada; es opcional |
| Ejecutar una rutina | Un entorno y programador compatibles, los permisos que requiera y una primera ejecución verificada |

La plantilla no instala programas, crea cuentas, conecta servicios ni programa rutinas por su cuenta. No incluyas claves en un prompt de instalación.

## Opción A · Copia privada desde la web

1. Abrí [la plantilla oficial](https://github.com/condeclaudioad/segundo-cerebro-oficial).
2. Elegí **Use this template → Create a new repository**. Poné un nombre, por ejemplo `mi-cerebro`, y elegí **Private** antes de crearla.
3. Entrá a **tu repo nuevo** y comprobá que diga **Private**. No continúes sobre la página de la plantilla ni sobre un fork público.
4. Cloná tu copia: con GitHub Desktop podés elegir **File → Clone repository**, seleccionar tu repo privado y una carpeta local. Por terminal, copiá la URL de **Code** de tu propio repo:

   ```sh
   git clone https://github.com/TU-USUARIO/mi-cerebro.git
   cd mi-cerebro
   ```

   Reemplazá `TU-USUARIO` y el nombre del repo; autentícate con el método que GitHub te ofrezca. No pegues un token dentro de la URL ni lo guardes en el cerebro.
5. Abrí esa carpeta local con tu IA. El repo que creaste en la web no aparece en la computadora hasta clonarlo.

## Opción B · Atajo con GitHub CLI

Solo si ya tenés Git y `gh` instalados y autenticados:

```sh
gh repo create mi-cerebro --private --template condeclaudioad/segundo-cerebro-oficial --clone
cd mi-cerebro
```

Si el nombre ya existe, elegí otro. No reemplaces ni borres un cerebro anterior para hacer lugar. Antes de personalizar, comprobá en GitHub que la copia creada sea privada.

## Opción C · ZIP y trabajo local

1. En la plantilla, elegí **Code → Download ZIP** y descomprimilo.
2. Abrí la carpeta descomprimida con tu IA. No hace falta iniciar Git para empezar con tus notas.
3. Al instalar, elegí trabajar localmente y dejar GitHub para después. Si la herramienta no puede escribir archivos, pedile que lo diga; una respuesta en el chat no cambia la carpeta.
4. Conservá un respaldo privado. El ZIP no trae una conexión para sincronizar tus cambios.

Si después querés sincronizar, primero creá un repo **privado**, revisá lo que vas a subir y seguí [la guía de seguridad](../SECURITY.md). No subas tu carpeta personalizada al repositorio público de la plantilla.

## Abrir la IA e instalar tu contexto

- **Claude Code:** seleccioná la carpeta local en tu app o, si usás la CLI instalada, entrá a la carpeta y ejecutá `claude`. Escribí `/instalar`.
- **Codex:** abrí la carpeta como proyecto. Pedile: «Leé AGENTS.md y .claude/skills/instalar/SKILL.md e instalá mi cerebro en esta copia».
- **Otra IA con acceso a archivos:** pedile leer los mismos archivos. Si no reconoce `/instalar`, la instrucción en lenguaje natural sirve para que encuentre la skill; eso no le agrega permisos que no tenga.

Respondé las preguntas sin compartir credenciales. Si algo no corresponde a tu actividad o todavía no lo sabés, pedí dejarlo pendiente. La instalación debe reflejar tus respuestas; el ejemplo ficticio de `ejemplo/` no es tu perfil.

Al terminar, revisá los archivos creados y pedile resolver una primera tarea pequeña con tu contexto. La instalación no conecta automáticamente chats anteriores, correo, redes sociales o cuentas de anuncios.

## Windows, macOS y Linux

La plantilla usa archivos Markdown en UTF-8; no necesita una plataforma de hosting ni una base de datos. Elegí la versión y las instrucciones oficiales de tu herramienta para tu sistema operativo.

Los comandos de instalación, el nombre del ejecutable de Python y algunos comandos de shell varían. No copies instrucciones de Bash en PowerShell o CMD sin comprobar su equivalente. Si no tenés `rg`, la IA puede buscar con las herramientas de archivos disponibles; no necesita instalarlo solo para leer el cerebro.

## Si algo no funciona

| Lo que ves | Qué comprobar |
|---|---|
| No encuentro la carpeta después de crear el repo en GitHub | Falta clonar tu repo privado a la computadora |
| `/instalar` no se reconoce | Estás en la carpeta correcta; pedí leer `.claude/skills/instalar/SKILL.md` con una instrucción normal |
| La IA no ve mis archivos | La carpeta debe estar abierta y la herramienta necesita permisos de lectura; el chat por sí solo no los obtiene |
| Git pide nombre y email | Configurá tu identidad de autor; si querés evitar publicar tu email, usá el correo `noreply` de tu cuenta de GitHub |
| GitHub rechaza la copia o el push | Revisá la cuenta autenticada, la visibilidad y tus permisos. No cambies el repo a público para destrabarlo |
| Hay otro trabajo en la carpeta | Conservá sus cambios; no hagas reset, borrado o force-push para seguir una guía |
| `/retomar` no tiene una sesión previa | Es normal al comenzar. Pedí iniciar una tarea y cerrarla con una primera nota de traspaso |
| Una rutina no dejó resultado | Comprobá que se haya programado y ejecutado; un archivo de prompt solo no corre |

## Documentación oficial

Enlaces consultados el **3/12/2026**; las interfaces, requisitos y disponibilidad pueden cambiar:

- [Claude Code: plataformas e instalación](https://code.claude.com/docs/en/overview).
- [Codex: inicio oficial](https://developers.openai.com/codex/quickstart/) (actualmente redirige a la documentación de ChatGPT).
- [Git: instalación por sistema](https://git-scm.com/install/).
- [GitHub: crear un repo desde una plantilla](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).
- [GitHub: clonar tu repositorio](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).
- [GitHub CLI: `gh repo create`](https://cli.github.com/manual/gh_repo_create).

[Volver al README](../README.md) · [Seguridad y privacidad](../SECURITY.md)
