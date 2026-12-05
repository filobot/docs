# Mensajes de bienvenida

Saluda a cada nuevo miembro en el canal que elijas. También puedes asignarle un rol al entrar.

## Configura el canal de bienvenida {#channel}

1. Ejecuta `/welcomes enable` y selecciona **Mensaje de bienvenida**.
2. Usa `/welcomes channel` para elegir un canal de texto donde Filo pueda ver y enviar mensajes.
3. Con `/welcomes type` elige texto normal o un mensaje enriquecido (embed). Para los embeds, concede a Filo el permiso **Insertar enlaces** en el canal de destino.

## Escribe el mensaje {#message}

Ejecuta `/welcomes message` y envía el texto en el mismo canal. Tienes dos minutos para responder. Usa `{{@user}}` para mencionar al nuevo miembro y `{{server.name}}` para incluir el nombre del servidor.

```text
¡Hola, {{@user}}! Te damos la bienvenida a {{server.name}}. Cuando quieras, pásate a saludar.
```

Ejecuta `/welcomes view` para revisar el canal, el formato y el mensaje guardado.

## Asigna un rol de bienvenida {#role}

Vuelve a ejecutar `/welcomes enable`, selecciona **Rol de bienvenida** y elige el rol con `/welcomes role`. Concede a Filo el permiso **Gestionar roles** y coloca su rol por encima del que va a asignar. Elige un rol normal del servidor que gestione tu equipo.

[Bienvenidas en la wiki de Filo](https://wiki.filobot.xyz/es/modules/welcomes)
