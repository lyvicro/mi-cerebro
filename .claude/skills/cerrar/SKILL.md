---
name: cerrar
description: Cierra la sesión dejando todo guardado — commitea lo que vale, escribe la nota de traspaso en SESIONES/ y actualiza el índice, para retomar mañana sin reexplicar nada. Usar con /cerrar, "cerremos", "me voy", "dejá todo guardado".
disable-model-invocation: true
---

# /cerrar — que mañana arranques en 15 segundos

En orden, sin pedir permiso para cada paso:

1. **Lo aprendido, a su lugar.** Si en la sesión hubo una decisión, va al tema de `WIKI/` que corresponde. Si hubo una corrección que vale para siempre, `/recordar`. Si hubo un entregable, a `OUTPUTS/`. Entrada arriba en `changelog/AAAA-MM.md`.
2. **Nota de traspaso** en `SESIONES/AAAA-MM-DD-<tema-corto>.md`, con exactamente esto:

```markdown
# <tema>
<fecha y hora>

## Qué quedó hecho
- (concreto, con archivos)

## Qué quedó a medias
- (o "nada")

## El próximo paso exacto
- (una sola acción, escrita para pegarla como prompt)

## Contexto que no está escrito en otro lado
- (qué se decidió y por qué, qué se probó y no funcionó)
```

3. **Índice:** línea **arriba** en `SESIONES/index.md` con el link.
4. **Guardado.** Después de escribir la nota y su índice, revisá `git status --short` y el diff si hay Git. Incluí esos archivos junto con los cambios propios pertinentes, revisá lo preparado y commiteá. Sincronizá solo según la verificación de privacidad de `CLAUDE.md`. En modo local guardá y reabrí los archivos, sin exigir Git ni push.
5. Cerrá con una línea: *"Mañana: `/retomar <tema>`."*

La nota es para tu yo de mañana, no para lucirse. Corta.
