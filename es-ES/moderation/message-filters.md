# Filtros de mensajes

Elige qué mensajes debe frenar Filo, qué le ocurre a quien los envía y quién queda exento.

## Elige tus filtros {#filters}

Cada filtro es un módulo independiente con su propio comando.

| Filtro | Qué frena |
| --- | --- |
| [Enlaces de estafa](filters/scam-links.md) | Enlaces a sitios conocidos de phishing y estafas |
| [Enlaces externos](filters/external-links.md) | Enlaces a cualquier sitio que no esté en tu lista |
| [Invitaciones](filters/invites.md) | Invitaciones a otros servidores de Discord |
| [Malas palabras](filters/bad-words.md) | Palabras de una lista que controlas tú |
| [Menciones masivas](filters/mass-mentions.md) | Mensajes que mencionan a demasiadas personas |
| [Texto repetido](filters/repeated-text.md) | Mensajes que repiten las mismas palabras |
| [Spam](filters/spam.md) | Muchos mensajes en pocos segundos |

Filo revisa cada mensaje en el orden de esta tabla y se detiene en la primera coincidencia, así que un mismo mensaje nunca recibe dos sanciones. También vuelve a revisar un mensaje cuando alguien lo edita.

> [!TIP]
> Empieza por **Enlaces de estafa** y **Spam**. Apenas hay que configurarlos y rara vez afectan a una conversación normal.

## Activa un filtro {#enable}

Activa el módulo antes de cambiar sus ajustes. Todos los filtros siguen los mismos pasos, así que sustituye `anti-spam` por el comando de cada guía.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam enable
    embed:
      color: main
      text: |
        ✅ El módulo **anti spam** se ha activado correctamente.

        **CONSEJO**: Establece la acción ejecutando este comando: **/anti-spam action**.
  - by: User
    command: /anti-spam action
    embed:
      color: main
      text: ✅ Ha establecido la acción **silenciar temporalmente** para el módulo **anti spam**.
```

## Elige la acción {#action}

La acción predeterminada es **Delete message & warn** (eliminar el mensaje y advertir). Usa el subcomando `action` para elegir otra. Discord muestra los nombres de las acciones en inglés.

| Acción | Qué ocurre |
| --- | --- |
| Delete message | El mensaje desaparece y el miembro no recibe ninguna sanción. |
| Warn | El miembro recibe una advertencia y el mensaje se queda. |
| Delete message & warn | El mensaje desaparece y el miembro recibe una advertencia. |
| Mute | El miembro recibe el rol de silenciados hasta que alguien se lo quite. |
| Temporary mute | El miembro recibe el rol de silenciados durante el tiempo que indiques. |
| Kick | El miembro sale del servidor y puede volver a entrar. |
| Softban | El miembro sale del servidor y Discord borra sus mensajes recientes. Puede volver a entrar. |
| Temporary ban | El miembro no puede volver a entrar hasta que se cumpla el tiempo. |
| Ban | El miembro no puede volver a entrar hasta que alguien retire el baneo. |

Las acciones temporales necesitan un tiempo (`time`) de entre 1 minuto y 31 días.

```discord
/anti-spam action action: Temporary mute time: 1h
```

Todas las acciones a partir de **Mute** eliminan también el mensaje. Los tres tipos de baneo borran los mensajes del miembro de los últimos 7 días. Para cualquiera de los dos silencios, [configura antes el rol de silenciados](muted-role.md).

> Las advertencias de los filtros cuentan para tus [niveles de automoderación](auto-moderation.md). Puedes dejar que los filtros adviertan y reservar las decisiones más duras para los niveles.

## Exime canales y roles {#exceptions}

Añade hasta 100 canales y 100 roles que el filtro deba ignorar.

```discord
/anti-invites channel action: Add channel: #alianzas
/anti-invites role action: Add role: @Alianzas
```

Los filtros nunca actúan sobre estos miembros:

- El propietario del servidor y cualquiera que tenga **Administrador** o **Gestionar servidor**.
- Los miembros con el [permiso de Filo](../reference/filo-permissions.md) **EVADE_SANCTIONS**.
- Los miembros cuyo rol más alto esté a la misma altura que el de Filo o por encima.
- Los bots y los webhooks.

## Comprueba que funciona {#check}

En los canales que quieras proteger, Filo necesita **Ver canal**, **Enviar mensajes**, **Insertar enlaces**, **Usar emojis externos** y **Gestionar mensajes**. En los hilos necesita además **Gestionar hilos** y **Enviar mensajes en hilos**. Si falta alguno, el filtro no hace nada en ese canal y no muestra ningún error.

Haz la prueba con una cuenta que no tenga roles del equipo, porque las excepciones anteriores también te cubren a ti.

| Comando | Función |
| --- | --- |
| `/anti-spam view` | Muestra el estado, la acción y las excepciones. |
| `/anti-spam disable` | Pausa el filtro y conserva sus ajustes. |
| `/anti-spam reset` | Borra sus ajustes cuando lo confirmas. |

[Acciones en la wiki de Filo](https://wiki.filobot.xyz/es/modules/actions-list)
