# Sanciones y casos

Advierte, silencia, expulsa o banea a un miembro y consulta lo que ocurrió antes.

## Elige una sanción {#choose}

| Comando | Función | Cuándo termina |
| --- | --- | --- |
| `/warn` | Registra una advertencia. | Cuando alguien la retira |
| `/timeout` | Usa el aislamiento de Discord: el miembro puede leer, pero no participar. | Tras un máximo de 28 días |
| `/tempmute` | Da el rol de silenciados durante un tiempo. | Tras un máximo de 31 días |
| `/mute` | Da el rol de silenciados. | Cuando alguien lo retira |
| `/kick` | Expulsa al miembro, que puede volver a entrar. | Al momento |
| `/softban` | Expulsa al miembro y borra sus mensajes recientes. Puede volver a entrar. | Al momento |
| `/tempban` | Banea al usuario durante un tiempo. | Tras un máximo de 31 días |
| `/ban` | Banea al usuario, aunque no esté en el servidor. | Cuando alguien lo retira |

`/mute` y `/tempmute` necesitan un [rol de silenciados](muted-role.md). El aislamiento no lo necesita. En sus mensajes en español, Filo llama «prohibido» a un usuario baneado.

## Sanciona a un miembro {#sanction}

Escribe la razón y, si la sanción es temporal, el tiempo. Escríbelo con un número y una letra, como `30m`, `12h` o `7d`.

```discord
/tempmute user: @Zed time: 1h reason: Spam en #general
```

Filo confirma la sanción y le asigna un número de caso.

```discord-message
channel: staff
messages:
  - by: User
    command: /warn
    embed:
      color: warn
      text: ✅ Has advertido a **[Zed](#)** (123456789012345678) correctamente.
      fields:
        - name: ID del caso
          value: "#15"
        - name: Razón
          value: Publicidad en general
```

El miembro recibe también un mensaje directo. Añade `silent: Yes` para omitirlo. [Avisos por mensaje directo](dm-notifications.md)

También puedes abrir el menú de un miembro o de un mensaje y elegir **Aplicaciones**. Las acciones de Filo que aparecen ahí cubren las mismas sanciones.

## Borra los mensajes recientes {#message-history}

`/ban`, `/tempban` y `/softban` admiten `message-history` para elegir qué parte del historial del usuario borra Discord. Si no lo indicas, se borran los últimos 7 días.

## Retira una sanción {#remove}

| Para retirar | Usa |
| --- | --- |
| Una advertencia | `/unwarn`, con `case` para elegir cuál |
| Un silencio | `/unmute` |
| Un aislamiento | `/untimeout` |
| Un baneo | `/unban` |

Filo retira las sanciones temporales cuando se cumple su tiempo. Si alguien aplicó el silencio, el aislamiento o el baneo sin Filo, no hay ningún caso que cerrar. Añade `force: Yes` para retirarlo igualmente.

## Consulta el historial de un miembro {#history}

Ejecuta `/history` para ver todas las sanciones de un usuario. Usa un número de caso para leer o corregir una de ellas:

```discord
/case info case: 15
/case set case: 15 reason: Publicidad de otro servidor en #general
```

Con **Gestionar roles** o el permiso **MANAGE_CASES** de Filo puedes corregir cualquier caso. Con **EDIT_CASES** puedes corregir los casos que hayas creado tú. Una razón puede tener hasta 512 caracteres.

## ¿Quién puede sancionar a quién? {#who}

Cada comando necesita un permiso de Discord o su equivalente entre los [permisos de Filo](../reference/filo-permissions.md).

| Comandos | Permiso de Discord |
| --- | --- |
| `/warn`, `/mute`, `/tempmute`, `/case` y `/history` | **Gestionar roles** |
| `/timeout` | **Aislar temporalmente a miembros** |
| `/kick` | **Expulsar miembros** |
| `/ban`, `/tempban` y `/softban` | **Banear miembros** |

No puedes sancionarte a ti, a un bot, al propietario del servidor ni a un miembro con **Administrador**, **Gestionar servidor** o **EVADE_SANCTIONS**. El rol más alto del miembro debe estar por debajo del tuyo y del de Filo.

> [!TIP]
> Deja que Filo aumente la sanción por ti. Con la [automoderación](auto-moderation.md), varias advertencias pueden convertirse en un silencio o en un baneo.
