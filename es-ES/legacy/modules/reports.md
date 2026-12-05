# Reportes

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo permitirá que los usuarios puedan informar del mal comportamiento de otros usuarios del servidor.

> Recomendamos usar este módulo si administras una comunidad.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL` y `MANAGE_WEBHOOKS`.

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Excepciones del módulo {#module-exceptions}

Este módulo tiene excepciones, lo que significa que no funcionará si se cumplen algunos de los requisitos que se mencionan a continuación:

- Si se ha eliminado el webhook. **^1^**

- Si el webhook comparte un canal con otro módulo de Filo (ej. registros). **^2^**

**^1^** Si se cumple este requisito, la configuración del módulo se restablecerá.

**^2^** Si se cumplen estos o algunos de los requisitos, el módulo no funcionará.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /reports enable.

**Ejemplo**: /reports enable.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /reports disable.

**Ejemplo**: /reports disable.

## Pasos para establer el canal de reportes {#steps-to-set-the-reports-channel}

### Paso 1: Establecer el canal de reportes {#step-1-set-the-reports-channel}

Para establecer el canal de reportes debes ejecutar el siguiente comando: /reports channel `channel:<#Canal/ID del Canal>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /reports channel `channel:#reports`.

> Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL` y `MANAGE_WEBHOOKS`.

> El canal que selecciones debe ser privado y accesible para los moderadores del servidor.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /reports reset.

**Ejemplo**: /reports reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
