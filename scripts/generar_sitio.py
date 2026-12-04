"""Genera una edición estática pública sin datos privados ni servidor Flask."""
from pathlib import Path
import shutil
from jinja2 import Environment, FileSystemLoader, select_autoescape

RAIZ = Path(__file__).resolve().parents[1]
APP = RAIZ / "MiPasantia"
DESTINO = RAIZ / "docs"
DESTINO.mkdir(exist_ok=True)
shutil.copytree(APP / "static" / "css", DESTINO / "static" / "css", dirs_exist_ok=True)
shutil.copytree(APP / "static" / "js", DESTINO / "static" / "js", dirs_exist_ok=True)

def url_for(endpoint, **values):
    if endpoint == "static":
        return "static/" + values["filename"]
    return {"index": "index.html", "explorar": "explorar.html", "foro": "foro.html", "test_vocacional": "test-vocacional.html"}[endpoint]

entorno = Environment(loader=FileSystemLoader(APP / "templates"), autoescape=select_autoescape(["html"]))
entorno.globals.update(url_for=url_for, session={}, get_flashed_messages=lambda **kwargs: [])
paginas = {
    "index.html": ("index.html", {}),
    "test-vocacional.html": ("test_vocacional.html", {}),
    "explorar.html": ("estatico.html", {"titulo": "Experiencias", "mensaje": "La exploración de experiencias no está disponible en esta versión estática. Podés conocer tus intereses con el test vocacional."}),
    "foro.html": ("estatico.html", {"titulo": "Foro de la comunidad", "mensaje": "Las conversaciones y publicaciones requieren un servidor y no están disponibles en esta versión estática."}),
}
for nombre, (plantilla, datos) in paginas.items():
    (DESTINO / nombre).write_text(entorno.get_template(plantilla).render(static_site=True, **datos), encoding="utf-8")
(DESTINO / ".nojekyll").touch()
print(f"Generadas {len(paginas)} páginas en {DESTINO}")
