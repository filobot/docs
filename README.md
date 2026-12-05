# Documentación de Filo

Este repositorio contiene las guías que se leen en la web y en las aplicaciones de Filo. Los artículos se escriben en inglés estadounidense (`en-US`) y Weblate gestiona las traducciones al español de España (`es-ES`). El lector React Native y la compilación para Cloudflare Pages están en [filobot/docs-frontend](https://github.com/filobot/docs-frontend).

La rama `docs-v2` reúne esta edición bajo `content/`. En `main` se conserva la wiki histórica, con sus carpetas originales de módulos, idiomas e imágenes.

## Editar una guía

1. Localiza el original en `content/en-US/` de `docs-v2`. Las carpetas `essentials`, `moderation` y `reference` agrupan las guías por tema. Para añadir un artículo, elige un nombre de archivo único, en minúsculas y con guiones. Por ejemplo, `essentials/getting-started.md` identifica la guía `getting-started` en los dos idiomas.
2. Escribe el título como encabezado de nivel uno y el resumen en el primer párrafo. Las secciones pueden tener un identificador explícito, como `## Open the setup menu {#setup}`, para compartir el mismo enlace entre idiomas. El lector admite párrafos, listas, citas, código y tablas Markdown. [Ejemplo de guía](content/en-US/essentials/getting-started.md)
3. Contrasta los comandos y permisos con el código del bot cuando adaptes un artículo de la wiki. Actualiza la tabla de fuentes si cambia el procedimiento o la referencia. [Fuentes y correcciones por guía](docs/wiki-sources.md)
4. Abre un PR contra `docs-v2`. Una vez integrados los cambios, la publicación inglesa y la traducción avanzan en paralelo. Weblate devuelve el Markdown español en otro PR hacia esa misma rama. Se conserva la última edición española disponible y las guías nuevas se pueden leer en inglés mientras llega su traducción. [Configuración de Weblate](weblate/README.md)

## Ver el resultado en local

Coloca los directorios `docs` y `docs-frontend` bajo la misma carpeta y selecciona `docs-v2` en el checkout editorial. Desde `docs-frontend`, activa la versión de Node.js indicada en `.nvmrc` y ejecuta `npm ci` y `npm run dev`. [Instrucciones del frontend](https://github.com/filobot/docs-frontend#readme)

## Publicar los cambios de contenido

Conecta el proyecto de Cloudflare Pages a `filobot/docs-frontend` y selecciona su rama de producción `main`. En **Settings → Build → Add deploy hook**, crea un hook para esa rama. Guarda la URL como secreto de Actions `PAGES_DEPLOY_HOOK_URL` en **Settings → Secrets and variables → Actions** de **filobot/docs**. [Deploy hooks de Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/deploy-hooks/)

Cada cambio en `content/**` integrado en `docs-v2` solicita una compilación del frontend. Esto incluye los PR de traducción de Weblate. El workflow también admite otras ramas `docs-v*` y `main` si contienen este workflow y usan el mismo formato editorial. La `main` histórica carece de él, así que para reflejar una edición de la wiki histórica puedes solicitar una compilación desde Pages.

Mientras el secreto esté pendiente, el workflow lo indica en su resumen. Una vez configurado, puedes reejecutar **Rebuild documentation** desde el historial de Actions. Pages muestra el resultado de la compilación en su historial de despliegues.
