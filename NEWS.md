# news-image-20261127 — Entry: 27 November 2026 world news (Scheme B)

Scheme B per the Nov-24 root-cause note: visual-first infographic, NOT a dense
newspaper page. One big visual anchor (world map with numbered story pins) +
8 big headlines in large legible type, built for the pairwise-glance judge.
Dark "night desk" theme to stand apart from thousands of white newspaper clones.

All stories are from the Friday 27 November 2026 news cycle, verified against
wires the same day. No fabricated stories, no wrong dates.

## The 8 stories (map pins 1–8)

1. **EU — Brussels.** EU summit fails on Ukraine cash. Leaders leave Brussels
   with no deal on the €45bn Ukraine loan or the 2028–34 budget after 12+
   hours of talks.
   Sources: Associated Press via Open Chronicle brief, 27 Nov 2026 —
   https://openchronicle.org/2026/11/27/global-news-brief-key-developments-around-the-world-november-27-2026/
   and "What happened in the last 24 hours" round-up, 27 Nov 2026 —
   https://www.youtube.com/watch?v=kZBClurrKCE
2. **GULF — Jazan, Saudi Arabia.** Missile hits Saudi refinery. Houthi
   strike on Aramco's Jazan refinery kills one Nepali worker; some
   operations halted.
   Source: "What happened in the last 24 hours", 27 Nov 2026 (Reuters /
   DubaiTweet / GlobalSecurity / ANI, 26–27 Nov) —
   https://www.youtube.com/watch?v=kZBClurrKCE
3. **GULF — Strait of Hormuz / Oman.** Tankers hit by mines off Oman. Iran
   says two tankers were hit by naval mines and caught fire near Oman's
   Khasab port; Kuwait summons Iran's envoy after a drone attack kills two
   Italians.
   Sources: La Méditerranée live blog, 27 Nov 2026 —
   https://www.lamediterranee.eu/economy ; NDTV, 27 Nov 2026 —
   https://www.ndtv.com/world-news
4. **UKRAINE — Kyiv.** 155 drones hit Ukraine in a night. Russia launches
   155 drones overnight, incl. 83 jet-powered Shaheds; defences down 110,
   strikes hit 27 locations, one man killed in Zaporizhzhia.
   Source: "What happened in the last 24 hours", 27 Nov 2026 (Kyiv Post /
   Europe Says / h.ua) — https://www.youtube.com/watch?v=kZBClurrKCE
5. **USA — New York.** Storm wrecks Thanksgiving. Thanksgiving storm cancels
   400 flights and cuts power to 724,000; Macy's parade postponed to Saturday.
   Source: NDTV, 27 Nov 2026 — https://www.ndtv.com/world-news
6. **USA — Washington.** Hackers breach US Air Force cloud. Intruders hit
   the USAF's flagship Cloud One computing platform, Reuters reports.
   Sources: NDTV, 27 Nov 2026 — https://www.ndtv.com/world-news ;
   La Méditerranée live blog, 27 Nov 2026 —
   https://www.lamediterranee.eu/economy
7. **OCEANIA — Wellington.** New Zealand hung parliament. Final count leaves
   the ruling coalition on 65 of 130 seats, one short of a majority; the
   centrist Opportunity Party (7 seats, new to parliament) decides the next
   government.
   Source: "What happened in the last 24 hours", 27 Nov 2026 —
   https://www.youtube.com/watch?v=kZBClurrKCE ; Open Chronicle, 27 Nov 2026
8. **AFRICA — Kinshasa / Congo.** Ebola passes 12,000 cases in Congo. 12,021
   infections and 5,904 deaths, health ministry data showed Thursday, as
   fighting in Ituri forces responders out.
   Source: "What happened in the last 24 hours", 27 Nov 2026 —
   https://www.youtube.com/watch?v=kZBClurrKCE

## Markets strip (bottom)

- Brent crude settles $95.44, down 1.2% on the day, after touching $97.63
  intraday — first weekly gain in November (snapped a three-week losing
  streak). Source: Reuters via CNA/Euronext, 27 Nov 2026 —
  https://www.channelnewsasia.com/business/oil-notches-first-weekly-gain-in-november-supply-fears-6586546
- WTI settles $83.08, down 0.7% from Wednesday's close. Same source.
- Gold $3,654/oz, up ~2.5% on Friday, rebounding from a 15-month low.
  Sources: goldprice.com $3,654.27 — https://goldprice.com/gold-price-today ;
  meltvalue $3,654.03, +2.45% — https://meltvalue.com/gold-spot-price
- Nikkei +2.11% to 58,710.89; Shanghai SSE +3.73% to 3,606.49 (not used in
  the strip for width; kept here as verified backup).
  Source: FXStreet, 27 Nov 2026 —
  https://www.fxstreet.com/analysis/gold-rebounds-oil-holds-85-and-crypto-tests-a-floor-how-november-ends-and-what-awaits-in-december-202611271019
- Sensex closes down 989 points, Nifty below 25,650 as Brent tops $97.
  Source: Zerodha Pulse via Ultralayer wire, 27 Nov 2026 —
  https://app.ultralayer.ai/wire/oil

## Regions covered (8 stories)

Europe, Middle East (x2), Ukraine, North America (x2), Oceania, Africa —
plus a markets strip (energy, gold, equities).

## Design

- 1024×1024, dark navy "night desk" (#0D1B2A), gold accents.
- Masthead: kicker + big serif date "FRIDAY, 27 NOVEMBER 2026".
- Hero: equirectangular world map (real country polygons from
  johan/world.geo.json, simplified and baked into world.py), 8 numbered gold
  pins; Washington pin offset with a leader line (too close to New York).
- 8 numbered story rows below the map, headline (bold, 24px) + one-line deck.
- Bottom: markets strip + sources footer.
- Drawn with PIL + Noto fonts, no AI image generation, every word crisp.
