# Solución de problemas

Descubre qué significa un error de Filo y cómo solucionarlo.

## Algo salió mal {#something-went-wrong}

Este mensaje general puede tener dos causas.

```discord-message
channel: staff
messages:
  - by: User
    command: /ban
    embed:
      color: error
      title: 🚨 Algo salió mal al intentar ejecutar esa acción
      text: "**[Contáctanos](#)** para obtener más instrucciones sobre lo que sucedió."
    buttons:
      - label: Contáctenos
        style: link
```

- **A Filo le falta algo.** Casi siempre es un permiso o un rol mal colocado. [Comprueba los roles y permisos](../essentials/permissions.md) y vuelve a intentarlo.
- **Filo o Discord tienen un problema.** Si los permisos están bien, pulsa **Contáctenos** e indica al equipo de soporte qué comando has usado y cuándo. Si el mensaje incluye una ID, cópiala también.

## Un módulo está desactivado {#module-disabled}

El comando necesita un módulo que está desactivado. El mensaje indica el módulo y el comando que lo activa.

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes channel
    embed:
      color: error
      text: |
        🛑 El módulo **bienvenidas** necesita estar activado antes.

        **CONSEJO**: Activa este módulo ejecutando este comando: **/welcomes enable** `module: Welcome message`.
```

## Un módulo está activado, pero no hace nada {#module-does-nothing}

Comprueba estos puntos en orden:

1. Ejecuta el comando `view` del módulo y confirma su estado y su canal. Filo puede desactivar un módulo cuando desaparece su canal o su webhook.
2. [Comprueba los permisos de Filo en el canal](../essentials/permissions.md#channel-access).
3. [Comprueba el orden de los roles](../essentials/permissions.md#role-order). Filo no puede actuar sobre un miembro cuyo rol más alto esté a la misma altura que el suyo o por encima.
4. Haz la prueba con una cuenta que no tenga roles del equipo. [Los filtros ignoran a los administradores y a los roles exentos](../moderation/message-filters.md#exceptions).

## No puedes ejecutar un comando {#missing-permission}

El mensaje indica el permiso que necesitas. Pide a un administrador que se lo dé a uno de tus roles, ya sea en Discord o como [permiso de Filo](filo-permissions.md).

Si el mensaje dice que los administradores han desactivado el comando, alguien lo ha desactivado en `/setup`. [Gestiona el acceso a los comandos](commands.md#access)

## No puedes actuar sobre un miembro {#member-out-of-reach}

Tu rol más alto debe estar por encima del rol más alto del miembro. Algunos miembros siempre quedan fuera de alcance, como el propietario del servidor, los administradores y quienes tienen **EVADE_SANCTIONS**. [Quién puede sancionar a quién](../moderation/sanctions.md#who)

## El menú de configuración ha dejado de funcionar {#setup-expired}

El menú dura 14 minutos y abrir uno nuevo cierra el anterior. Vuelve a ejecutar `/setup`.

## Una API no responde {#api-error}

Algunos comandos, como las estadísticas de juegos y el tiempo, obtienen sus datos de otro servicio. Espera unos minutos y vuelve a intentarlo.

## Filo no responde en absoluto {#no-answer}

1. Consulta [el estado de Filo](https://status.filo.gg).
2. Escribe `/` en el canal. Si no aparecen los comandos de Filo, comprueba que tienes **Usar comandos de aplicaciones** en él.
3. Abre **Ajustes del servidor → Integraciones → Filo** y comprueba que nadie ha restringido el comando o el canal.
4. Si los comandos no aparecen en ningún canal, [vuelve a invitar a Filo](https://filo.gg/invite). No hace falta que lo expulses antes.

## Sigues necesitando ayuda {#support}

Entra en el [servidor de Discord de Filo](https://filo.gg/discord) y cuenta qué has hecho, qué esperabas y qué ha ocurrido. Incluye una captura del error si la tienes.

[Errores comunes en la wiki de Filo](https://wiki.filobot.xyz/es/topics/errors)
