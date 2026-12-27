# Roles y permisos

Da acceso a la configuración a tu equipo y comprueba que Filo llega a los miembros, roles y canales con los que trabaja.

## ¿Quién puede abrir la configuración? {#setup-access}

El comando `/setup` y los comandos de cada módulo admiten a los miembros que tienen el permiso **Administrador** de Discord o el permiso **ADMINISTRATOR** asignado mediante el sistema de roles de Filo.

Si prefieres no repartir permisos de Discord, da a un rol solo los permisos de Filo que necesite, como advertir a miembros o aprobar reportes. [Asigna permisos de Filo a un rol](../reference/filo-permissions.md)

## Comprueba el orden de los roles {#role-order}

Abre **Ajustes del servidor → Roles** en Discord. Coloca el rol más alto de Filo por encima de los roles que debe gestionar o moderar. Los miembros cuyo rol más alto esté a la misma altura que el de Filo o por encima quedan fuera de su alcance.

La misma regla se aplica a tu equipo. Un moderador no puede actuar sobre alguien cuyo rol más alto esté a la misma altura que el suyo o por encima.

> [!IMPORTANT]
> Un rol nuevo aparece al final de la lista. Cuando crees un rol para tu equipo, vuelve a comprobar el orden.

## Comprueba el canal de destino {#channel-access}

Un canal puede modificar los permisos del rol de Filo. Abre los ajustes de **Permisos** del canal y compáralos con esta tabla.

| Tarea | Lo que necesita Filo |
| --- | --- |
| Mensajes de bienvenida y despedida | **Ver canal** y **Enviar mensajes**, además de **Insertar enlaces** para los embeds |
| Rol de bienvenida y `/role` | **Gestionar roles** |
| Filtros de mensajes | **Ver canal**, **Enviar mensajes**, **Insertar enlaces**, **Usar emojis externos** y **Gestionar mensajes** |
| Registro de auditoría | **Gestionar webhooks** en el canal del registro |
| Reportes | **Ver canal**, **Enviar mensajes**, **Insertar enlaces** y **Leer el historial de mensajes** |
| Contador de miembros | **Ver canal**, **Conectar** y **Gestionar canales** en el canal de voz |
| Rol de silenciados | **Gestionar roles** y **Gestionar canales** |
| Expulsiones, baneos y aislamientos | **Expulsar miembros**, **Banear miembros** y **Aislar temporalmente a miembros** |

Para el rol de bienvenida, elige uno por debajo del rol más alto de Filo. Los roles que gestionan otras integraciones y el rol predeterminado `@everyone` no se pueden asignar como roles de bienvenida.

[Permisos del rol de bienvenida en la wiki de Filo](https://wiki.filobot.xyz/es/modules/welcomes/role)
