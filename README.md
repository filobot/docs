# Documentación de Filo

[Leer la documentación en docs.filo.gg](https://docs.filo.gg/)

Este repositorio contiene las guías que se leen en la web y en las aplicaciones de Filo. Los artículos se escriben en inglés estadounidense (`en-US`) y Weblate gestiona las traducciones al español de España (`es-ES`). El lector React Native y la compilación para Cloudflare Pages están en [filobot/docs-frontend](https://github.com/filobot/docs-frontend).

En `docs-v2`, cada idioma tiene su propia carpeta en la raíz y `locales.json` declara el idioma fuente y los idiomas disponibles. La rama `main` conserva la wiki histórica con sus guías, traducciones e imágenes originales. [Manifiesto de idiomas](locales.json) · [Wiki histórica en GitHub](https://github.com/filobot/docs/tree/main)

## Editar una guía

Puedes seguir el proceso desde la elección del archivo hasta la revisión del PR en la [guía de contribución en español](es-ES/reference/contributing.md) o en su [original en inglés](en-US/reference/contributing.md).

1. Crea el original en `en-US/` de `docs-v2`, directamente en esa carpeta o dentro de las subcarpetas que necesites. Usa nombres en inglés para las rutas públicas y minúsculas, números y guiones para los archivos, por ejemplo `first-steps.md`. La ruta relativa completa identifica el artículo. Por eso pueden coexistir `moderation/modules/anti-spam/setup.md` y `moderation/modules/anti-raid/setup.md`. La traducción de la primera guía se guarda en `es-ES/moderation/modules/anti-spam/setup.md`. Para mostrar «Moderación» en el menú, edita `es-ES/folders.json`.
2. Escribe el título como encabezado de nivel uno y el resumen en el primer párrafo. Las secciones pueden tener un identificador explícito, como `## Open the setup menu {#setup}`, para compartir el mismo enlace entre idiomas. El lector admite párrafos, listas, citas, código y tablas Markdown. [Ejemplo de guía](en-US/essentials/getting-started.md)
3. Contrasta los comandos y permisos con el código del bot cuando adaptes un artículo de la wiki. Actualiza la tabla de fuentes si cambia el procedimiento o la referencia. [Fuentes y correcciones por guía](docs/wiki-sources.md)
4. Abre un PR contra `docs-v2`. Una vez integrados los cambios, la publicación inglesa y la traducción avanzan en paralelo. Weblate devuelve el Markdown español en otro PR hacia esa misma rama. Se conserva la última edición española disponible y las guías nuevas se pueden leer en inglés mientras llega su traducción. [Configuración de Weblate](weblate/README.md)

Para asignar un icono al artículo, añade una cabecera YAML al principio del original inglés, antes del título. Las traducciones lo heredan de ese archivo. Puedes copiar un nombre de Lucide como `book-open` o usar `BookOpen`. Si falta o la versión instalada no lo reconoce, el lector usa `FileText`. [Catálogo de Lucide](https://lucide.dev/icons/)

```yaml
---
icon: book-open
---
```

## Traducir nombres de carpetas

Edita la etiqueta inglesa en `en-US/folders.json`. La clave es la ruta real de la carpeta desde el directorio del idioma, con `/` entre niveles y sin barra inicial ni final. En `es-ES/folders.json`, conserva esa clave y traduce el valor. Cada etiqueta cambia el nombre que muestra el lector. Los archivos y las URL siguen usando la ruta original. [Carpetas en inglés](en-US/folders.json) · [Carpetas en español](es-ES/folders.json)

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
3. Integra un cambio en una guía de `en-US/` o `es-ES/` de `docs-v2` o reejecuta un run de **Rebuild documentation** de esa rama de los últimos 30 días con **Re-run all jobs**. Abre el resumen del nuevo intento en **Actions**. El mensaje `Cloudflare Pages accepted the request` confirma la recepción y `Publication skipped` indica que falta el secreto. En **Pages → Deployments**, comprueba que la compilación de `main` termina correctamente y abre el artículo publicado. [Historial de ejecuciones](https://github.com/filobot/docs/actions) · [Reejecuciones de GitHub Actions](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/re-running-workflows-and-jobs)

Los cambios integrados en `docs-v2` en las guías, los archivos `folders.json` o el manifiesto `locales.json` solicitan una compilación del frontend. Esto incluye los PR de traducción de Weblate. El workflow también admite otras ramas `docs-v*` y `main` si contienen este workflow y usan el mismo formato editorial. La `main` histórica carece de él, así que para reflejar una edición de la wiki histórica puedes solicitar una compilación desde Pages.
