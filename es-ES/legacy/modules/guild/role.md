# Configurar un Rol

Esta guía describe una versión anterior de Filo.

## Acerca del módulo {#about-the-module}

Este módulo te permitirá configurar las propiedades y permisos de un rol en Filo.

## Empezando {#getting-started}

Antes de continuar con este artículo, debes tener en cuenta una serie de elementos que pueden influir cuando vayas a realizar alguna acción descrita en esta página:

- Filo requiere el siguiente permiso básico: `VIEW_CHANNEL`.

- Necesitas el permiso `ADMINISTRATOR` para realizar la mayoría de las acciones de este artículo.

## Pasos para configurar los permisos del rol {#steps-to-configure-role-permissions}

Configurar los permisos de un rol te permitirá flexibilizar los permisos que otorgas en el servidor a un rol determinado.

### Pasos para establecer el campo de bits de permisos para un rol {#steps-to-set-the-permissions-bitfield-to-a-role}

### Paso 1: Establecer el campo de bits de permisos para un rol {#step-1-set-the-permissions-bitfield-to-a-role}

Para establecer el campo de bits de permisos para un rol debes ejecutar el siguiente comando: /core roles permissions `role:<@Rol/ID del Rol>` `permission:<Campo de bits>`.

> No incluyas `<>` cuando estés ejecutando el comando.

> Puede ver la calculadora de permisos de Filo haciendo **[clic aquí](https://filobot.xyz/calculator)**.

**Ejemplo**: /core roles permissions `role:@Moderators` `permission:147443`.

> Puedes consultar nuestros paquetes de permisos preestablecidos haciendo **[clic aquí](role/preset-packages.md)**.

## Pasos para restablecer las configuraciones del módulo {#steps-to-reset-module-settings}

### Paso 1: Restablecer las configuraciones del módulo {#step-1-reset-the-module-settings}

Para restablecer las configuraciones del módulo debes ejecutar el siguiente comando: /core roles reset.

**Ejemplo**: /core roles reset.

> Te verás obligado a confirmar la acción que estas a punto de realizar. Una vez la hayas confirmado, no podrás recuperar los datos anteriores.
