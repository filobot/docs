# Documentación de Filo

[Leer la documentación en docs.filo.gg](https://docs.filo.gg/)

Este repositorio contiene las guías que se leen en la web y en las aplicaciones de Filo. Los artículos se escriben en inglés estadounidense (`en-US`) y Weblate gestiona las traducciones al español de España (`es-ES`). El lector React Native y la compilación para Cloudflare Pages están en [filobot/docs-frontend](https://github.com/filobot/docs-frontend).

La rama `docs-v2` reúne esta edición bajo `content/`. En `main` se conserva la wiki histórica, con sus carpetas originales de módulos, idiomas e imágenes.

## Editar una guía

1. Crea el original en `content/en-US/` de `docs-v2`, directamente en esa carpeta o dentro de las subcarpetas que necesites. Usa letras minúsculas sin acentos, números y guiones entre palabras para el nombre del archivo, por ejemplo `first-steps.md`. Las carpetas admiten espacios, mayúsculas y acentos. La ruta relativa completa identifica el artículo y se conserva en todos los idiomas. Así, `Moderación/Primeros pasos/setup.md` y `Música/setup.md` pueden coexistir. Para traducir la primera, Weblate escribirá `content/es-ES/Moderación/Primeros pasos/setup.md`.
2. Escribe el título como encabezado de nivel uno y el resumen en el primer párrafo. Las secciones pueden tener un identificador explícito, como `## Open the setup menu {#setup}`, para compartir el mismo enlace entre idiomas. El lector admite párrafos, listas, citas, código y tablas Markdown. [Ejemplo de guía](content/en-US/essentials/getting-started.md)
3. Contrasta los comandos y permisos con el código del bot cuando adaptes un artículo de la wiki. Actualiza la tabla de fuentes si cambia el procedimiento o la referencia. [Fuentes y correcciones por guía](docs/wiki-sources.md)
4. Abre un PR contra `docs-v2`. Una vez integrados los cambios, la publicación inglesa y la traducción avanzan en paralelo. Weblate devuelve el Markdown español en otro PR hacia esa misma rama. Se conserva la última edición española disponible y las guías nuevas se pueden leer en inglés mientras llega su traducción. [Configuración de Weblate](weblate/README.md)

## Traducir nombres de carpetas

Edita la etiqueta inglesa en `content/en-US/folders.json`. La clave es la ruta real de la carpeta desde el directorio del idioma, con `/` entre niveles y sin barra inicial ni final. En `content/es-ES/folders.json`, conserva esa clave y traduce el valor. Cada etiqueta cambia el nombre que muestra el lector. Los archivos y las URL siguen usando la ruta original. [Carpetas en inglés](content/en-US/folders.json) · [Carpetas en español](content/es-ES/folders.json)

La carpeta `moderation` y una subcarpeta de ejemplo, `moderation/modules`, tendrían estas etiquetas.

| Clave del JSON | Valor en inglés | Valor en español |
| --- | --- | --- |
| `moderation` | `Moderation` | `Moderación` |
| `moderation/modules` | `Modules` | `Módulos` |

Si la etiqueta española falta o está vacía, el lector muestra la inglesa. Si tampoco hay etiqueta inglesa, usa el nombre integrado para las categorías superiores conocidas o el nombre físico de la carpeta, por ejemplo `modules`. Un PR integrado en `docs-v2` que cambie estos JSON activa la misma publicación que una edición Markdown. [Configurar la traducción de carpetas en Weblate](weblate/README.md#nombres-de-carpetas)

## Ver el resultado en local

Coloca los directorios `docs` y `docs-frontend` bajo la misma carpeta y selecciona `docs-v2` en el checkout editorial. Desde `docs-frontend`, activa la versión de Node.js indicada en `.nvmrc` y ejecuta `npm ci` y `npm run dev`. [Instrucciones del frontend](https://github.com/filobot/docs-frontend#readme)

## Publicar los cambios de contenido

1. En **Cloudflare → Workers & Pages**, abre el proyecto Pages vinculado a `filobot/docs-frontend`. En **Settings → Build → Add deploy hook**, asígnale un nombre como `docs-content`, selecciona `main` como **Branch to build** y copia la URL que genera Pages. [Deploy hooks de Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/deploy-hooks/)
2. En **filobot/docs → Settings → Secrets and variables → Actions → Repository secrets**, selecciona **New repository secret**. Escribe `PAGES_DEPLOY_HOOK_URL` en **Name**, pega la URL completa en **Secret** y pulsa **Add secret**. Quien tenga esa URL puede iniciar compilaciones. [Secretos de Actions de filobot/docs](https://github.com/filobot/docs/settings/secrets/actions)
3. Integra un cambio editorial en `content/**` de `docs-v2` o reejecuta un run de **Rebuild documentation** de esa rama de los últimos 30 días con **Re-run all jobs**. Abre el resumen del nuevo intento en **Actions**. El mensaje `Cloudflare Pages accepted the request` confirma la recepción y `Publication skipped` indica que falta el secreto. En **Pages → Deployments**, comprueba que la compilación de `main` termina correctamente y abre el artículo publicado. [Historial de ejecuciones](https://github.com/filobot/docs/actions) · [Reejecuciones de GitHub Actions](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/re-running-workflows-and-jobs)

Cada cambio en `content/**` integrado en `docs-v2` solicita una compilación del frontend. Esto incluye los PR de traducción de Weblate. El workflow también admite otras ramas `docs-v*` y `main` si contienen este workflow y usan el mismo formato editorial. La `main` histórica carece de él, así que para reflejar una edición de la wiki histórica puedes solicitar una compilación desde Pages.
