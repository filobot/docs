# Despedidas

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá enviar un mensaje de despedida a los antiguos miembros del servidor.

> Recomendamos usar este módulo si administras una comunidad.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL`, `SEND_MESSAGES` y `EMBED_LINKS`.

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Excepciones del módulo {#module-exceptions}

Este módulo tiene excepciones, lo que significa que no funcionará si se cumplen algunos de los requisitos que se mencionan a continuación:

- Si Filo no tiene los permisos `VIEW_CHANNEL`, `SEND_MESSAGES` y `EMBED_LINKS`. **^1^**

**^1^** Si se cumple este requisito, la configuración del módulo se restablecerá.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /farewells enable.

**Ejemplo**: /farewells enable.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /farewells disable.

**Ejemplo**: /farewells disable.

## Pasos para establecer el canal de despedidas {#steps-to-set-the-farewells-channel}

### Paso 1: Establecer el canal de despedidas {#step-1-set-the-farewells-channel}

Para establecer el canal de despedidas debes ejecutar el siguiente comando: /farewells channel `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /farewells channel `channel:#farewells`.

## Pasos para establecer el mensaje de despedida {#steps-to-set-the-farewell-message}

### Paso 1: Establecer el mensaje de despedida {#step-1-set-the-farewell-message}

Para establecer el canal de despedidas debes ejecutar el siguiente comando: /farewells message.

> Dispondrás de **1 minuto** para realizar esta acción.

**Ejemplo**: /farewells message.

> Puedes establecer variables en el mensaje de despedida. Puedes encontrar una lista de todas las variables haciendo **[clic aquí](farewells/variables.md)**.

> ``md
> Goodbye **{{user.tag}}**! 😧
> We look forward to your return in **{{server.name}}**. 👋
> ``
> **Código del mensaje**
>
> Goodbye **DiscordUser#0000**! 😧
> We look forward to your return in **Awesome Server**. 👋
>
> **Resultado del mensaje**

## Pasos para establecer el tipo de mensaje {#steps-to-set-the-message-type}

### Paso 1: Establecer el tipo de mensaje {#step-1-set-the-message-type}

Para establecer el tipo de mensaje debes ejecutar el siguiente comando: /farewells type `type:<Normal/Embed>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /farewells type `type:Embed`.

> Si los usuarios han desactivado la visualización de embeds, no verán el mensaje de despedida.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /farewells reset.

**Ejemplo**: /farewells reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
