---
icon: Newspaper
---

# News channels

Receive Filo announcements, service status, free games, and other news in a channel of your server.

## Follow a source {#follow}

You and Filo both need **Manage Webhooks** in a text channel. Then choose the source and the channel. If you leave the channel out, Filo uses the one where you run the command.

```discord
/news follow news: Free Games channel: #free-games
```

Filo queues the request and adds the channel in a moment. Discord then publishes each new post there through its **Follow** feature. A channel can hold up to 10 webhooks, so delete one you no longer use if Filo says there are too many.

## Sources {#sources}

| Source | What it publishes |
| --- | --- |
| Filo's Announcements | Changes in the service, special events, and other important messages |
| Filo's Status Reports | Outages and scheduled maintenance |
| Filo's Developer Updates | Recent changes in Filo and its services |
| Free Games | Games that are free for a limited time |
| MyAnimeList Feed | Anime and manga news |
| Discord datamining | Changes found in Discord's apps |

Run `/news info` to read about a source before you follow it.

## Stop following {#stop}

In Discord, open the channel settings and select **Integrations → Channels Followed**. Choose the source and unfollow it.

> You can also check Filo's current status at [status.filo.gg](https://status.filo.gg).
