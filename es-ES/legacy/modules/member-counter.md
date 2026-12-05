# Contador de Miembros

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá mostrar el contador de miembros de tu gremio en un canal de voz.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL` y `MANAGE_CHANNELS`.

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /member-counter enable `module:Member counter channel`.

**Ejemplo**: /member-counter enable `module:Member counter channel`.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /member-counter disable `module:Member counter channel`.

**Ejemplo**: /member-counter disable `module:Member counter channel`.

## Pasos para establecer el canal de contador de miembros {#steps-to-set-the-member-counter-channel}

### Paso 1: Establecer el canal contador de miembros {#step-1-set-the-member-counter-channel}

Para establecer el canal contador de miembros debes ejecutar el siguiente comando: /member-counter channel `channel:<Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /member-counter channel `channel:123456789123456789`.

> El canal que selecciones debe ser un **canal de voz**, de lo contrario, el módulo no funcionará.

> Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL` y `MANAGE_CHANNELS`.

## Pasos para establecer el nombre del canal contador de miembros {#steps-to-set-the-member-counter-channel-name}

### Paso 1: Establecer el nombre del canal contador de miembros {#step-1-set-the-member-counter-channel-name}

Para establecer el nombre del canal contador de miembros debes ejecutar el siguiente comando: /member-counter name `name:<Nombre {{members}}>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> El nombre del canal no puede exceder los **100 caracteres** de longitud y debe incluir la variable `{{members}}` en el contenido.

**Ejemplo**: /member-counter name `name:👥 Members: {{members}}`.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /member-counter reset.

**Ejemplo**: /member-counter reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
