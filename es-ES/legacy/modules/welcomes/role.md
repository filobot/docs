# Rol de Bienvenida

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá otorgar un rol de bienvenida a los nuevos miembros.

> Recomendamos usar este módulo si administras una comunidad.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere el siguiente permiso avanzado: `MANAGE_ROLES`.

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Excepciones del módulo {#module-exceptions}

Este módulo tiene excepciones, lo que significa que no funcionará si se cumplen algunos de los requisitos que se mencionan a continuación:

- Si Filo no tiene el permiso `MANAGE_ROLES`. **^1^**

- Si la posición de los roles de Filo es más baja que la de los roles del usuario. **^2^**

- Si la posición de los roles de Filo es igual que la de los roles del usuario. **^2^**

- Si la posición de los roles de Filo es más baja que la del rol de bienvenida. **^2^**

- Si la posición de los roles de Filo es igual que la del rol de bienvenida. **^2^**

**^1^** Si se cumple este requisito, la configuración del módulo se restablecerá.

**^2^** Si se cumplen estos o algunos de los requisitos, el módulo no funcionará.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /welcomes enable `module:Welcome role`.

**Ejemplo**: /welcomes enable `module:Welcome role`.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /welcomes disable `module:Welcome role`.

**Ejemplo**: /welcomes disable `module:Welcome role`.

## Pasos para establecer el rol de bienvenida {#steps-to-set-the-welcome-role}

### Paso 1: Establecer el rol de bienvenida {#step-1-set-the-welcome-role}

Para establecer el rol de bienvenida debes ejecutar el siguiente comando: /welcomes role `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /welcomes role `role:@Newbies`.

> Los roles de Filo deben ser más altos que el rol seleccionado, además, el rol seleccionado no puede ser administrado por una integración.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /welcomes reset.

**Ejemplo**: /welcomes reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
