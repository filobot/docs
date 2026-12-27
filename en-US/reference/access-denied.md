---
icon: ShieldAlert
---

# Blocked from the Filo website

Find out why Filo's website or API shows an "Access Denied" page and what you can do about it.

## Recognize a block {#recognize}

Filo uses [Cloudflare](https://www.cloudflare.com) to protect its website and API. If Cloudflare blocks you, you see a page titled **Access Denied** with a **403** error. The block covers every Filo domain, but it does not affect the bot in your Discord server.

## Why it happens {#causes}

| What is blocked | Why |
| --- | --- |
| Your IP address | It sent too many requests or took part in an attack. |
| An IP range | Many addresses in the same network misbehaved. |
| Your browser or app | It identifies itself with an unknown User-Agent. |
| Your internet provider or country | Many harmful requests come from there. You usually get a captcha instead of a block. |

If you share a network, such as a school, a VPN, or mobile data, someone else may have caused the block.

## What to try first {#try-first}

1. Wait an hour. Automatic blocks are temporary.
2. Turn off your VPN or proxy.
3. Disable extensions that change your User-Agent.
4. Try another network to find out whether the block follows your connection or your device.

## Requests to the API {#api}

A **429** error means that you are sending requests too quickly. There are two kinds of limits:

- **Individual limits** apply to one endpoint. If you exceed one, wait before you call it again.
- **The global limit** applies to all your requests. While it lasts, you cannot use any endpoint.

> [!WARN]
> If you exceed the global limit 5 times within an hour, your IP address is blocked for 1 hour. Stop sending requests when you receive a 429 error and wait before you retry.

## Appeal a permanent block {#appeal}

Temporary blocks end on their own and cannot be appealed. The team can make a block permanent when an address keeps causing problems. If yours is permanent, [send an appeal](https://filo.gg/appeal). Some blocks cannot be lifted because of their cause.

## The captcha {#captcha}

Filo uses [hCaptcha](https://www.hcaptcha.com) to tell people from automated requests. Its own [terms](https://www.hcaptcha.com/terms) and [privacy policy](https://www.hcaptcha.com/privacy) apply.

[Cloudflare in the Filo Wiki](https://wiki.filobot.xyz/en/topics/cloudflare)
