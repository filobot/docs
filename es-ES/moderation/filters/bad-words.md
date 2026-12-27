# Malas palabras

Frena los mensajes que contengan palabras que no quieres en tu servidor.

## Activa el filtro {#enable}

```discord
/anti-bad-words enable
```

El filtro empieza con una lista corta de insultos en inglés. Ejecuta `/anti-bad-words view` para leerla. La lista puede incluir términos ofensivos, así que ejecuta el comando en un canal del equipo.

## Edita la lista {#words}

Añade o elimina palabras de 3 a 30 caracteres, hasta 100 en total. Las mayúsculas y las minúsculas cuentan igual.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-bad-words word
    embed:
      color: main
      text: ✅ Has añadido la palabra **spoiler** como mala palabra.
```

Para eliminar una palabra, ejecuta el mismo comando con `action: Remove`.

## Filtro normal o agresivo {#aggressive}

| Filtro | Qué detecta | Con la palabra `sol` |
| --- | --- | --- |
| Normal | La palabra completa | Frena `sol`, permite `solución` |
| Agresivo | La palabra en cualquier parte, incluso dentro de otra | Frena `sol` y `solución` |

```discord
/anti-bad-words aggressive-filter action: Enable
```

> [!WARN]
> El filtro agresivo puede frenar palabras inofensivas que contengan una de tu lista. Evita las palabras cortas si lo activas.

## Excepciones {#exceptions}

Usa `/anti-bad-words channel` y `/anti-bad-words role` para eximir un canal o un rol. [Cómo funcionan las excepciones y las acciones](../message-filters.md#exceptions)

[Anti Malas Palabras en la wiki de Filo](https://wiki.filobot.xyz/es/modules/anti-bad-words)
