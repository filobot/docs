# Texto repetido

Frena los mensajes que llenan el chat con las mismas palabras una y otra vez.

## Activa el filtro {#enable}

```discord
/anti-repeated-text enable
```

Filo revisa los mensajes de más de 7 palabras y actúa cuando la repetición supera el 85 % del texto. No necesitas establecer ningún límite.

```discord-message
channel: general
messages:
  - author: Zed
    text: compra ya compra ya compra ya compra ya compra ya compra ya compra ya compra ya
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) ha sido advertido del gremio.
      fields:
        - name: ID del caso
          value: "#14"
        - name: Razón
          value: El mensaje que has enviado contiene texto repetido.
```

Este filtro lee los mensajes de uno en uno. Si alguien envía el mismo mensaje varias veces, usa el [filtro de spam](spam.md).

## Excepciones {#exceptions}

Usa `/anti-repeated-text channel` y `/anti-repeated-text role` para eximir un canal o un rol, como un canal de juegos donde se repitan palabras. [Cómo funcionan las excepciones y las acciones](../message-filters.md#exceptions)

[Anti Texto Repetido en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-repeated-text)
