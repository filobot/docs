# Mensajes de despedida

Publica un mensaje cuando un miembro abandone tu servidor.

## Configura el canal de despedida {#channel}

1. Ejecuta `/farewells enable`.
2. Usa `/farewells channel` para elegir un canal de texto. Filo necesita **Ver canal** y **Enviar mensajes** en él.
3. Usa `/farewells type` para elegir entre un mensaje normal y un embed. Para los embeds, concede a Filo también **Insertar enlaces**.

Este es el mensaje predeterminado, que está en inglés:

```discord-message
channel: despedidas
messages:
  - text: |
      Goodbye **Zed**! 😧
      We look forward to your return in **Night Owls**. 👋
```

## Escribe el mensaje {#message}

Ejecuta `/farewells message` y envía tu texto en el mismo canal antes de que pasen dos minutos. Puede tener entre 10 y 2048 caracteres.

```text
{{user.name}} se ha marchado de {{server.name}}. Ahora somos {{server.members}} miembros.
```

> [!TIP]
> En una despedida, escribe `{{user.name}}` o `{{user.tag}}`. La mención de alguien que ya se ha ido puede aparecer como un número en lugar de un nombre.

[Consulta todas las variables de los mensajes](message-variables.md)

## Comprueba o deshaz la configuración {#review}

Ejecuta `/farewells view` para revisar los ajustes, `/farewells disable` para pausar los mensajes y `/farewells reset` para borrar los ajustes.

> Las despedidas también aparecen cuando se expulsa o se banea a un miembro. Para saber por qué se ha ido alguien, [guarda las sanciones en tus registros](../moderation/audit-logging.md#events).

[Despedidas en la wiki de Filo](https://wiki.filobot.xyz/es/modules/farewells)
