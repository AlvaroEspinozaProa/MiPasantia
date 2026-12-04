# MiPasantia

Aplicación Flask para que estudiantes compartan y exploren experiencias de pasantías.

La aplicación, sus dependencias y las instrucciones para ejecutarla están en [MiPasantia/README.md](MiPasantia/README.md). Las versiones anteriores pueden consultarse en el historial de Git.

## Versión para GitHub Pages

La carpeta `docs/` contiene una versión estática, sin datos privados, preparada para publicarse en GitHub Pages. El test vocacional funciona en el navegador. Las cuentas, el foro y las publicaciones requieren el servidor Flask y no están disponibles en esta versión.

Para regenerar las páginas después de editar las plantillas o los estilos, instalar las dependencias de `MiPasantia/requirements.txt` y ejecutar `python scripts/generar_sitio.py`. El archivo `docs/qr-mipasantia.png` apunta a `https://alvaroespinozaproa.github.io/MiPasantia/` y funcionará cuando GitHub Pages esté habilitado para la carpeta `/docs` de la rama `main`.
