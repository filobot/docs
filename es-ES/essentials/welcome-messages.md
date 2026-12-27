# Mensajes de bienvenida

Saluda a cada nuevo miembro en el canal que elijas. También puedes darle un rol al entrar.

## Configura el canal de bienvenida {#channel}

1. Ejecuta `/welcomes enable` y selecciona **Welcome message** (mensaje de bienvenida).
2. Usa `/welcomes channel` para elegir un canal de texto donde Filo pueda ver y enviar mensajes.
3. Usa `/welcomes type` para elegir entre un mensaje normal y uno enriquecido (embed). Para los embeds, concede a Filo **Insertar enlaces** en el canal de destino.

Desde ese momento, cada nuevo miembro recibe el mensaje predeterminado, que está en inglés:

```discord-message
channel: bienvenida
messages:
  - text: |
      Welcome <@Zed> to the server **Night Owls**! 😉
      Thanks to you we are **1284** total members! 🎉
```

## Escribe el mensaje {#message}

Ejecuta `/welcomes message`. Filo espera tu texto en el mismo canal durante dos minutos. El mensaje puede tener entre 10 y 2048 caracteres.

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes message
    embed:
      color: warning
      text: ⚠️ Esperando a que envíes un mensaje para establecerlo en el módulo **bienvenidas**.
  - author: User
    text: "¡Hola, {{@user}}! Te damos la bienvenida a {{server.name}}. Cuando quieras, preséntate."
```

Filo sustituye las palabras entre llaves dobles cuando alguien entra. Usa `{{@user}}` para mencionar al nuevo miembro y `{{server.name}}` para el nombre del servidor.

```text
¡Hola, {{@user}}! Te damos la bienvenida a {{server.name}}. Cuando quieras, preséntate.
```

[Consulta todas las variables de los mensajes](../community/message-variables.md)

## Asigna un rol de bienvenida {#role}

Vuelve a ejecutar `/welcomes enable`, selecciona **Welcome role** (rol de bienvenida) y elige el rol con `/welcomes role`. Concede a Filo **Gestionar roles** y coloca su rol por encima del de bienvenida. Elige un rol normal del servidor que gestione tu equipo.

Los bots no reciben el rol de bienvenida. Si tu servidor exige aceptar las reglas para participar, tampoco lo reciben los miembros que no las hayan aceptado al entrar.

## Comprueba o deshaz la configuración {#review}

| Comando | Función |
| --- | --- |
| `/welcomes view` | Muestra el estado, el destino, el formato, el mensaje y el rol. |
| `/welcomes disable` | Pausa el mensaje o el rol y conserva los ajustes. |
| `/welcomes reset` | Borra los ajustes del módulo cuando lo confirmas. |

Si entra un miembro y no ocurre nada, comprueba que el módulo está activado, que el canal sigue existiendo y que Filo puede escribir en él. [Comprueba los permisos del canal](permissions.md#channel-access)

[Mensajes de bienvenida en la wiki de Filo](https://wiki.filobot.xyz/es/modules/welcomes)
