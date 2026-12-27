# Menciones masivas

Frena los mensajes que mencionan a muchas personas a la vez.

## Activa el filtro {#enable}

```discord
/anti-mass-mentions enable
```

## Establece el límite {#limit}

De forma predeterminada, un mensaje puede mencionar hasta a 3 personas. El filtro actúa con la cuarta. Elige un límite entre 2 y 60.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-mass-mentions threshold
    embed:
      color: main
      text: ✅ Has establecido **5** menciones permitidas.
```

Filo cuenta a cada persona una sola vez, aunque el mensaje la mencione varias. No cuenta a los bots ni las menciones que alguien se hace a sí mismo.

> Este filtro cuenta personas, no roles. Para frenar `@everyone` y las menciones a roles, quita a tus miembros el permiso **Mencionar @everyone, @here y todos los roles** en los ajustes de roles de Discord.

## Excepciones {#exceptions}

Usa `/anti-mass-mentions channel` y `/anti-mass-mentions role` para eximir un canal o un rol, como un canal de eventos donde se mencione a todos los participantes. [Cómo funcionan las excepciones y las acciones](../message-filters.md#exceptions)

[Anti Menciones Masivas en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-mass-mentions)
