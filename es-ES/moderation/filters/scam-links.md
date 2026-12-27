# Enlaces de estafa

Frena los enlaces a sitios de phishing y estafas antes de que alguien de tu servidor los abra.

## Activa el filtro {#enable}

```discord
/anti-scam-links enable
```

Filo compara cada enlace con una lista de dominios de estafa conocidos. La lista se actualiza sola, así que no tienes que añadir nada.

```discord-message
channel: general
messages:
  - author: Zed
    text: "Nitro gratis para todo el mundo, consigue el tuyo aquí: free-nitro.example"
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) ha sido advertido del gremio.
      fields:
        - name: ID del caso
          value: "#12"
        - name: Razón
          value: El mensaje que has enviado contiene un enlace estafador.
```

## Elige una acción más fuerte {#action}

Las cuentas que publican enlaces de estafa suelen ser robadas. **Softban** expulsa la cuenta y borra sus mensajes recientes, y su dueño puede volver a entrar cuando la recupere.

```discord
/anti-scam-links action action: Softban
```

## Excepciones {#exceptions}

Usa `/anti-scam-links channel` y `/anti-scam-links role` para eximir un canal o un rol. Un canal privado donde tu equipo revise las estafas es un buen candidato. [Cómo funcionan las excepciones](../message-filters.md#exceptions)

> [!IMPORTANT]
> Ninguna lista contiene todas las estafas. Recuerda a tus miembros que comprueben un enlace antes de iniciar sesión y [activa los reportes](../reports.md) para que puedan avisarte de las nuevas.

[Anti Enlaces Estafadores en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-scam-links)
