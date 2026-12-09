import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_template.py"
spec = importlib.util.spec_from_file_location("checks", SCRIPT)
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


class PrivacyChecks(unittest.TestCase):
    def scan(self, name, text, **kwargs):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return checks.check_files(root, [name], **kwargs)

    def test_real_profile_cannot_enter_public_template(self):
        self.assertTrue(self.scan("WIKI/yo.md", "Perfil de una persona"))

    def test_fictional_example_can_contain_a_profile(self):
        self.assertEqual(self.scan("ejemplo/WIKI/yo.md", "Ejemplo ficticio"), [])

    def test_tracked_ignored_credential_is_still_rejected(self):
        self.assertTrue(self.scan(".env.production", "VARIABLE=valor"))

    def test_synthetic_secret_never_appears_in_output(self):
        token = "gh" + "p_" + "a" * 36
        errors = self.scan("nota.md", token)
        self.assertTrue(errors)
        self.assertNotIn(token, "\n".join(errors))

    def test_private_key_header_rejected(self):
        self.assertTrue(self.scan("nota.txt", "-----BEGIN " + "PRIVATE KEY-----"))

    def test_personal_path_rejected(self):
        self.assertTrue(self.scan("nota.md", "/" + "Users/persona/proyecto/archivo"))

    def test_windows_personal_path_rejected(self):
        self.assertTrue(self.scan("nota.md", "C:" + "\\Users\\persona\\archivo"))

    def test_broken_relative_link_rejected(self):
        self.assertTrue(self.scan("nota.md", "[Abrir](no-existe.md)"))

    def test_markdown_example_is_not_a_real_link(self):
        self.assertEqual(self.scan("nota.md", "```md\n[Ejemplo](archivo.md)\n```"), [])

    def test_unicode_supported(self):
        self.assertEqual(self.scan("nota.md", "Español · 日本語 · مرحبا"), [])

    def test_real_contact_is_redacted_from_error(self):
        email = "persona@" + "negocio.org"
        errors = self.scan("nota.md", email)
        self.assertTrue(errors)
        self.assertNotIn(email, "\n".join(errors))

    def test_example_contact_allowed(self):
        self.assertEqual(self.scan("nota.md", "persona@example.com"), [])

    def test_symlink_is_not_followed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "link").symlink_to("/etc/passwd")
            errors = checks.check_files(root, ["link"])
            self.assertTrue(errors)

    def test_partial_title_personalization_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "SKILLS").mkdir()
            (root / "SKILLS/README.md").write_text("")
            original = (SCRIPT.parents[1] / "CLAUDE.md").read_text()
            personal = original.replace("{{TU_NOMBRE}}", "Persona de prueba", 1)
            (root / "CLAUDE.md").write_text(personal)
            errors = checks.check_structure(root, [])
            self.assertTrue(any("perfil personalizada" in e for e in errors))
            self.assertNotIn("Persona de prueba", "\n".join(errors))


if __name__ == "__main__":
    unittest.main()
