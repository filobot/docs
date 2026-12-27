# Canales de noticias

Recibe los anuncios de Filo, el estado del servicio, juegos gratis y otras noticias en un canal de tu servidor.

## Sigue una fuente {#follow}

Tanto tú como Filo necesitáis **Gestionar webhooks** en un canal de texto. Después, elige la fuente y el canal. Si no indicas el canal, Filo usa aquel donde ejecutas el comando.

```discord
/news follow news: Free Games channel: #juegos-gratis
```

Filo pone la solicitud en cola y añade el canal al momento. A partir de ahí, Discord publica en él cada novedad mediante su función **Seguir**. Un canal admite hasta 10 webhooks, así que borra alguno que ya no uses si Filo te avisa de que hay demasiados.

## Fuentes {#sources}

| Fuente | Qué publica |
| --- | --- |
| Filo's Announcements | Cambios en el servicio, eventos especiales y otros mensajes importantes |
| Filo's Status Reports | Caídas del servicio y mantenimientos programados |
| Filo's Developer Updates | Cambios recientes en Filo y sus servicios |
| Free Games | Juegos gratuitos por tiempo limitado |
| MyAnimeList Feed | Noticias de anime y manga |
| Discord datamining | Cambios encontrados en las aplicaciones de Discord |

Ejecuta `/news info` para leer sobre una fuente antes de seguirla.

## Deja de seguir una fuente {#stop}

En Discord, abre los ajustes del canal y selecciona **Integraciones → Canales seguidos**. Elige la fuente y deja de seguirla.

> También puedes consultar el estado actual de Filo en [status.filo.gg](https://status.filo.gg).
