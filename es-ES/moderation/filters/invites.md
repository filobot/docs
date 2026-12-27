# Invitaciones

Frena las invitaciones a otros servidores de Discord y elige qué servidores son bienvenidos.

## Activa el filtro {#enable}

```discord
/anti-invites enable
```

Las invitaciones a tu propio servidor siempre pasan. Filo también ignora las invitaciones a los servidores oficiales de Discord y al servidor de Filo hasta que indiques lo contrario. Las invitaciones caducadas o no válidas cuentan como invitaciones a otro servidor.

```discord-message
channel: general
messages:
  - author: Zed
    text: ¡Entrad en mi servidor! discord.gg/example
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) ha sido advertido del gremio.
      fields:
        - name: ID del caso
          value: "#13"
        - name: Razón
          value: El mensaje que has enviado contiene una invitación de gremio.
```

## Permite un servidor {#allow}

Añade hasta 100 servidores por su ID. Para copiarla, activa el **Modo de desarrollador** en los ajustes avanzados de Discord, abre el menú del nombre del servidor y selecciona **Copiar ID del servidor**.

```discord
/anti-invites guild action: Add guild: 123456789012345678
```

## Servidores oficiales {#official-servers}

Cambia lo que ocurre con las invitaciones a los servidores oficiales:

```discord
/anti-invites discord action: Disable
/anti-invites filo action: Disable
```

Cuando desactivas un interruptor, el filtro frena también esas invitaciones.

## Excepciones {#exceptions}

Usa `/anti-invites channel` para eximir un canal de alianzas o de autopromoción y `/anti-invites role` para eximir un rol. [Cómo funcionan las excepciones y las acciones](../message-filters.md#exceptions)

[Anti Invitaciones en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-invites)
