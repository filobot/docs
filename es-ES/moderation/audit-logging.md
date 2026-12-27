# Registro de auditoría

Envía los eventos del servidor que elijas a un canal de texto donde tu equipo de moderación pueda seguir los cambios.

## Activa el registro {#enable}

Crea un canal de texto para el registro y concede allí a Filo **Gestionar webhooks**. Filo usa un webhook para entregar las entradas. Reserva otro canal para los reportes de miembros y mensajes.

```discord
/logging enable
```

## Elige los eventos y su destino {#events}

1. Ejecuta `/logging events`, elige **Enable** (activar) y selecciona una categoría de eventos. Puedes registrar un evento concreto, como la actualización de un canal.
2. Ejecuta `/logging channel`, elige el canal de texto de destino y selecciona qué eventos deben llegar allí.
3. Usa `/logging view` para comprobar el estado y el destino de cada evento que hayas activado.

Cada menú espera tu respuesta durante 60 segundos.

```discord-message
channel: staff
messages:
  - by: User
    command: /logging events
    embed:
      color: main
      text: ✅ Has activado todos los eventos de **mensaje**.
  - by: User
    command: /logging channel
    embed:
      color: main
      text: ✅ Has establecido el canal **[#registro-mensajes](#)** para todos los eventos de **mensaje**.
```

## Elige qué registrar {#categories}

| Categoría | Eventos |
| --- | --- |
| Canal | Canales, hilos y escenarios creados, modificados o eliminados, e invitaciones creadas o eliminadas |
| Emoji | Emojis creados, modificados o eliminados |
| Miembro | Miembros que entran, cambian o salen |
| Mensaje | Mensajes editados, eliminados o purgados |
| Rol | Roles creados, modificados o eliminados |
| Sanción | Baneos, baneos retirados y casos creados, modificados o eliminados |

> [!TIP]
> En un servidor con mucha actividad, los eventos de mensajes llenan un canal enseguida. Envíalos a su propio canal para que tu equipo siga encontrando las sanciones y los cambios de roles.

## Comprueba la entrega {#delivery}

Si has activado las actualizaciones de canales, cambia el nombre de un canal de pruebas y busca la entrada en el registro. Si falta, comprueba que el evento está activado, que tiene un destino y que el webhook de Filo sigue en ese canal.

- Si alguien borra el webhook, Filo desactiva los eventos que lo usaban. Vuelve a elegir el canal con `/logging channel`.
- Un canal admite hasta 10 webhooks. Si está lleno, borra alguno que ya no uses o elige otro canal.

> [!IMPORTANT]
> Los registros pueden contener mensajes eliminados. Da acceso solo a quienes lo necesiten.

[Registros en la wiki de Filo](https://wiki.filobot.xyz/es/modules/logging)
