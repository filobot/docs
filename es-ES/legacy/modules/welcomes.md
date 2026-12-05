# Bienvenidas

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá enviar un mensaje de bienvenida a los nuevos miembros del servidor.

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

Para habilitar el módulo debes ejecutar el siguiente comando: /welcomes enable `module:Welcome message`.

**Ejemplo**: /welcomes enable `module:Welcome message`.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /welcomes disable `module:Welcome message`.

**Ejemplo**: /welcomes disable `module:Welcome message`.

## Pasos para establecer el canal de bienvenidas {#steps-to-set-the-welcomes-channel}

### Paso 1: Establecer el canal de bienvenidas {#step-1-set-the-welcomes-channel}

Para establecer el canal de bienvenidas debes ejecutar el siguiente comando: /welcomes channel `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /welcomes channel `channel:#welcomes`.

## Pasos para establecer el mensaje de bienvenida {#steps-to-set-the-welcome-message}

### Paso 1: Establecer el mensaje de bienvenida {#step-1-set-the-welcome-message}

Para establecer el canal de bienvenidas debes ejecutar el siguiente comando: /welcomes message.

> Dispondrás de **1 minuto** para realizar esta acción.

**Ejemplo**: /welcomes message.

> Puedes establecer variables en el mensaje de bienvenida. Puedes encontrar una lista de todas las variables haciendo **[clic aquí](welcomes/variables.md)**.

> ``md
> Welcome {{@user}} to the server **{{server.name}}**! 😉
> Thanks to you we are **{{server.members}}** total members! 🎉
> ``
> **Código del mensaje**
>
> Welcome @DiscordUser to the server **Awesome Server**! 😉
> Thanks to you we are **123,456** total members! 🎉
>
> **Resultado del mensaje**

## Pasos para establecer el tipo de mensaje {#steps-to-set-the-message-type}

### Paso 1: Establecer el tipo de mensaje {#step-1-set-the-message-type}

Para establecer el tipo de mensaje debes ejecutar el siguiente comando: /welcomes type `type:<Normal/Embed>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /welcomes type `type:Embed`.

> Si los usuarios han desactivado la visualización de embeds, no verán el mensaje de bienvenida.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /welcomes reset.

**Ejemplo**: /welcomes reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
