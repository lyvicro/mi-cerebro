---
name: retomar
description: Retoma donde quedaste leyendo la última nota de traspaso de SESIONES/ y el changelog, y verifica contra el estado real del repo. Usar con /retomar, "¿dónde quedamos?", "sigamos con lo de ayer".
argument-hint: "[opcional: tema]"
---

# /retomar — de vuelta en contexto en 15 segundos

1. Abrí `SESIONES/index.md` y la nota más nueva (o la del tema que te pasaron). Si todavía no hay notas, decí "primera sesión" y usá `WIKI/index.md`; no inventes un traspaso.
2. Mirá las 3 entradas de arriba del changelog del mes si existe; si falta, usá el último mes disponible. `git log --oneline -5` solo si hay Git y commits. Si algo cambió después de la nota (otra sesión, una rutina), decilo. Sin historial, seguí desde el contexto disponible y marcá lo que falta.
3. Respondé con **tres líneas, nada más**:
   - Dónde quedamos.
   - El próximo paso exacto.
   - Si la nota sigue vigente o qué cambió.
4. Preguntá solo si hay una ambigüedad real. Si no, empezá.

No resumas toda la nota.
