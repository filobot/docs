# Rol Silenciado

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo le permitirá configurar el rol Silenciado.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Pasos para crear el rol Silenciado {#steps-to-create-the-muted-role}

### Paso 1: Crea el rol Silenciado {#step-1-create-the-the-muted-role}

Para crea el rol silenciado debes ejecutar el siguiente comando: /core roles muted.

**Ejemplo**: /core roles muted.

> Filo requiere los siguientes permisos avanzados: `VIEW_CHANNEL`, `MANAGE_CHANNELS` y `MANAGE_ROLES`.

## Pasos para establecer el rol Silenciado {#steps-to-set-a-existing-muted-role}

### Paso 1: Establecer el rol Silenciado {#step-1-set-a-existing-muted-role}

Para establecer el rol silenciado debes ejecutar el siguiente comando: /core roles muted `role:<@Rol/ID del Rol>`.

> No incluyas `<>` cuando estés ejecutando el comando.

**Ejemplo**: /core roles muted `role:@Muted`.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /core roles reset.

**Ejemplo**: /core roles reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
