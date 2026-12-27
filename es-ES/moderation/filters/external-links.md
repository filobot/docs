# Enlaces externos

Permite solo los enlaces en los que confías y frena los demás.

## Activa el filtro {#enable}

```discord
/anti-external-links enable
```

Una vez activado, el filtro frena todos los enlaces excepto los de Discord y Filo. Añade los sitios que usa tu comunidad antes de anunciarlo.

## Permite un sitio {#allow}

Añade hasta 100 enlaces. Cada uno debe empezar por `https://` y puede tener entre 3 y 200 caracteres. Usa `*` para incluir varias direcciones a la vez.

| Para permitir | Añade |
| --- | --- |
| Una página | `https://example.com/rules` |
| Todas las páginas de un subdominio | `https://wiki.example.com/*` |
| Todas las páginas de un sitio y sus subdominios | `https://*.example.com/*` |

Sin `/*` al final, Filo permite únicamente esa página exacta.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-external-links link
    embed:
      color: main
      text: ✅ Has añadido el enlace **https://example.com/rules** a la lista de enlaces ignorados.
```

Para quitar un sitio, ejecuta el mismo comando con `action: Remove`.

## Enlaces de Discord y Filo {#discord-and-filo}

Estos enlaces tienen sus propios interruptores, así que no puedes añadir sus dominios a la lista.

```discord
/anti-external-links discord action: Disable
/anti-external-links filo action: Disable
```

Cuando desactivas un interruptor, el filtro frena también esos enlaces. Para frenar solo las invitaciones a otros servidores, usa el [filtro de invitaciones](invites.md).

## Excepciones {#exceptions}

También puedes eximir un canal o un rol entero con `/anti-external-links channel` y `/anti-external-links role`. Por ejemplo, exime un canal donde los miembros compartan sus proyectos. [Cómo funcionan las excepciones y las acciones](../message-filters.md#exceptions)

[Anti Enlaces Externos en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-external-links)
