# Registro de auditoría

Envía los eventos del servidor que elijas a un canal de texto donde tu equipo de moderación pueda seguir los cambios.

## Activa el registro {#enable}

Crea un canal para el registro y concede allí a Filo el permiso **Gestionar webhooks**. El bot envía las entradas mediante un webhook. Reserva otros canales para los reportes de miembros y mensajes.

```discord
/logging enable
```

## Elige los eventos y su destino {#events}

1. Ejecuta `/logging events`, elige **Activar** y selecciona una categoría. Puedes registrar un evento concreto, como la actualización de un canal.
2. Ejecuta `/logging channel`, elige el canal de texto de destino y selecciona qué eventos deben llegar allí.
3. Consulta `/logging view` para revisar el estado y el destino de cada evento que hayas activado.

## Comprueba la entrega {#delivery}

Si has activado las actualizaciones de canales, cambia el nombre de un canal de pruebas y busca la entrada en el registro. Si falta, comprueba que el evento está activo, que tiene un destino asignado y que el webhook de Filo sigue en ese canal.

[Registros en la wiki de Filo](https://wiki.filobot.xyz/es/modules/logging)
