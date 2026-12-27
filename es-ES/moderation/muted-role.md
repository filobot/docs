# Rol de silenciados

Crea el rol que `/mute`, `/tempmute` y los filtros de mensajes dan a los miembros que no deben escribir durante un tiempo.

## Deja que Filo cree el rol {#create}

Concede a Filo **Gestionar roles** y **Gestionar canales** y ejecuta este comando sin opciones:

```discord
/core roles muted
```

Filo crea un rol llamado **Muted** y deniega la escritura en cada canal, a un ritmo aproximado de un canal por segundo. En un servidor con muchos canales, espera unos minutos antes de usarlo.

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles muted
    embed:
      color: main
      text: ✅ Has establecido el rol **Silenciado** correctamente.
```

## Usa tu propio rol {#existing}

Si ya tienes un rol para esto, elígelo. Filo deja sus permisos en los canales tal como están.

```discord
/core roles muted role: @Silenciado
```

Coloca el rol por debajo del rol más alto de Filo para que pueda asignarlo.

## Compruébalo {#check}

1. Da el rol a una cuenta de pruebas que no tenga otros roles.
2. Intenta escribir en un canal público, en un hilo y en un canal de voz.
3. Si la cuenta puede escribir, comprueba que ningún otro rol lo permita en ese canal.

Filo también aplica el rol de silenciados a los canales de texto, anuncios, voz y escenario que crees más adelante. Necesita **Ver canal**, **Gestionar roles** y **Gestionar canales** en ellos.

> [!WARN]
> Filo no añade el rol a los foros que crees más adelante. Deniega tú **Enviar mensajes en publicaciones** y **Crear publicaciones** al rol de silenciados.

## ¿Rol de silenciados o aislamiento? {#timeout}

Un [aislamiento](sanctions.md#choose) no necesita ningún rol y dura hasta 28 días. Usa el rol de silenciados para un silencio sin fecha de fin o para permitir que los miembros silenciados escriban en un canal concreto, como uno de apelaciones.

> Un miembro que se va y vuelve pierde el rol. [Activa la evasión de silencios](mute-evasion.md) para actuar cuando ocurra.

[Rol de silenciados en la wiki de Filo](https://wiki.filobot.xyz/es/modules/guild/muted)
