# Auto Moderación

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo sancionará automáticamente a un usuario cuando alcance un nivel de moderación previamente establecido.

> Recomendamos usar este módulo si administras una comunidad.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere los siguientes permisos avanzados: `MANAGE_MESSAGES`, `MANAGE_ROLES`, `KICK_MEMBERS` y`BAN_MEMBERS` (si aplica).

- Filo requiere los siguientes permisos básicos: `VIEW_CHANNEL`, `SEND_MESSAGES` y `EMBED_LINKS`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Excepciones del módulo {#module-exceptions}

Este módulo tiene excepciones, lo que significa que no funcionará si se cumplen algunos de los requisitos que se mencionan a continuación:

- Si Filo no tiene los permisos `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` y `MANAGE_MESSAGES`. **^1^**

- Si el usuario tiene el permiso `ADMINISTRATOR`. **^2^**

- Si el usuario tiene el permiso `MANAGE_GUILD`. **^2^**

- Si el usuario tiene el permiso `EVADE_SANCTIONS`. **^2^**

- Si la posición de los roles de Filo es más baja que la de los roles del usuario. **^2^**

- Si la posición de los roles de Filo es igual que la de los roles del usuario. **^2^**

**^1^** Si se cumple este requisito, la configuración del módulo se restablecerá.

**^2^** Si se cumplen estos o algunos de los requisitos, el módulo no funcionará.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /auto-moderation enable.

**Ejemplo**: /auto-moderation enable.

> Este módulo se puede complementar con el módulo **[Anti Evasión](anti-evasion.md)**.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /auto-moderation disable.

**Ejemplo**: /auto-moderation disable.

## Pasos para añadir un nivel {#steps-to-add-a-level}

### Paso 1: Añadir un nivel {#step-1-add-a-level}

Para añadir un nivel debes ejecutar el siguiente comando: /auto-moderation add `warnings:<Advertencias>` `action:Acción`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Puede ver una lista completa de las acciones que admite Filo haciendo **[clic aquí](actions-list.md)**.

**Ejemplo**: /auto-moderation add `warnings:3` `action:Temporarily mute the user` `time:1h`.

## Pasos para eliminar un nivel {#steps-to-remove-a-level}

### Paso 1: Eliminar un nivel {#step-1-remove-a-level}

Para eliminar un nivel debes ejecutar el siguiente comando: /auto-moderation remove `level:<Nivel>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /auto-moderation remove `level:1`.

## Pasos para establecer la información de un nivel {#steps-to-set-the-information-of-a-level}

### Paso 1: Establecer la información de un nivel {#step-1-set-the-information-of-a-level}

Para establecer la información de un nivel debes ejecutar el siguiente comando: /auto-moderation set `level:<Nivel>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /auto-moderation set `level:1` `warnings: 3` `action:Temporarily mute the user` `time:1h`.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /auto-moderation reset.

**Ejemplo**: /auto-moderation reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
