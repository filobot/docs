# Deshabilitar Comandos

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá desactivar los comandos de Filo para todos los miembros del servidor (incluido tú).

> The documentation for this module is out of date. See an updated version by **[clicking here](../commands.md)**.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Pasos para deshabilitar un comando {#steps-to-disable-a-command}

### Paso 1: Deshabilitar un comando {#step-1-disable-a-command}

Para deshabilitar un comando debes ejecutar el siguiente comando: /commands disable `target:Command` `value:<Comando>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /commands disable `taarget:Command` `value:ping`.

## Pasos para habilitar un comando {#steps-to-enable-a-command}

### Paso 1: Habilitar un comando {#step-1-enable-a-command}

Para habilitar un comando debes ejecutar el siguiente comando: /commands enable `target:Command` `value:<Comando>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /commands enable `target:Command` `value:ping`.

## Pasos paraa deshabilitar una categoría de comandos {#steps-to-disable-a-category-of-commands}

### Paso 1: Deshabilitar una categoría de comandos {#step-1-disable-a-category-of-commands}

Para deshabilitar una categoría de comandos debes ejecutar el siguiente comando: /commands disable `target:Category` `value:<Categoría>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /commands disable `taarget:Category` `value:Core`.

## Pasos paraa habilitar una categoría de comandos {#steps-to-enable-a-category-of-commands}

### Paso 1: Habilitar una categoría de comandos {#step-1-enable-a-category-of-commands}

Para habilitar una categoría de comandos debes ejecutar el siguiente comando: /commands enable `target:Category` `value:<Categoría>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /commands enable `target:Category` `value:Core`.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /commands reset.

**Ejemplo**: /commands reset.
