"""Comprueba que las traducciones siguen al skill. Los paquetes los comprueba build_dist.py."""

import hashlib
from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parents[1]
NOMBRE = "mindandhealth-publish-v2"
SKILL = RAIZ / "plugins" / NOMBRE / "skills" / NOMBRE
IDIOMAS = ("en", "fr")
FUENTES = ("SKILL.md", "modes/conversar.md", "modes/generate.md", "modes/pipeline.md",
           "modes/refine.md", "modes/transform.md", "references/modo-iterativo-canvas.md",
           "references/pie-etico.md")


def leer(ruta):
    return (SKILL / ruta).read_text(encoding="utf-8")


def filas(idioma):
    """Devuelve [(ID, texto en español, traducción)] de la tabla de un idioma."""
    return re.findall(r"^\| `(\w+)` \| (.+?) \| (.+?) \|$", leer(f"references/i18n/{idioma}.md"), re.M)


class Idiomas(unittest.TestCase):
    def test_hay_un_fichero_por_idioma_declarado(self):
        self.assertEqual({p.stem for p in (SKILL / "references/i18n").glob("*.md")}, set(IDIOMAS))
        skill = leer("SKILL.md")
        self.assertEqual(re.findall(r"^<!-- i18n:(inicio|fin) -->$", skill, re.M), ["inicio", "fin"])
        bloque = skill.split("<!-- i18n:inicio -->")[1].split("<!-- i18n:fin -->")[0]
        for idioma in IDIOMAS:
            self.assertIn(f"(references/i18n/{idioma}.md)", bloque)
            self.assertIn(f"`idioma={idioma}`", (RAIZ / "README.md").read_text(encoding="utf-8"))

    def test_las_traducciones_estan_al_dia(self):
        huella = hashlib.sha256(b"".join((SKILL / f).read_bytes() for f in FUENTES)).hexdigest()[:12]
        for idioma in IDIOMAS:
            with self.subTest(idioma):
                cabecera = leer(f"references/i18n/{idioma}.md").splitlines()[0]
                self.assertIn(f" idioma={idioma} ", cabecera)
                self.assertIn(f"fuente-sha256={huella} ", cabecera,
                              f"revisa la traducción y pon fuente-sha256={huella}")

    def test_mismos_textos_y_originales_literales(self):
        original = "\n".join(map(leer, FUENTES))
        referencia = [(clave, es) for clave, es, _ in filas(IDIOMAS[0])]
        self.assertEqual(len(dict(referencia)), len(referencia))
        for idioma in IDIOMAS:
            self.assertEqual([(clave, es) for clave, es, _ in filas(idioma)], referencia)
        for clave, es in referencia:
            with self.subTest(clave):
                self.assertIn(es, original)

    def test_no_falta_ningun_carril_ni_linea_del_paquete(self):
        textos = {es for _, es, _ in filas(IDIOMAS[0])}
        carriles = re.findall(r"^\| \*\*(.+?)\*\* \|", leer("references/modo-iterativo-canvas.md"), re.M)
        bloque = leer("modes/pipeline.md").split("```")[1]
        paquete = re.findall(r"^(?:\d+\. |- )?(\S.*)$", bloque, re.M)
        self.assertEqual((len(carriles), len(paquete)), (7, 10))
        self.assertEqual(set(carriles + paquete) - textos, set())

    def test_el_ratio_de_imagen_no_cambia(self):
        for idioma in IDIOMAS:
            for clave, es, traduccion in filas(idioma):
                with self.subTest(f"{idioma}.{clave}"):
                    self.assertEqual(es.count("1570:880"), traduccion.count("1570:880"))

    def test_el_pie_etico_conserva_autoria_y_enlace(self):
        enlaces = set(re.findall(r"\]\((https://mindandhealth\.org/\S+?)\)", leer("references/pie-etico.md")))
        self.assertEqual(len(enlaces), 2)
        for idioma in IDIOMAS:
            with self.subTest(idioma):
                texto = leer(f"references/i18n/{idioma}.md")
                self.assertTrue(any(f"]({enlace})" in texto for enlace in enlaces))
                self.assertIn("Pablo Rodríguez López", texto)


if __name__ == "__main__":
    unittest.main()
