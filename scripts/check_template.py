#!/usr/bin/env python3
"""Control del recurso público sin instalar dependencias ni imprimir datos encontrados.

No usar como certificado de privacidad ni sobre un cerebro personal ya instalado.
Revisa archivos versionados del checkout, no toda su historia ni servicios externos.
"""
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


PERSONAL_AREAS = {
    "RAW": {"README.md"},
    "WIKI": {"README.md", "index.md"},
    "MEMORIA": {"README.md"},
    "OUTPUTS": {"README.md"},
    "SESIONES": {"README.md", "index.md"},
    "changelog": {"README.md"},
}
PROFILE_FIELDS = {
    "TU_NOMBRE", "TU_NEGOCIO", "QUE_VENDES", "A_QUIEN", "ETAPA",
    "ZONA_HORARIA", "TONO", "HERRAMIENTAS", "DECISIONES_QUE_NO_DELEGO",
}
PROFILE_LINES = (
    "# Segundo cerebro de {{TU_NOMBRE}}",
    "## Quién es {{TU_NOMBRE}} (lo completa `/instalar`; el detalle vive en `WIKI/yo.md`)",
    "- **Negocio:** {{TU_NEGOCIO}}",
    "- **Qué vende y a quién:** {{QUE_VENDES}} · {{A_QUIEN}}",
    "- **Etapa:** {{ETAPA}}",
    "- **Zona horaria:** {{ZONA_HORARIA}} — toda hora que reportes va en esta zona.",
    "- **Cómo quiere que le hables:** {{TONO}}",
    "- **Herramientas que usa:** {{HERRAMIENTAS}}",
    "- **Decisiones que NUNCA se delegan:** {{DECISIONES_QUE_NO_DELEGO}}",
)
SECRET_PATTERNS = {
    "clave privada": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "token GitHub": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,})\b"),
    "clave de proveedor": re.compile(r"\b(?:sk-(?:ant-|proj-)?[A-Za-z0-9_-]{25,}|AKIA[A-Z0-9]{16})\b"),
    "conexión con contraseña": re.compile(r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^\s/:]+:[^\s/@]{4,}@", re.I),
}
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")


def sensitive_path(path):
    name = path.name.lower()
    return (
        name == ".env" or name.startswith(".env.") or name == ".envrc"
        or path.suffix.lower() in {".key", ".pem", ".p12", ".pfx", ".keystore"}
        or name in {"credentials.json", "cookies.txt", "settings.local.json"}
        or name.startswith(("credentials-", "client_secret"))
        or name.endswith("-token.json")
        or any(part.lower() in {"secrets", ".auth", ".ssh", ".aws", ".gcp"} for part in path.parts)
    )


def check_files(root, files, *, public_template=True):
    """Devuelve solo rutas/reglas/líneas; nunca el valor potencialmente sensible."""
    root = Path(root).resolve()
    errors = []
    for rel in files:
        rel = Path(rel)
        label = rel.as_posix()
        path = root / rel
        if not path.resolve().is_relative_to(root) or path.is_symlink():
            errors.append(f"{label}: enlace o ruta fuera del control")
            continue
        if not path.is_file():
            errors.append(f"{label}: archivo versionado ausente")
            continue
        if sensitive_path(rel):
            errors.append(f"{label}: nombre de archivo sensible versionado")
        if public_template and len(rel.parts) > 1:
            area = rel.parts[0]
            if area in PERSONAL_AREAS and rel.relative_to(area).as_posix() not in PERSONAL_AREAS[area]:
                errors.append(f"{label}: datos de uso real fuera del ejemplo ficticio")
            if area == "RUTINAS" and "log" in rel.parts and label != "RUTINAS/log/.gitkeep":
                errors.append(f"{label}: log operativo en plantilla pública")
        raw = path.read_bytes()
        if b"\0" in raw:
            errors.append(f"{label}: binario requiere revisión manual antes de publicar")
            continue
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            errors.append(f"{label}: contenido no UTF-8 requiere revisión manual")
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for rule, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    errors.append(f"{label}:{n}: posible {rule}")
            if re.search(r"/(?:Users|home)/[A-Za-z0-9_.-]+/|[A-Za-z]:\\Users\\[^\\\s]+\\", line):
                errors.append(f"{label}:{n}: ruta personal absoluta")
            for match in EMAIL.finditer(line):
                domain = match[1].lower()
                if domain not in {"example.com", "example.org", "example.net", "users.noreply.github.com"} and not domain.endswith((".test", ".invalid", ".example")):
                    errors.append(f"{label}:{n}: email real requiere revisión manual")
        if rel.suffix == ".md":
            # Los ejemplos de Markdown dentro de código no son enlaces navegables.
            prose = re.sub(r"```.*?```", "", text, flags=re.S)
            prose = re.sub(r"`[^`]*`", "", prose)
            for target in re.findall(r"\[[^\]]*\]\(([^\s)]+)\)", prose):
                url = urlsplit(target.strip("<>"))
                if url.scheme or url.netloc or not url.path:
                    continue
                destination = (path.parent / unquote(url.path)).resolve()
                if not destination.is_relative_to(root) or not destination.exists():
                    errors.append(f"{label}: enlace relativo roto o fuera del repo")
    return errors


def check_structure(root, files):
    root = Path(root)
    errors = []
    profile = (root / "CLAUDE.md").read_text(encoding="utf-8")
    for expected in PROFILE_LINES:
        if expected not in profile.splitlines():
            errors.append("CLAUDE.md: título o línea de perfil personalizada; revisar sin publicar sus valores")
    for name in sorted(PROFILE_FIELDS):
        if "{{" + name + "}}" not in profile:
            errors.append(f"CLAUDE.md: perfil de plantilla completado o falta campo {name}")
    catalog = (root / "SKILLS/README.md").read_text(encoding="utf-8")
    skills = sorted(p for p in files if re.fullmatch(r"\.claude/skills/[^/]+/SKILL\.md", str(p)))
    if len(skills) != 11:
        errors.append(".claude/skills: cambió el catálogo de 11 skills; actualizar control y documentación")
    for rel in skills:
        text = (root / rel).read_text(encoding="utf-8")
        slug = Path(rel).parent.name
        if not text.startswith("---\n") or not re.search(r"^name: " + re.escape(slug) + r"\s*$", text, re.M) or not re.search(r"^description: .+", text, re.M):
            errors.append(f"{rel}: frontmatter inválido o nombre distinto de la carpeta")
        if f"/{slug}`" not in catalog:
            errors.append(f"{rel}: skill ausente del catálogo")
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    try:
        data = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("Este control de mantenimiento necesita Git y un checkout de la plantilla.")
        return 2
    files = [name for name in data.decode("utf-8").split("\0") if name]
    errors = check_files(root, files) + check_structure(root, files)
    print(f"Plantilla: {len(files)} archivos versionados revisados; {len(errors)} hallazgos.")
    for error in errors:
        print(error)
    print("Alcance: checkout actual, reglas conocidas y estructura. No certifica ausencia de secretos ni reemplaza revisar el diff/historial.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
