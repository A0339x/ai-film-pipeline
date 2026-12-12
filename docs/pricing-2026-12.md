# Higgsfield prices, December 2026

What a Happy Wan video costs on Higgsfield, and what the plans cost. Every number has a source and the date it was read. Anything that could not be confirmed says "unconfirmed".

Plans and prices change often. The Generate button in Higgsfield shows the exact credit cost before you start, and it is the final word. Prices below are US dollars for customers in the United States.

Higgsfield sponsors many of Joey's videos, and he says so in them. This page uses Higgsfield's own pages for prices and Joey's video for his stated rates.

## Plans

Source: [higgsfield.ai/pricing.md](https://higgsfield.ai/pricing.md), the markdown version of the pricing page, which it marks "Last updated: 2026-12-12". Read on 2026-12-12. Dollars per credit is the monthly price divided by the credits per month (computed here, rounded to a tenth of a cent where it matters).

| Plan | Credits per month | $ per month, monthly billing | $ per credit, monthly | $ per month, annual billing | $ per credit, annual | Happy Wan available? |
|---|---|---|---|---|---|---|
| Free | 0 | $0 | n/a | $0 | n/a | Conflicting sources (see below) |
| Starter | 270 | $19 | $0.070 | $19 (billed $228 a year) | $0.070 | Free generations listed (2 monthly billing, 4 annual); credit-paid use on Starter is unconfirmed |
| Plus | 1,200 | $59 | $0.049 | $35 (billed $420 a year) | $0.029 | Yes ("All models & features"; free generations 2 monthly, 4 annual) |
| Ultra | 3,000 | $129 ($89 for the first month) | $0.043 | $59 (billed $708 a year) | $0.020 | Yes ("All models & features") |
| Ultra | 6,000 | $250 ($160 for the first month) | $0.042 | $110 (billed $1,320 a year) | $0.018 | Yes |
| Ultra | 9,000 | $375 ($229 for the first month) | $0.042 | $150 (billed $1,800 a year) | $0.017 | Yes |
| Team (2 to 9 seats) | 1,000 per seat | $60 per seat (list $79) | $0.060 | $45 per seat (billed $539.98 a year per seat) | $0.045 | "Access to all features & models"; Happy Wan not named, so unconfirmed by name |
| Scale (5 to 15 seats) | 2,500 per seat | $119.99 per seat (list $215) | $0.048 | $80 per seat (billed $960.02 a year per seat) | $0.032 | "Access to all features & models"; Happy Wan not named, so unconfirmed by name |
| Enterprise | custom | custom | n/a | custom | n/a | Unconfirmed |

Notes on the plans:

- Subscription credits do not roll over. They expire at the end of each credit cycle (same page, FAQ "How do credits work?").
- Higgsfield's own Happy Wan guides convert credits to dollars at the Plus monthly rate, $59 for 1,200 credits, about $0.049 a credit. This page uses the same rate where it gives a dollar figure.
- Happy Wan on the Free plan: the Higgsfield page [higgsfield.ai/happy-wan](https://higgsfield.ai/happy-wan) (read 2026-12-12) says "HappyWan is available on the Free plan, and every new Higgsfield account gets 2 free HappyWan generations." The Higgsfield blog [Best Platforms to Use HappyWan in 2026](https://higgsfield.ai/blog/best-platforms-happy-wan) (read 2026-12-12) says "HappyWan is available on Plus and above." The pricing page lists the Free plan as "Access to selected models only" and gives it no Happy Wan free generations. These do not agree, so treat Free-plan access as unconfirmed.

## Happy Wan, credits per second

Source: [Meet HappyWan on Higgsfield](https://higgsfield.ai/blog/happy-wan-on-higgsfield) and [HappyWan Prompt Guide](https://higgsfield.ai/blog/happy-wan-prompt-guide), both on higgsfield.ai, read 2026-12-12. Higgsfield says "Prices checked on December 7, 2026, for a 16:9 clip with audio on and no references."

| Resolution | Credits per second | 5 seconds | 45 seconds | Dollars at $0.049 a credit (Higgsfield's own conversion) |
|---|---|---|---|---|
| 480p | 1.75 | 8.75 | 78.75 | $0.43 for 5 s; $3.87 for 45 s |
| 720p | 3.5 | 17.5 | 157.5 | $0.86 for 5 s; $7.74 for 45 s |
| 1080p | 6.75 | 33.75 | 303.75 | $1.66 for 5 s; $14.93 for 45 s |

- Clips run 2 to 45 seconds, in whole seconds.
- References change the price. Higgsfield's example: with seven 5-second video references, a 5-second 1080p clip showed 66.25 credits instead of 33.75. Extend costs more than a plain clip of the same length, because the source video adds to the cost. Settings with audio off or other aspect ratios are not priced on these pages, so they are unconfirmed.
- Happy Wan Prime is a separate, faster model on Higgsfield. The Prompt Guide gives it 2.25 to 9.25 credits a second. A 5-second 720p clip is 23.75 credits on Prime against 17.5 on Happy Wan. This repo does not use Prime.
- Joey's rate in his video of 2026-12-10: Happy Wan "is 6.75" credits at 1080p, and "a full 45 second scene is about 300 credits". That matches Higgsfield's 303.75.
- API, not the web app: the Higgsfield API bills in US dollars at $0.05 a second at 480p, $0.10 at 720p and $0.20 at 1080p ([Best Platforms to Use HappyWan in 2026](https://higgsfield.ai/blog/best-platforms-happy-wan), read 2026-12-12). A 45-second 1080p clip is $9.00 by API. Other platforms exist; this repo documents Higgsfield only.

## Other models, for comparison

| Item | Credits | Source and date read |
|---|---|---|
| Seedance 2.5, 1080p | 16 a second (160 credits for 10 s) | [Seedance 2.5 on Higgsfield](https://higgsfield.ai/blog/seedance-2-5-on-higgsfield-2026), read 2026-12-12. Joey says "SeaArt at 1080p is 16 credits" (the auto captions garble "Seedance"), video of 2026-12-10. |
| Seedance 2.5, 720p | 7 a second (70 credits for 10 s) | Same Higgsfield page, read 2026-12-12. Its dollar figures use an older $49-for-1,000-credits rate, so use the credits, not those dollars. |
| Seedance 2.5, 480p draft | 3 a second (30 credits for 10 s) | Same Higgsfield page, read 2026-12-12. |
| MAGI-2, 1080p (its only resolution) | 2.5 a second (75 credits for 30 s) | [Best Ways to Access MAGI-2 in 2026](https://higgsfield.ai/blog/best-ways-to-access-magi-2), read 2026-12-12. Matches Joey's figure of 2.5 (his hub page, 2026-11-26). |
| FPS Boost | Not published as a rate. One example: 58 credits for a 15-second 720p clip (about 3.9 a second, our division) | [How to Edit Videos with AI](https://higgsfield.ai/blog/how-to-edit-videos-with-ai), read 2026-12-12. Its dollar figures use the older $49-for-1,000-credits rate, and the page does not say the target frame rate. Treat as an example only; the real cost shows in the app. The same blog says FPS Boost goes up to 120 FPS. |
| Joey, FPS Boost | He gives no price. He says: "There's an FPS boost on Higgsfield if you need it smoother and I'd recommend testing it for yourself," or use frame interpolation in Topaz, which he leaves at about 20%. | Video of 2026-12-10, 12:44 to 13:31. |

## What a few shots cost (our arithmetic from the rates above)

| Shot | Credits | At Plus monthly ($0.049) | At Plus annual ($0.029) |
|---|---|---|---|
| Happy Wan, 45 s, 1080p | 303.75 | about $14.93 | about $8.86 |
| Happy Wan, 10 s, 720p test | 35 | about $1.72 | about $1.02 |
| Seedance 2.5, 30 s, 1080p | 480 | about $23.60 | about $14.00 |
| MAGI-2, 30 s, 1080p | 75 | about $3.69 | about $2.19 |

Joey's own comparison, from the cost chapter of his video: "a full 45 second scene is about 300 credits and 30 seconds of SeaArt [Seedance] is about 480. More video, less credits. But don't think of it this way just because it's cheaper." If the scenes do not need big effects, he says to stay with Seedance 2.5 or MAGI-2.

## Not found

- The cost of Joey's cold open: he does not say. He says only that it is 45 seconds.
- The price of the Happy Wan "free generations" beyond the counts on the pricing page.
- The FPS Boost rate per second at each resolution.
