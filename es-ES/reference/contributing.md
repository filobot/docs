# Cómo contribuir a la documentación

Puedes corregir un comando del bot, aclarar un permiso o escribir una guía. Empieza por el Markdown en inglés estadounidense de la rama de `filobot/docs` que quieras actualizar. Los ejemplos de esta guía usan `docs-v2`.

## Elige el archivo {#choose}

Si vas a corregir una guía, edita el archivo que ya existe bajo `en-US/` para conservar los enlaces de quienes la leen. Si vas a escribir una nueva, elige la tarea que ayudará a completar. Usa nombres de carpeta en inglés y un nombre de archivo en minúsculas con guiones, como `en-US/moderation/modules/reports/check-access.md`. Las carpetas forman parte de la dirección, así que puede haber un `setup.md` en cada una. [Explorar las guías en inglés](https://github.com/filobot/docs/tree/docs-v2/en-US)

## Escribe la guía {#write}

Usa un único encabezado de nivel uno y escribe un resumen breve en el párrafo siguiente. Puedes indicar el icono del artículo con una cabecera YAML al principio del archivo. Este ejemplo muestra una guía inglesa completa.

```markdown
---
icon: shield-check
---

# Check access to the report channel

Check whether Filo can see the channel where reports should appear.

## Review channel permissions {#check-channel}

Open the channel's permission settings and check whether Filo can view it.
```

Elige un icono de Lucide por su nombre, por ejemplo `shield-check` o `ShieldCheck`. Indícalo en el archivo inglés de la guía correspondiente. La traducción española hereda ese icono. Si lo omites o la versión de Lucide instalada no lo incluye, el lector usa `FileText`. [Explorar los iconos de Lucide](https://lucide.dev/icons/)

Puedes usar párrafos, listas sencillas, citas, bloques de código y tablas Markdown. Asigna a las secciones identificadores únicos como `{#check-channel}` y consérvalos al traducir. Para enlazar otras guías, usa rutas relativas y añade el identificador de sección cuando haga falta. Desde esta página, `../essentials/getting-started.md#invite` lleva a los pasos para invitar al bot. [Invitar a Filo](../essentials/getting-started.md#invite)

## Enlaces y avisos {#links-and-callouts}

Escribe un enlace externo como `[Web de Filo](https://filo.gg/)`. El lector muestra el texto como un enlace pulsable. Usa una ruta relativa como `[Invitar a Filo](../essentials/getting-started.md#invite)` para abrir otra guía en la rama y el idioma que esté leyendo la persona.

Una línea que empieza por `>` crea una nota informativa. Para cambiar el tipo, escribe `[!WARN]`, `[!DANGER]`, `[!SUCCESS]`, `[!TIP]` o `[!IMPORTANT]` en la primera línea de la cita. Conserva el marcador en inglés al traducir y empieza cada línea siguiente del aviso con `>`.

```markdown
> [!WARN]
> Revisa la guía en inglés y sus traducciones antes de eliminar una sección.
> Actualiza los enlaces a esa sección en el mismo PR.
```

> [!TIP]
> Abre la [web de Filo](https://filo.gg/) desde la vista previa para comprobar un enlace externo.

## Muestra un mensaje de Discord {#discord-messages}

Escribe un bloque `discord-message` para enseñar lo que ve un miembro en Discord. El lector lo dibuja con el avatar y los colores de Filo. Llama `User` a la persona que usa Filo: el lector traduce ese nombre a cada idioma. Todos reciben uno de los avatares predeterminados de Discord. Un mensaje suelto solo necesita sus propiedades:

````markdown
```discord-message
by: User
command: /anti-spam enable
embed:
  color: main
  text: ✅ El módulo **anti spam** se ha activado correctamente.
```
````

Para una conversación, indica el canal y enumera sus mensajes:

````markdown
```discord-message
channel: general
messages:
  - author: Zed
    text: ¡Hola, <@User>! ¿Dónde puedo leer las reglas?
  - author: User
    text: Están en <#reglas>.
```
````

Así se ve el segundo ejemplo:

```discord-message
channel: general
messages:
  - author: Zed
    text: ¡Hola, <@User>! ¿Dónde puedo leer las reglas?
  - author: User
    text: Están en <#reglas>.
```

| Propiedad | Qué añade |
| --- | --- |
| `author` | El nombre de una persona. No la escribas cuando habla Filo. |
| `by` y `command` | Quién ha usado un comando, encima de la respuesta de Filo. Escribe las dos. |
| `text` | El mensaje. Empieza con `text: \|` para escribir varias líneas. |
| `embed` | Una tarjeta con `title`, `text`, `fields`, `footer` y `color`. En un reporte o un registro, escribe `server` y `date` en lugar de `footer` para añadir el icono del servidor. |
| `buttons` | Una lista de `label` y `style`: `primary`, `secondary`, `success`, `danger` o `link`. |
| `menu` | El texto de un menú de selección cerrado. |

- Cada entrada de `fields` tiene un `name` y un `value`. Añade `inline: true` para colocar varias en la misma fila.
- Los colores son `main`, `info`, `warning`, `error`, `yellow`, `green`, `warn`, `kick`, `ban`, `mute` y `timeout`.
- Menciona a personas, roles y canales por su nombre con `<@User>`, `<@&Moderación>` y `<#general>`. Cuando Filo enlaza un nombre, escribe `[Zed](#)` o `[#general](#)`.
- Pon entre comillas un valor que empiece por un símbolo o contenga `: ` o ` #`, como `value: "#12"`.

> [!IMPORTANT]
> Copia el texto que Filo envía de verdad. Usa nombres inventados y nunca el nombre, la ID o un mensaje de una persona real.

Al traducir, conserva en inglés los nombres de las propiedades, los colores y los estilos.

## Personaliza las carpetas y la navegación {#folders}

Cuando añadas una carpeta, edita `en-US/folders.json`. Usa su ruta completa como clave, sin barras al principio ni al final. Por ejemplo, `"moderation/modules": { "label": "Modules", "icon": "layers", "order": 10 }` configura el nombre y el aspecto de una subcarpeta. Puedes indicar los colores de acento, fondo y borde en hexadecimal mediante `tone`, `tint` y `line`. El campo `order` admite enteros a partir de cero. Las carpetas hermanas con un número menor aparecen primero. Una cadena como `"Modules"` sigue siendo válida cuando solo se necesita una etiqueta. [Configuración de carpetas en inglés](https://github.com/filobot/docs/blob/docs-v2/en-US/folders.json)

Weblate traduce la etiqueta de esa misma ruta. La entrada española del ejemplo es `"moderation/modules": { "label": "Módulos" }`. Todos los idiomas toman el icono, los colores y el orden del original inglés. La URL conserva la ruta inglesa aunque se traduzca el nombre de la carpeta. [Configuración de traducciones para carpetas](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md#folder-labels-and-icons)

Comparte la ruta del artículo, por ejemplo `/reference/contributing/`. El enlace se abre en la rama y el idioma que haya elegido quien lo recibe. Si la guía solo existe en `docs-v2`, indica que hay que seleccionar esa rama antes de abrir el enlace. La web recuerda ambas preferencias en cookies independientes. Los marcadores antiguos con un identificador de rama válido seleccionan esa rama y pasan a la URL limpia del artículo.

Las guías de la wiki de esta rama son artículos dentro de `en-US/legacy/`. Sus versiones en español y chino tradicional están en `es-ES/legacy/` y `zh-TW/legacy/`. Para consultarlas, selecciona esta rama y abre la categoría de documentación histórica. [Guía histórica de informes](../legacy/modules/reports.md)

Para retirar una guía, elimina el Markdown en inglés y todas sus traducciones en el mismo PR. Actualiza los enlaces que apunten a ella, incluidos los de las guías traducidas. Al publicarse el cambio, la página desaparece del menú y de la búsqueda.

También puedes proponer cambios en la identidad visual, el destino de los enlaces, la guía inicial y la paleta principal en `site.json`. Para editar el texto de portada y de la interfaz, modifica el original en `en-US/ui.json`. Conserva las rutas completas de categoría como claves de `summaries` y los identificadores de enlace del sitio como claves de `links`. Weblate gestiona las traducciones en el `ui.json` de cada idioma. Estos archivos están en el repositorio público, por lo que puedes proponer los cambios desde el navegador. [Referencia de configuración del portal](https://github.com/filobot/docs/blob/docs-v2/docs/portal-settings.md) · [Configuración del sitio](https://github.com/filobot/docs/blob/docs-v2/site.json) · [Interfaz en inglés](https://github.com/filobot/docs/blob/docs-v2/en-US/ui.json)

## Previsualiza el cambio {#preview}

Para editar la guía que estás leyendo, pulsa **Editar en GitHub** en la cabecera del artículo. El editor abre el original en inglés de la rama que estás leyendo, aunque veas una traducción. Para actualizar una traducción, usa Weblate. También puedes iniciar sesión en GitHub, abrir `en-US/` en la rama que quieras editar y pulsar el lápiz de una guía o **Add file → Create new file** en la carpeta correspondiente. Revisa los títulos, enlaces y bloques de código en la pestaña **Preview**. Pulsa **Commit changes** para guardar en una rama nueva. Si careces de permisos de escritura, GitHub te ofrece crear un fork para proponer el cambio en una pull request. [Abrir las guías en GitHub](https://github.com/filobot/docs/tree/docs-v2/en-US)

GitHub ejecuta **Check documentation** en la pull request. Abre la pestaña **Checks** para ver el resultado y el archivo que hay que corregir.

## Envía el cambio y revisa la traducción {#submit}

1. Si has trabajado en local, sube tu rama a tu fork o a `filobot/docs`. En GitHub, elige la rama de destino (en este ejemplo, `docs-v2`) en **base** y tu rama en **compare**. Selecciona **Create pull request**, explica qué tarea facilita el cambio e indica cómo has comprobado los comandos o permisos. [Comparar tu rama con docs-v2](https://github.com/filobot/docs/compare/docs-v2...docs-v2)
2. La guía inglesa puede publicarse cuando se integre el cambio. En la misma URL, quien haya elegido español verá el original inglés hasta que llegue la primera traducción. Una guía que ya estaba traducida conserva su última versión en español mientras tanto.
3. Cuando el componente del proyecto esté conectado, revisa el español en Weblate. Su pull request devuelve el Markdown traducido bajo `es-ES/` con la misma ruta relativa. Antes de integrarla, revisa la redacción, los ejemplos de código y los identificadores de sección. [Flujo de Weblate para Filo](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md)
