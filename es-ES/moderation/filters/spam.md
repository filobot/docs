# Spam

Frena a los miembros que envían muchos mensajes en pocos segundos.

## Activa el filtro {#enable}

```discord
/anti-spam enable
```

El filtro actúa en dos situaciones:

- Alguien envía el **mismo mensaje** demasiadas veces en 5 segundos. El límite predeterminado es 4.
- Alguien envía **5 mensajes de cualquier tipo** en 5 segundos.

## Establece el límite de mensajes iguales {#duplicates}

Baja el límite a 2 o 3 si tus miembros rara vez repiten un mensaje.

```discord
/anti-spam duplicates threshold: 3 time: 5s
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam duplicates
    embed:
      color: main
      text: ✅ Has establecido que sólo **3** mensajes pueden ser enviados cada **5 segundos**.
```

> El comando admite hasta 60 mensajes y un tiempo de hasta 1 minuto. Filo compara los mensajes de los últimos 5 segundos y 5 mensajes cualesquiera ya activan el filtro, así que unos valores más altos no tienen efecto en la práctica.

> [!TIP]
> Un silencio temporal (**Temporary mute**) de unos minutos da tiempo a un miembro para calmarse sin sacarlo del servidor. [Elige la acción](../message-filters.md#action)

## Excepciones {#exceptions}

Usa `/anti-spam channel` y `/anti-spam role` para eximir un canal o un rol. Piensa en los canales de comandos de bots y en los de contar, donde se envían mensajes cortos muy seguidos. [Cómo funcionan las excepciones](../message-filters.md#exceptions)

[Anti Spam en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-spam)
