# Avisos de sanciones

Descubre qué recibe un miembro por mensaje directo cuando tu equipo lo sanciona.

## Qué recibe el miembro {#message}

Filo envía la razón y el número de caso para que el miembro sepa qué ha ocurrido.

```discord-message
embed:
  color: warn
  title: ⚠️ ¡Has sido advertido del gremio Night Owls!
  text: Has recibido esta notificación porque has sido advertido del gremio **Night Owls**.
  fields:
    - name: Responsable
      value: "**[User](#)** (234567890123456789)"
    - name: ID del caso
      value: "#15"
    - name: Razón
      value: Publicidad en general
```

Si el miembro ha cerrado sus mensajes directos o ha salido del servidor, Discord no entrega el aviso. La sanción se aplica igualmente.

## Omite un aviso concreto {#silent}

Añade `silent: Yes` al comando:

```discord
/warn user: @Zed reason: Publicidad en general silent: Yes
```

## Cambia el ajuste del servidor {#setting}

Los avisos están activados de forma predeterminada. Este comando cambia el ajuste para todo el servidor:

```discord
/core moderation dm-notifications action: Disable
```

> [!IMPORTANT]
> Prueba el ajuste con una segunda cuenta antes de confiar en él. Si el aviso sigue llegando, vuelve a activar los avisos y usa `silent: Yes` en cada comando.

[Avisos por mensaje directo en la wiki de Filo](https://wiki.filobot.xyz/es/modules/moderation-parameters/dm-notifications)
