# Anti Enlaces Externos

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo sancionará a aquellos usuarios que envíen en su mensaje algún tipo de enlace.

> Recomendamos usar este módulo si administras una comunidad.

> Todos los enlaces de Discord harán bypass a este módulo.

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

Para habilitar el módulo debes ejecutar el siguiente comando: /anti-external-links enable.

**Ejemplo**: /anti-external-links enable.

> Este módulo se puede complementar con el módulo **[Auto Moderación](auto-moderation.md)**.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /anti-external-links disable.

**Ejemplo**: /anti-external-links disable.

## Pasos para agregar una URL a la lista de permitidas {#steps-to-add-a-url-to-the-allowed-list}

### Pasos para añadir un subdominio a la lista de permitidos {#steps-to-add-a-subdomain-to-the-allowed-list}

#### Paso 1: Añadir un subdominio a la lista de permitidos {#step-1-add-a-subdomain-to-the-allowed-list}

Para añadir un subdominio a la lista de permitidos debes ejecutar el siguiente comando: /anti-external-links link `action:Add` `link:<URL>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Es obligatorio que la URL tenga el protocolo **HTTPS** habilitado, de lo contrario no podrá ser añadida a la lista de permitidas.

**Ejemplo**: /anti-external-links link `action:Add` `link:https://wiki.filobot.xyz`.

> Puedes permitir todos los subdominios de un dominio reemplazando el subdominio por un asterisco.
> **Ejemplo**: https://*.filobot.xyz.

> Puedes permitir todos los enlaces de un dominio y sus subdominios sustituyendo el subdominio y el path por asterísco tal y como se describe en este artículo.
> **Ejemplo**: https://*.filobot.xyz/*.

### Pasos para añadir un dominio a la lista de permitidos {#steps-to-add-a-domain-to-the-allowed-list}

#### Paso 1: Añadir un dominio a la lista de permitidos {#step-1-add-a-domain-to-the-allowed-list}

Para añadir un dominio a la lista de permitidos debes ejecutar el siguiente comando: /anti-external-links link `action:Add` `link:<URL>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Es obligatorio que la URL tenga el protocolo **HTTPS** habilitado, de lo contrario no podrá ser añadida a la lista de permitidas.

**Ejemplo**: /anti-external-links link `action:Add` `link:https://filobot.xyz`.

> Puedes permitir todos los enlaces de un dominio y sus subdominios sustituyendo el subdominio y el path por asterísco tal y como se describe en este artículo.
> **Ejemplo**: https://*.filobot.xyz/*.

### Pasos para añadir una ruta a la lista de permitidos {#steps-to-add-a-path-to-the-allowed-list}

#### Paso 1: Añadir una ruta a la lista de permitidos {#step-1-add-a-path-to-the-allowed-list}

Para añadir una ruta a la lista de permitidos debes ejecutar el siguiente comando: /anti-external-links link `action:Add` `link:<URL>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Es obligatorio que la URL tenga el protocolo **HTTPS** habilitado, de lo contrario no podrá ser añadida a la lista de permitidas.

**Ejemplo**: /anti-external-links link `action:Add` `link:https://wiki.filobot.xyz/en/home`.

> Puedes permitir todas las rutas de un dominio reemplazando la ruta por un asterisco.
> **Ejemplo**: https://filobot.xyz/*.

> Puedes permitir todos los enlaces de un dominio y sus subdominios sustituyendo el subdominio y el path por asterísco tal y como se describe en este artículo.
> **Ejemplo**: https://*.filobot.xyz/*.

### Pasos para eliminar una URL de la lista de permitidas {#steps-to-remove-a-url-from-the-allowed-list}

#### Paso 1: Eliminar una URL de la lista de permitidas {#step-1-remove-a-url-from-the-allowed-list}

Para eliminar una url de la lista de permitidas debes ejecutar el siguiente comando: /anti-external-links link `action:Remove` `link:<URL>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Es obligatorio que la URL tenga el protocolo **HTTPS** habilitado, de lo contrario no podrá ser añadida a la lista de permitidas.

**Ejemplo**: /anti-external-links link `action:Remove` `link:https://filobot.xyz`.

## Pasos para activar el ignorar los enlaces de Filo {#steps-to-enable-bypassing-of-filo-links}

### Paso 1: Activar el ignorar los enlaces de Filo {#step-1-enable-bypassing-of-filo-links}

Para activar el ignorar los enlaces de filo debes ejecutar el siguiente comando: /anti-external-links filo `action:Enable`.

**Ejemplo**: /anti-external-links filo `action:Enable`.

## Pasos para desactivar el ignorar los enlaces de Filo {#steps-to-disable-bypassing-of-filo-links}

### Paso 1: Desactivar el ignorar los enlaces de Filo {#step-1-disable-bypassing-of-filo-links}

Para desactivar el ignorar los enlaces de filo debes ejecutar el siguiente comando: /anti-external-links filo `action:Disable`.

**Ejemplo**: /anti-external-links filo `action:Disable`.

## Pasos para activar el ignorar los enlaces de Discord {#steps-to-enable-bypassing-of-discord-links}

### Paso 1: Pasos para activar el ignorar los enlaces de Discord {#step-1-enable-bypassing-of-discord-links}

Para pasos para activar el ignorar los enlaces de discord debes ejecutar el siguiente comando: /anti-external-links discord `action:Enable`.

**Ejemplo**: /anti-external-links discord `action:Enable`.

## Pasos para desactivar el ignorar los enlaces de Discord {#steps-to-disable-bypassing-of-discord-links}

### Paso 1: Desactivar el ignorar los enlaces de Discord {#step-1-disable-bypassing-of-discord-links}

Para desactivar el ignorar los enlaces de discord debes ejecutar el siguiente comando: /anti-external-links discord `action:Disable`.

**Ejemplo**: /anti-external-links discord `action:Disable`.

## Pasos para establecer una sanción {#steps-to-set-a-sanction}

### Paso 1: Establecer una sanción {#step-1-set-a-sanction}

Para establecer una sanción debes ejecutar el siguiente comando: /anti-external-links action `action:<Acción>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Puede ver una lista completa de las acciones que admite Filo haciendo **[clic aquí](actions-list.md)**.

**Ejemplo**: /anti-external-links action `action:Temporarily mute the user` `time:1h`.

## Steps to add a channel to the allowed list {#steps-to-add-a-channel-to-the-allowed-list}

### Paso 1: Add a channel to the allowed list {#step-1-add-a-channel-to-the-allowed-list}

Para add a channel to the allowed list debes ejecutar el siguiente comando: /anti-external-links channel `action:Add` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-external-links channel `action:Add` `channel:#spam-allowed`.

> Si añades un canal a la lista de permitidos, este módulo no funcionará en dicho canal.

## Steps to remove a channel to the allowed list {#steps-to-remove-a-channel-to-the-allowed-list}

### Paso 1: Remove a channel to the allowed list {#step-1-remove-a-channel-to-the-allowed-list}

Para remove a channel to the allowed list debes ejecutar el siguiente comando: /anti-external-links channel `action:Remove` `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-external-links channel `action:Remove` `channel:#general`.

> Si eliminas un canal de la lista de permitidos, este módulo funcionará en dicho canal.

## Steps to add a role to the allowed list {#steps-to-add-a-role-to-the-allowed-list}

### Paso 1: Add a role to the allowed list {#step-1-add-a-role-to-the-allowed-list}

Para add a role to the allowed list debes ejecutar el siguiente comando: /anti-external-links role `action:Add` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-external-links role `action:Add` `role:@Moderators`.

> Si añades un rol a la lista de permitidos, cualquier que tenga este rol estará exento del funcionamiento de este módulo.

## Steps to remove a role to the allowed list {#steps-to-remove-a-role-to-the-allowed-list}

### Paso 1: Remove a role to the allowed list {#step-1-remove-a-role-to-the-allowed-list}

Para remove a role to the allowed list debes ejecutar el siguiente comando: /anti-external-links role `action:Remove` `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /anti-external-links role `action:Remove` `role:@Moderators`.

> Si eliminas un rol de la lista de permitidos, cualquier que tenga este rol ya no estará exento del funcionamiento de este módulo.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /anti-external-links reset.

**Ejemplo**: /anti-external-links reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
