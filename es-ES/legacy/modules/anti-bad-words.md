# Anti Malas Palabras

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo sancionará a aquellos usuarios que envíen mensajes con palabras malas.

> Recomendamos usar este módulo si administras una comunidad.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` y `MANAGE_MESSAGES`.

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

Para habilitar el módulo debes ejecutar el siguiente comando: /anti-bad-words enable.

**Ejemplo**: /anti-bad-words enable.

> Este módulo se puede complementar con el módulo **[Auto Moderación](auto-moderation.md)**.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /anti-bad-words disable.

**Ejemplo**: /anti-bad-words disable.

## Pasos para banear una mala palabra {#steps-to-ban-a-bad-word}

### Paso 1: Banear una mala palabra {#step-1-ban-a-bad-word}

Para banear una mala palabra debes ejecutar el siguiente comando: /anti-bad-words word `action:Add` `word:<Mala palabra>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words word `action:Add` `word:Kawaii`.

## Pasos para desbanear una mala palabra {#steps-to-unban-a-bad-word}

### Paso 1: Desbanear una mala palabra {#step-1-unban-a-bad-word}

Para desbanear una mala palabra debes ejecutar el siguiente comando: /anti-bad-words word `action:Remove` `word:<Mala palabra>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words word `action:Remove` `word:Kawaii`.

## Pasos para activar el filtro agresivo {#steps-to-enable-the-aggressive-filter}

### Paso 1:  Activar el filtro agresivo {#step-1-enable-the-aggressive-filter}

Para activar el filtro agresivo debes ejecutar el siguiente comando: /anti-bad-words aggresive-filter `action:Enable`.

**Ejemplo**: /anti-bad-words aggresive-filter `action:Enable`.

> Activar el filtro agresivo puede ocasionar una mayor cantidad de falsos positivos.

## Pasos para desactivar el filtro agresivo {#steps-to-disable-the-aggressive-filter}

### Paso 1:  Desactivar el filtro agresivo {#step-1-disable-the-aggressive-filter}

Para desactivar el filtro agresivo debes ejecutar el siguiente comando: /anti-bad-words aggresive-filter `action:Disable`.

**Ejemplo**: /anti-bad-words aggresive-filter `action:Disable`.

## Pasos para establecer una sanción {#steps-to-set-a-sanction}

### Paso 1: Establecer una sanción {#step-1-set-a-sanction}

Para establecer una sanción debes ejecutar el siguiente comando: /anti-bad-words action `action:<Acción>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Puede ver una lista completa de las acciones que admite Filo haciendo **[clic aquí](actions-list.md)**.

**Ejemplo**: /anti-bad-words action `action:Temporarily mute the user` `time:1h`.

## Steps to add a channel to the allowed list {#steps-to-add-a-channel-to-the-allowed-list}

### Paso 1: Add a channel to the allowed list {#step-1-add-a-channel-to-the-allowed-list}

Para add a channel to the allowed list debes ejecutar el siguiente comando: /anti-bad-words channel `action:Add` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words channel `action:Add` `channel:#spam-allowed`.

> Si añades un canal a la lista de permitidos, este módulo no funcionará en dicho canal.

## Steps to remove a channel to the allowed list {#steps-to-remove-a-channel-to-the-allowed-list}

### Paso 1: Remove a channel to the allowed list {#step-1-remove-a-channel-to-the-allowed-list}

Para remove a channel to the allowed list debes ejecutar el siguiente comando: /anti-bad-words channel `action:Remove` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words channel `action:Remove` `channel:#general`.

> Si eliminas un canal de la lista de permitidos, este módulo funcionará en dicho canal.

## Steps to add a role to the allowed list {#steps-to-add-a-role-to-the-allowed-list}

### Paso 1: Add a role to the allowed list {#step-1-add-a-role-to-the-allowed-list}

Para add a role to the allowed list debes ejecutar el siguiente comando: /anti-bad-words role `action:Add` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words role `action:Add` `role:@Moderators`.

> Si añades un rol a la lista de permitidos, cualquier que tenga este rol estará exento del funcionamiento de este módulo.

## Steps to remove a role to the allowed list {#steps-to-remove-a-role-to-the-allowed-list}

### Paso 1: Remove a role to the allowed list {#step-1-remove-a-role-to-the-allowed-list}

Para remove a role to the allowed list debes ejecutar el siguiente comando: /anti-bad-words role `action:Remove` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-bad-words role `action:Remove` `role:@Moderators`.

> Si eliminas un rol de la lista de permitidos, cualquier que tenga este rol ya no estará exento del funcionamiento de este módulo.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /anti-bad-words reset.

**Ejemplo**: /anti-bad-words reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
