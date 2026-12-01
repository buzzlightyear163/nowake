Kategori: Checker / trader-verktyg (desk för stora bags)
Tagline: Sell the bag. Skip the candle.
Plattform: Montra (Elysium)
CA: fylls i vid launch   Domän: ingen än (nowake-xi.vercel.app)   X: ingen än
Stil: montrakit · frame · arctic · serif · window (+ vattenlinje)
Montra: tier 2 % · creator-wallet · anti-snipe 1 min

## Vad som är riktigt / larp
Riktigt (gratis data från Montras API, inga nycklar):
- Candle-kalkylatorn: klistra in en Elysium-wallet, innehaven hämtas och varje bag räknas mot poolens aktuella läge (pris, likviditet, avgift). Visar candle i procent och hur mycket HYPE poolen skulle betala, mot 0,0 % genom NOWAKE. Kontrollerad mot ett riktigt sälj på Montra.
- Red-candle-tejpen: de största enskilda säljen på Montra, live via SSE, med hur mycket priset föll.
- Bag board: de största holders i trendande coins, rankade efter hur stor candle deras bag skulle ge. Klick på en rad kör walleten i kalkylatorn.
Larp (märkt Planned / Example):
- Själva desken: listning med lägsta pris och fönster (15/30/60 min), dolda bud i HYPE (commit-reveal), ett gemensamt clearing-pris, escrow-kontrakt på Elysium, wallet till wallet.
- Exempel-listningen med simulerade bud ($ELSIE).
- Escrow-kontraktet och granskningen av det (betalas med creator-avgiften).

## Fyll i vid launch   (CONFIG överst i index.html: ca, x)
ca: $NOWAKE CA i gemener. x: https://x.com/<handle>. Byt nowake-xi.vercel.app i og:image när domänen finns.

## Kolla efter deploy  (lampan, Montra-flödet, typsnitt, og-bild på X)
Lampan säger Preview före launch och Live efter. Kalkylatorn ska visa riktiga exempel från trendande coins (lampan i fönstret: Live pools), tejpen och bag board ska fyllas live. Klistra in en wallet och kolla att bagarna räknas. og-bilden ska synas när länken klistras in på X.
