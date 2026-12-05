# Anti Invitaciones

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo sancionará a los usuarios hagan spam de invitaciones de servidores ajeno al de usted.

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

Para habilitar el módulo debes ejecutar el siguiente comando: /anti-invites enable.

**Ejemplo**: /anti-invites enable.

> Este módulo se puede complementar con el módulo **[Auto Moderación](auto-moderation.md)**.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /anti-invites disable.

**Ejemplo**: /anti-invites disable.

## Pasos para habilitar el ignorar el servidor de Filo {#steps-to-enable-filo-server-bypass}

### Paso 1: Ignorar el servidor de Filo {#step-1-enable-filo-server-bypass}

Para ignorar el servidor de filo debes ejecutar el siguiente comando: /anti-invites filo `action:Enable`.

**Ejemplo**: /anti-invites filo `action:Enable`.

## Pasos para no ignorar el servidor de Filo {#steps-to-disable-filo-server-bypass}

### Paso 1: No ignorar el servidor de Filo {#step-1-disable-filo-server-bypass}

Para no ignorar el servidor de filo debes ejecutar el siguiente comando: /anti-invites filo `action:Disable`.

**Ejemplo**: /anti-invites filo `action:Disable`.

## Pasos para ignorar los servidores oficiales de Discord {#steps-to-enable-discord-official-servers-bypass}

### Paso 1: Ignorar los servidores oficiales de Discord {#step-1-enable-discord-official-servers-bypass}

Para ignorar los servidores oficiales de discord debes ejecutar el siguiente comando: /anti-invites discord `action:Enable`.

**Ejemplo**: /anti-invites discord `action:Enable`.

## Pasos para no ignorar los servidores oficiales de Discord {#steps-to-disable-discord-official-servers-bypass}

### Paso 1: No ignorar los servidores oficiales de Discord {#step-1-disable-discord-official-servers-bypass}

Para no ignorar los servidores oficiales de discord debes ejecutar el siguiente comando: /anti-invites discord `action:Disable`.

**Ejemplo**: /anti-invites discord `action:Disable`.

## Pasos para establecer una sanción {#steps-to-set-a-sanction}

### Paso 1: Establecer una sanción {#step-1-set-a-sanction}

Para establecer una sanción debes ejecutar el siguiente comando: /anti-invites action `action:<Acción>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Puede ver una lista completa de las acciones que admite Filo haciendo **[clic aquí](actions-list.md)**.

**Ejemplo**: /anti-invites action `action:Temporarily mute the user` `time:1h`.

## Pasos para añadir un servidor a la lista de permitidos {#steps-to-add-a-server-to-the-allowed-list}

### Paso 1: Añadir un servidor a la lista de permitidos {#step-1-add-a-server-to-the-allowed-list}

Para añadir un servidor a la lista de permitidos debes ejecutar el siguiente comando: /anti-invites guild `action:Add` `guild:<ID del servidor>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites guild `action:Add` `guild:123456789123456789`.

> Consulta este artículo del centro de soporte de Discord haciendo **[clic aquí](https://support.discord.com/hc/en-us/articles/206346498)**

## Pasos para eliminar un servidor de la lista de permitidos {#steps-to-remove-a-server-to-the-allowed-list}

### Paso 1: Eliminar un servidor de la lista de permitidos {#step-1-remove-a-server-to-the-allowed-list}

Para eliminar un servidor de la lista de permitidos debes ejecutar el siguiente comando: /anti-invites guild `action:Remove` `guild:<ID del servidor>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites guild `action:Remove` `guild:123456789123456789`.

> Consulta este artículo del centro de soporte de Discord haciendo **[clic aquí](https://support.discord.com/hc/en-us/articles/206346498)**

## Steps to add a channel to the allowed list {#steps-to-add-a-channel-to-the-allowed-list}

### Paso 1: Add a channel to the allowed list {#step-1-add-a-channel-to-the-allowed-list}

Para add a channel to the allowed list debes ejecutar el siguiente comando: /anti-invites channel `action:Add` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites channel `action:Add` `channel:#spam-allowed`.

> Si añades un canal a la lista de permitidos, este módulo no funcionará en dicho canal.

## Steps to remove a channel to the allowed list {#steps-to-remove-a-channel-to-the-allowed-list}

### Paso 1: Remove a channel to the allowed list {#step-1-remove-a-channel-to-the-allowed-list}

Para remove a channel to the allowed list debes ejecutar el siguiente comando: /anti-invites channel `action:Remove` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites channel `action:Remove` `channel:#general`.

> Si eliminas un canal de la lista de permitidos, este módulo funcionará en dicho canal.

## Steps to add a role to the allowed list {#steps-to-add-a-role-to-the-allowed-list}

### Paso 1: Add a role to the allowed list {#step-1-add-a-role-to-the-allowed-list}

Para add a role to the allowed list debes ejecutar el siguiente comando: /anti-invites role `action:Add` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites role `action:Add` `role:@Moderators`.

> Si añades un rol a la lista de permitidos, cualquier que tenga este rol estará exento del funcionamiento de este módulo.

## Steps to remove a role to the allowed list {#steps-to-remove-a-role-to-the-allowed-list}

### Paso 1: Remove a role to the allowed list {#step-1-remove-a-role-to-the-allowed-list}

Para remove a role to the allowed list debes ejecutar el siguiente comando: /anti-invites role `action:Remove` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-invites role `action:Remove` `role:@Moderators`.

> Si eliminas un rol de la lista de permitidos, cualquier que tenga este rol ya no estará exento del funcionamiento de este módulo.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /anti-invites reset.

**Ejemplo**: /anti-invites reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
