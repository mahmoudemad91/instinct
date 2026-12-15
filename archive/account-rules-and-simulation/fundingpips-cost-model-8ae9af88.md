# FundingPips 2-Step Standard: measured cost model (8 Dec 2026)

All costs are per standard lot, round turn (RT). bp = cost / notional x 10,000.
Notionals priced at 8 Dec 2026: EURUSD 1.0873, GBPUSD 1.2996, USDJPY 160.30,
gold $3,800/oz, silver $45.60/oz, US30 50,421, NDX100 26,454, SPX500 7,223,
WTI $81.10/bbl, BTC $47,200.

| Instrument | Notional/lot | Spread $ | Comm $ | RT $ | bp RT | bp/leg | Basis |
|---|---|---|---|---|---|---|---|
| EURUSD (tight hour) | 108,730 | 0.70 | 5.00 | 5.70 | 0.52 | 0.26 | measured, propspread 15m avg 02:42Z 8 Dec 2026 |
| EURUSD (weekly avg) | 108,730 | 2.80 | 5.00 | 7.80 | 0.72 | 0.36 | measured, propspread wk38 14-20 Sep 2026 |
| GBPUSD (tight hour) | 129,960 | 2.60 | 5.00 | 7.60 | 0.59 | 0.29 | measured, propspread 15m avg 8 Dec 2026 |
| GBPUSD (weekly avg) | 129,960 | 5.40 | 5.00 | 10.40 | 0.80 | 0.40 | measured, propspread wk38 |
| USDJPY | 100,000 | 0.62 | 5.00 | 5.62 | 0.56 | 0.28 | snapshot 0.1p, myfxbook 8 Dec 2026 |
| EURGBP (cross) | 116,960 | 5.98 | 5.00 | 10.98 | 0.94 | 0.47 | snapshot 0.5p, myfxbook 8 Dec 2026 |
| GBPJPY (cross) | 129,960 | 6.86 | 5.00 | 11.86 | 0.91 | 0.46 | snapshot 1.1p, myfxbook 8 Dec 2026 |
| XAUUSD (London) | 380,000 | 16.00 | 5.00 | 21.00 | 0.55 | 0.28 | measured, fundedtraderpro 30d London Q4 2026 |
| XAUUSD (weekly avg) | 380,000 | 22.20 | 5.00 | 27.20 | 0.72 | 0.36 | measured, propspread wk38 |
| XAUUSD (Asian live) | 380,000 | 28.10 | 5.00 | 33.10 | 0.87 | 0.44 | measured, propspread 15m 8 Dec 2026 |
| XAGUSD | 228,000 | ~140 | 5.00 | ~145 | ~6.4 | ~3.2 | UNCONFIRMED, no measured source |
| US30 | 50,421 | 1.40 | 0 | 1.40 | 0.28 | 0.14 | measured, two sources agree |
| NAS100 (live) | 26,454 | 1.00 | 0 | 1.00 | 0.38 | 0.19 | measured, propspread 15m 4 Dec 2026 |
| NAS100 (weekly avg) | 26,454 | 3.05 | 0 | 3.05 | 1.15 | 0.58 | measured, propspread wk38 |
| SPX500 | 7,223 | ~0.6 | 0 | ~0.6 | ~0.83 | ~0.42 | UNCONFIRMED estimate |
| WTI | 8,110 | 8.00 | 0 | 8.00 | 9.86 | 4.93 | FXEmpire review updated Nov 2025 (stale) |
| BTCUSD | 47,200 | ~9-19 | 18.88-37.76 | ~28-47 | ~6-10 | ~3-5 | UNCONFIRMED; commission 0.04% per charge |

## Recommended model to re-run with (bp per leg, round trip = 2x)

| Class | bp/leg | Notes |
|---|---|---|
| FX majors | 0.35 | 0.26-0.40 measured range |
| FX crosses | 0.75 | snapshot 0.46-0.47, widened for average conditions |
| Gold | 0.45 | 0.28-0.44 measured range |
| Silver | 3.0 | unconfirmed |
| Indices (US30/NAS100/SPX500) | 0.40 | 0.14-0.58 measured range |
| WTI | 5.0 | stale single source, likely 4-6 |
| Crypto | 4.0 | commission floor; spread unmeasured |

Add slippage separately. These are quoted spreads, not realised fills; stop-heavy
intraday systems pay more, especially at rollover (17:00 ET) and in news windows.

## Swap (overnight financing)

- No published schedule. FundingPips: "swap rates are available in the trading platform".
- Standard accounts pay swap on everything. Swap-Free add-on removes it on FX and
  metals only, at $10/lot commission and 1:30 FX leverage. Indices, energies and
  crypto keep swap even with the add-on.
- Triple swap: FX and metals Wednesday, indices and energies Friday.
- Only per-pair figures found (indicative, unconfirmed): EURUSD -7.2 long / +2.1 short
  per lot per night; EURGBP -7.8 / +2.4; gold -12.4 / -8.6; silver -8.9 / -6.2;
  US30 -8.5 / -2.1.
- Long+short sums: EURUSD -5.1/night = -1.71%/yr of notional (-0.86%/yr per side);
  EURGBP -5.4/night = -1.69%/yr. That sum is the firm's cut, since a raw
  interbank pair nets to zero.
- Month cost of that cut: 14.1bp of notional. Against a 23.5bp/month gross carry
  edge, the financing cut alone is ~60% of gross.
