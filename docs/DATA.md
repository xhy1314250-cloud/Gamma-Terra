# GammaTerra v2 snapshot format

[Open the dashboard](https://xhy1314250-cloud.github.io/Gamma-Terra/) · [Method guide](METHOD.md)

Use **Import snapshots** to open one or more UTF-8 JSON files. The viewer consumes precomputed observations. Use numbers for numeric fields. Omit unavailable optional fields or set them to null. This fictional example can be imported as a single frame.

```json
{
  "version": 2,
  "frames": [{
    "symbol": "SPX",
    "source": "egex",
    "asOf": "2025-05-06T10:05:00-04:00",
    "expiry": "2025-05-06",
    "spot": 6001,
    "net": 3000000,
    "put": 5995,
    "call": 6005,
    "lower": 5980,
    "upper": 6020,
    "strikes": [
      {"strike": 5995, "egex": 7000000, "sgex": 8500000, "terrain": "well",
       "legs": [{"right": "P", "iv": 21.3, "svi": 21.6, "oi": 1520, "pressure": "sell", "position": "long", "ivMove": -0.4, "priceMove": -1.1}]},
      {"strike": 6005, "egex": -4000000, "sgex": -3200000, "terrain": "mine",
       "legs": [{"right": "C", "iv": 21.6, "svi": 21.1, "oi": 1850, "pressure": "buy", "position": "short", "ivMove": 0.5, "priceMove": 1.4}]}
    ],
    "state": {"phase": 0.28, "regime": "transition", "iv30": 19.5, "forecast30": 18.7, "trailing30": 17.9}
  }]
}
```

## Naming and provenance

EGEX is Effective Dealer Gamma Exposure. EHG is the legacy GammaTerra name for the same framework. The viewer displays EGEX as the primary metric and keeps the source and original field names separate. Historical CSV exports retain `ehg_usd`. Current exports use `egex_usd`. Keep these records separate until their horizons, units, coverage and model variants have been reconciled.

## Frames

- Choose SPX or SPY for `symbol`. Use an ISO timestamp with an explicit offset or Unix milliseconds for `asOf`. The viewer groups frames by source, symbol and New York date. For duplicate timestamps within a group, the last valid frame wins.
- Set `source` to `egex` for EGEX results. Each unique strike requires `strike` and `egex`. For historical EGEX snapshots in the legacy format use `snapshot` and `ehg`. Combine calls and puts at one strike in `legs`. Align timestamps, units and expiries upstream. Import different expiries separately.
- Supply positive `spot`. Optional `net` is the source aggregate. The fields `call`, `put` and `flip` represent walls and the zero crossing. Supply `lower`, `upper` and `expiry` together for an expected move. Use YYYY-MM-DD for expiry.
- Flags `weak`, `delayed` and `fallback` indicate limited evidence, delayed data and a simplified estimate. The optional `coverage` fraction ranges from zero to one and depends on the source.
- Optional strike measures `sgex`, `ehg` and `gex` carry SGEX, a saved effective exposure estimate and dealer GEX. Confirm the source uses comparable USD exposure units. Terrain values are `well`, `mine` and `flat`.

## Contract and state fields

| Fields | Meaning |
| --- | --- |
| legs.right | C or P, at most one per side per strike |
| iv, svi, ivMove, priceMove | Observed and fitted IV as percentages, change in volatility points and change in premium points |
| delta, gamma, vega, oi | Per-leg sensitivities, vega per volatility point and open contracts |
| pressure | buy or sell for aligned repricing, mixed for disagreement, missing for insufficient evidence |
| position | long, short or flat under the inferred dealer gamma convention |
| state.phase, velocity, acceleration | Relative displacement with reference edges at positive and negative one, points per minute and points per minute squared |
| regime, age | calm, transition or unstable and early, middle or late |
| crowding, purchasing | Crowding and buying power scores from 0 to 100 |
| effort, response | Standardized aggressive net flow and price response |
| shortWave, mediumWave, longWave | Relative energy on short, medium and long horizons from 0 to 100 |
| iv30, forecast30, trailing30 | Annualized 30-day implied, forecast realized and trailing realized volatility in percent |

## Replay and export

The heatmap displays up to 48 equally spaced frames and 17 nearby strikes. Gaps longer than six minutes break the spot line. Missing fields remain blank. The viewer also accepts legacy v1 data and supported legacy EHG summaries. Stale primary snapshots are skipped.

The CSV export contains the current strike table. Journal JSON contains the decisions, evidence, outcomes and revisions recorded during this session. Export it before closing the tab. Keep exported files private if they include sensitive information.
