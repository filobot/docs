# GitHub, Weblate y la publicación de guías

El equipo escribe en `content/en-US/` de la rama `docs-v2` de `filobot/docs`. Cada guía conserva su ruta relativa completa al traducirse a `content/es-ES/`. El lector de `filobot/docs-frontend` compila esos archivos y genera el índice de búsqueda. Un cambio editorial en `docs-v2` puede llegar a Pages mientras Weblate prepara el Markdown español y lo devuelve a la misma rama.

## Conexión inicial

1. Conecta `filobot/docs` a Weblate con su GitHub App. Selecciona la rama `docs-v2`, elige el flujo de pull requests de GitHub y activa el envío tras los commits de Weblate. La app entrega los eventos de GitHub a Weblate. [Integración con GitHub](https://docs.weblate.org/en/latest/admin/code-hosting.html#github-notifications)
2. Crea el componente inicial `getting-started` con los valores de la tabla. Añade español de España como idioma de destino. Estos códigos proceden del [manifiesto web de Filo](https://github.com/filobot/translate/blob/892f369363b3504d3d91e6c8c4713d85c63b80e5/manifest.json).
3. En el componente propietario del repositorio instala **Component discovery** con los campos de `discovery.json`. Si ya está instalado, edita el complemento existente. La máscara explícita requiere que la instancia ofrezca **Define the file mask**. Revisa las máscaras en la vista previa y confirma el descubrimiento. Instala también **Add missing languages** para incorporar a los componentes el español que has habilitado en el proyecto. [Configuración del descubrimiento](discovery.json) · [Descubrir desde archivos fuente](https://docs.weblate.org/en/latest/admin/addons.html#discovering-components-without-translation-files) · [Sincronización de idiomas](https://docs.weblate.org/en/latest/admin/addons.html#add-missing-languages)
4. Configura en Weblate el servicio de traducción automática que vaya a utilizar el equipo. Instala **Automatic translation** en el proyecto con el origen **Machine translation**, selecciona ese servicio, usa la consulta `state:empty OR is:needs-editing` y el modo **Add as translation**. Así las cadenas nuevas o modificadas tienen una traducción que se puede enviar a Git. La revisión del texto español puede hacerse en el PR. [Traducción automática](https://docs.weblate.org/en/latest/admin/addons.html#automatic-translation)
5. Configura el deploy hook en `filobot/docs` para que cada PR integrado que cambie el contenido, incluidas las traducciones, solicite una compilación del proyecto Pages de `filobot/docs-frontend`. [Publicación desde el repositorio editorial](../README.md#publicar-los-cambios-de-contenido)

| Ajuste del componente inicial | Valor |
| --- | --- |
| Idioma fuente | Inglés (Estados Unidos) |
| Formato de archivo | Markdown file (`markdown`) |
| Máscara de archivo | `content/*/essentials/getting-started.md` |
| Archivo base monolingüe y plantilla para nuevos idiomas | `content/en-US/essentials/getting-started.md` |
| Estilo del código de idioma | **BCP style using hyphen as a separator, including country code**. Conserva el guion y el país en los nombres de los nuevos archivos. [Ajuste de Weblate](https://docs.weblate.org/en/latest/admin/projects.html#language-code-style) |
| Filtro de idiomas | `^(en-US\|es-ES)$` |

El formato Markdown de Weblate extrae unidades de los documentos fuente y reconstruye los archivos traducidos. Los cambios manuales en los Markdown de destino no se importan de forma fiable. Las traducciones incluidas aquí son muestras locales. Al conectar el servicio, usa esas muestras para revisar el primer PR y guarda las correcciones en Weblate. [Formato Markdown](https://docs.weblate.org/en/latest/formats/markdown.html)

## Nombres de carpetas

Para incorporar las etiquetas del árbol a Weblate, crea un componente monolingüe con el identificador `folders` dentro del proyecto documental. En **Source code repository** indica la URL interna del componente Markdown propietario, por ejemplo `weblate://<proyecto>/getting-started`, sustituyendo `<proyecto>` por su identificador real. Así Weblate comparte la copia Git de `filobot/docs`, su rama `docs-v2` y el destino de sus PR. [Repositorios enlazados en Weblate](https://docs.weblate.org/en/latest/vcs.html#internal-urls)

| Ajuste | Valor |
| --- | --- |
| Formato de archivo (`file_format`) | **JSON file** (`json`) |
| Máscara (`filemask`) | `content/*/folders.json` |
| Archivo base monolingüe (`template`) | `content/en-US/folders.json` |
| Plantilla para nuevas traducciones (`new_base`) | `content/en-US/folders.json` |
| Idiomas | Inglés de Estados Unidos como fuente y español de España como destino, con el mismo estilo BCP y filtro que los artículos |

En cada unidad traduce solo el valor y conserva la clave, por ejemplo `moderation/modules`. Para comprobar el alta, revisa que Weblate detecte las tres etiquetas del original y su traducción en `content/es-ES/folders.json`. Con una sesión autorizada de la API, `GET /api/components/<proyecto>/folders/` permite consultar el componente y su máscara. El push de los JSON bajo `content/**` activa la publicación tras integrar el PR. [Formato JSON](https://docs.weblate.org/en/latest/formats/json.html) · [API de componentes](https://docs.weblate.org/en/latest/api.html#components)

## Texto de la interfaz

Para traducir también los botones, el buscador y la navegación, autoriza la GitHub App en `filobot/docs-frontend` y añade al proyecto un componente independiente **JSON file**. Configura `https://github.com/filobot/docs-frontend.git` como repositorio, `main` como rama, `src/ui/locales/*.json` como máscara y `src/ui/locales/en-US.json` como archivo base. Sus PR de interfaz irán a `filobot/docs-frontend`. [Formato JSON](https://docs.weblate.org/en/latest/formats/json.html)

## Editar una guía

La captura `component` es toda la ruta debajo de `content/en-US/` sin la extensión. Sirve de nombre al componente descubierto. La máscara conserva esa ruta y sustituye únicamente la carpeta del idioma por `*`. Puedes comprobar estos resultados en la vista previa con archivos equivalentes en tu rama, incluso si aún no tienen traducción.

| Original debajo de `content/en-US/` | Máscara que crea Weblate |
| --- | --- |
| `overview.md` | `content/*/overview.md` |
| `Moderación/Primeros pasos/setup.md` | `content/*/Moderación/Primeros pasos/setup.md` |
| `Música/setup.md` | `content/*/Música/setup.md` |

El primer encabezado es el título y el párrafo siguiente proporciona el resumen. Un encabezado como `## Open the setup menu {#setup}` conserva el mismo identificador al traducirse. Para comprobar la integración después de darla de alta, edita una frase en inglés, intégrala en `docs-v2` y abre el PR que devuelva Weblate. Comprueba que modifica el mismo archivo bajo `content/es-ES/` y que la vista previa muestra el texto nuevo en español.

El lector admite encabezados, párrafos, listas simples, citas, bloques de código y tablas de GitHub Markdown. Los ejemplos incluyen enlaces HTTPS, negrita y código en línea. Ejecuta `npm run dev` desde el checkout hermano `docs-frontend` para ver los cambios al guardar el Markdown. En ese mismo checkout, `npm test` comprueba la compilación de un artículo nuevo, la llegada de su traducción y una edición posterior del original.

## Qué ve quien lee

- **Guía nueva.** La ruta española existe desde el primer build. Muestra el original con un aviso mientras falta el Markdown español.
- **Guía actualizada.** Inglés muestra la revisión nueva. Español conserva su última edición disponible hasta el merge del PR traducido. Los estados de revisión por cadena residen en Weblate.
- **Destino vacío o inválido.** El lector muestra el artículo entero en inglés. Un error de formato en una traducción queda identificado en el log del build.
- **Aplicaciones móviles.** Android e iOS incluyen una edición de las guías que se puede leer sin conexión desde el primer arranque. Para recibir las revisiones publicadas en Pages, configura `EXPO_PUBLIC_DOCS_CATALOG_URL` con la URL HTTPS del índice de ediciones indicado en el README del frontend. Al abrirla, el lector carga la última copia local, busca la edición publicada y, si es compatible, la guarda para la siguiente sesión. [Catálogo móvil](https://github.com/filobot/docs-frontend#readme)
