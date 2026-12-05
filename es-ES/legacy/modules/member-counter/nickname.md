# Apodo Contador de Miembros

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá establecer un contador de miembros en el apodo de Filo.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere el siguiente permiso avanzado: `CHANGE_NICKNAME`.

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Excepciones del módulo {#module-exceptions}

Este módulo tiene excepciones, lo que significa que no funcionará si se cumplen algunos de los requisitos que se mencionan a continuación:

- Si Filo no tiene el permiso `CHANGE_NICKNAME`. **^1^**

**^1^** Si se cumple este requisito, la configuración del módulo se restablecerá.

## Pasos para habilitar el módulo {#steps-to-enable-the-module}

### Paso 1: Habilitar el módulo {#step-1-enable-the-module}

Para habilitar el módulo debes ejecutar el siguiente comando: /member-counter enable `module:Member counter nickname`.

**Ejemplo**: /member-counter enable `module:Member counter nickname`.

## Pasos para deshabilitar el módulo {#steps-to-disable-the-module}

### Paso 1: Deshabilitar el módulo {#step-1-disable-the-module}

Para deshabilitar el módulo debes ejecutar el siguiente comando: /member-counter disable `module:Member counter nickname`.

**Ejemplo**: /member-counter disable `module:Member counter nickname`.

## Pasos para establecer el apodo {#steps-to-set-the-nickname}

### Paso 1: Establecer el apodo {#step-1-set-the-nickname}

Para establecer el apodo debes ejecutar el siguiente comando: /member-counter nickname `nickname:<Nombre {{members}}>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> El apodo no puede exceder los **32 caracteres** de longitud y debe incluir la variable `{{members}}` en el contenido.

**Ejemplo**: /member-counter nickname `nickname:👥 Members: {{members}}`.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /member-counter reset.

**Ejemplo**: /member-counter reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
