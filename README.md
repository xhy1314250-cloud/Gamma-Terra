# GammaTerra · EGEX Options Studio

**[English research terminal](https://app.gamma-terra.com/en/terminal)** · [Overview](https://app.gamma-terra.com/en/home) · [SPXW playbook](https://app.gamma-terra.com/en/terminal#plan) · [Paper holdings](https://app.gamma-terra.com/en/terminal#portfolio)

**[Research portfolio and execution study](docs/RESEARCH_PORTFOLIO.md)** · [Backtest lab](https://app.gamma-terra.com/en/terminal#lab) · [Check the published aggregates](examples/check_replay.py)

I built GammaTerra to study how options positioning, volatility and available liquidity affect execution. In a matched historical replay, moving from ES trade prints to reconstructed bid and ask prices reduced estimated five-minute net profit per contract by about 21%. Both confidence intervals for ES and SPXW included zero. The portfolio also covers order-book integrity, rejected exit rules and a seven-ETF study comparing daily and weekly decisions.

The hosted terminal displays published research snapshots. Check the timestamp on each panel. The equity close, underlying bar and options observations can refer to different times. Collection depends on a separate local process. An open browser tab cannot refresh the upstream feed.

- Compare Treasury yields with monthly, weekly and daily ranges, then check opening ranges.
- Inspect changes in call and put walls alongside unusual strike-level implied volatility. Volume growth alone cannot establish buyer initiation. Missing coverage limits the display to observation.
- Review hypothetical index levels separately from premium risk. The risk calculator uses user-entered prices. Paper holdings show recorded weights alongside future targets.
- Explore equity screens, put strategies, historical activity and model comparisons. Historical results are descriptive.

[Public interface source](portal/index.html) requires the hosted same-origin data service. The repository excludes credentials, underlying datasets, private inference code and brokerage records.

## Offline studio

**[Open the interactive dashboard →](https://xhy1314250-cloud.github.io/Gamma-Terra/)** &nbsp; · &nbsp; [Method guide](docs/METHOD.md) &nbsp; · &nbsp; [Snapshot format](docs/DATA.md) &nbsp; · &nbsp; [Offline copy](https://github.com/xhy1314250-cloud/Gamma-Terra/raw/refs/heads/main/index.html)

GammaTerra maps where options hedging may dampen or amplify price moves. Its proprietary **Effective Dealer Gamma Exposure (EGEX)** measure brings together volatility pricing, inferred positioning and evidence of buying or selling pressure at individual strikes.

[![Synthetic SPX session showing EGEX by strike, spot history and the current exposure profile](docs/preview.svg)](https://xhy1314250-cloud.github.io/Gamma-Terra/)

## Explore a session

The browser demo opens without a download or account. Choose SPX or SPY. Each synthetic session contains 32 snapshots at five-minute intervals. All prices, positions and measurements in the demo are illustrative.

1. **Pick a moment.** Select a cell on the heatmap to lock its strike and time. Step forward to see whether spot returns to the strike or moves through it.
2. **Inspect the contract.** Switch between calls and puts. Compare observed IV with the SVI smile, then check whether quotes and aggressive trades moved together.
3. **Check the context.** Review pendulum phase, flow, price response and wavelet energy. The volatility panel separates forecasts from trailing observations.
4. **Record a decision.** Save your evidence and what would invalidate it. Revisit the frame to add an outcome. Export your journal before closing the tab.

## Compare exposures

| Measure | Research question |
| --- | --- |
| **EGEX** | Which strikes could have the strongest hedging feedback under current conditions? |
| SGEX | Where does signed exposure concentrate across open positions? |
| Dealer GEX | How does the supplied dealer exposure series compare with the effective estimate? |

**Terminology.** GammaTerra uses **EHG** as a legacy label for the EGEX framework described in *Effective Dealer Gamma Exposure: A Posterior Inventory and Reaction-Band Framework* (May 2026). The label identifies the concept. A separate source tag distinguishes saved snapshots, research estimates and synthetic observations. See the [model layers and coverage](docs/METHOD.md#model-layers-and-coverage).

## Privacy and scope

The public site includes the viewer, synthetic observations and documentation. The private engine handles smile fitting, position inference and contract weighting separately. The browser reads precomputed results. Imported files and journal entries stay in the tab unless you export them.

The offline demo uses synthetic data. Neither interface executes orders. Exposure estimates cannot establish actual dealer trades, predict returns or guarantee a price boundary.
