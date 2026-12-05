# Cómo contribuir a la documentación

Puedes corregir un comando del bot, aclarar un permiso o escribir una guía. Empieza por el Markdown en inglés estadounidense de `filobot/docs` y envía el cambio a la rama `docs-v2`.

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

## Pon nombre a las carpetas {#folders}

Cuando añadas una carpeta, edita `en-US/folders.json` para darle un nombre visible. La clave es su ruta completa desde el directorio del idioma, sin barras al principio ni al final. Por ejemplo, `"moderation/modules": "Modules"` en inglés y `"moderation/modules": "Módulos"` en `es-ES/folders.json` nombran la misma carpeta. Ambos idiomas conservan las claves y las rutas de archivos y URL, salvo el código de idioma. Mientras falte una etiqueta en español, el lector muestra la inglesa si existe. [Nombres de carpeta en español](https://github.com/filobot/docs/blob/docs-v2/es-ES/folders.json)

## Previsualiza el cambio {#preview}

Cualquier persona puede leer el Markdown en el repositorio público. Para contribuir desde el navegador, inicia sesión en GitHub y abre `en-US/` en la rama `docs-v2`. Abre una guía y pulsa el lápiz para editarla o elige **Add file → Create new file** en la carpeta correspondiente. Revisa los títulos, enlaces y bloques de código en la pestaña **Preview**. Pulsa **Commit changes** para guardar en una rama nueva. Si careces de permisos de escritura, GitHub te ofrece crear un fork para proponer el cambio en una pull request. [Abrir las guías en GitHub](https://github.com/filobot/docs/tree/docs-v2/en-US)

Si tienes acceso de lectura al repositorio privado del frontend, también puedes previsualizar el artículo en el lector completo de Filo. Clona los dos repositorios uno al lado del otro y crea una rama de contenido antes de editar. Usa la versión de Node.js indicada en `docs-frontend/.nvmrc`.

```sh
git clone --branch docs-v2 https://github.com/filobot/docs.git
cd docs
git switch -c docs/check-report-access
cd ..
git clone https://github.com/filobot/docs-frontend.git
cd docs-frontend
npm ci
npm run dev
```

Si ya tienes ambos repositorios, trabaja en tus copias. Abre la dirección local que muestra Vite, selecciona tu rama de contenido en el menú de versiones y entra en el artículo. Comprueba el icono, los enlaces de sección y los nombres de las carpetas. Guarda otra edición para verla en el lector. [Instrucciones del frontend](https://github.com/filobot/docs-frontend#run-locally)

## Envía el cambio y revisa la traducción {#submit}

1. Si has trabajado en local, sube tu rama a tu fork o a `filobot/docs`. En GitHub, elige `docs-v2` en **base** y tu rama en **compare**. Selecciona **Create pull request**, explica qué tarea facilita el cambio e indica cómo has comprobado los comandos o permisos. [Comparar tu rama con docs-v2](https://github.com/filobot/docs/compare/docs-v2...docs-v2)
2. La guía inglesa puede publicarse cuando se integre el cambio. Una guía nueva se muestra en inglés en la ruta española hasta que llegue su traducción. Una guía que ya estaba traducida conserva su última versión en español mientras tanto.
3. Cuando el componente del proyecto esté conectado, revisa el español en Weblate. Su pull request devuelve el Markdown traducido bajo `es-ES/` con la misma ruta relativa. Antes de integrarla, revisa la redacción, los ejemplos de código y los identificadores de sección. [Flujo de Weblate para Filo](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md)
