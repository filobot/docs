# Bloqueo en la web de Filo

Descubre por qué la web o la API de Filo muestran una página de «Access Denied» y qué puedes hacer.

## Reconoce un bloqueo {#recognize}

Filo usa [Cloudflare](https://www.cloudflare.com) para proteger su web y su API. Si Cloudflare te bloquea, verás una página titulada **Access Denied** (acceso denegado) con un error **403**. El bloqueo cubre todos los dominios de Filo, pero no afecta al bot en tu servidor de Discord.

## Por qué ocurre {#causes}

| Qué está bloqueado | Por qué |
| --- | --- |
| Tu dirección IP | Ha enviado demasiadas solicitudes o ha participado en un ataque. |
| Un rango de IP | Muchas direcciones de la misma red se han comportado mal. |
| Tu navegador o aplicación | Se identifica con un User-Agent desconocido. |
| Tu proveedor de internet o tu país | Desde allí llegan muchas solicitudes dañinas. Lo normal es que veas un captcha en lugar de un bloqueo. |

Si compartes la red, como en un centro de estudios, una VPN o los datos móviles, puede que el bloqueo lo haya causado otra persona.

## Qué probar primero {#try-first}

1. Espera una hora. Los bloqueos automáticos son temporales.
2. Desactiva tu VPN o proxy.
3. Desactiva las extensiones que cambien tu User-Agent.
4. Prueba con otra red para saber si el bloqueo depende de tu conexión o de tu dispositivo.

## Solicitudes a la API {#api}

Un error **429** significa que envías solicitudes demasiado rápido. Hay dos tipos de límite:

- **Los límites individuales** se aplican a un solo endpoint. Si superas uno, espera antes de volver a llamarlo.
- **El límite global** se aplica a todas tus solicitudes. Mientras dura, no puedes usar ningún endpoint.

> [!WARN]
> Si superas el límite global 5 veces en una hora, tu dirección IP queda bloqueada durante 1 hora. Deja de enviar solicitudes cuando recibas un error 429 y espera antes de reintentarlo.

## Apela un bloqueo permanente {#appeal}

Los bloqueos temporales terminan solos y no se pueden apelar. El equipo puede hacer permanente un bloqueo cuando una dirección sigue causando problemas. Si el tuyo es permanente, [envía una apelación](https://filo.gg/appeal). Algunos bloqueos no se pueden levantar por el motivo que los causó.

## El captcha {#captcha}

Filo usa [hCaptcha](https://www.hcaptcha.com) para distinguir a las personas de las solicitudes automáticas. Se aplican sus propios [términos](https://www.hcaptcha.com/terms) y su [política de privacidad](https://www.hcaptcha.com/privacy).

[Cloudflare en la wiki de Filo](https://wiki.filobot.xyz/es/topics/cloudflare)
