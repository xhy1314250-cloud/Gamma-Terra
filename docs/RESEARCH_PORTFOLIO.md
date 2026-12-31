# GammaTerra | Research and engineering portfolio

[Research terminal](https://app.gamma-terra.com/en/terminal#lab) · [Intraday monitor](https://app.gamma-terra.com/en/terminal#plan) · [Offline demonstration](https://xhy1314250-cloud.github.io/Gamma-Terra/)

Henry Yang · Independent project · Melbourne, Australia

## What changed when I tested execution?

The most useful result was a reduction in estimated profitability. I wanted to know whether a short-horizon downside signal survived the cost of crossing the market. I kept the same 36 screened events and replaced ES trade prints with reconstructed quotes. Estimated net profit per contract at five minutes fell from $68.26 to $54.03, a drop of about 21%. The new estimate is still uncertain.

I designed the questions, specified comparisons and reviewed failure cases. I used AI-assisted development for implementation, testing and documentation. My focus is the connection between market data quality, execution assumptions and decisions a human can realistically supervise.

## Project map

| Area | Work completed | Boundary |
|---|---|---|
| Options analytics | IV smiles, Greeks, expected moves, EGEX exposure estimates and strike migration | Dealer positioning is inferred. The public demo uses synthetic data. |
| Intraday research | Compared price reactions, changes in volatility, support failures and reversion across multiple horizons | A level touch is separate from an executable option profit. |
| Market microstructure | Reconstructed visible ES orders by ID, aggregated five price increments on each side and compared aggressor flow with resting depth | Visible orders cannot establish intent or hidden liquidity. |
| Market context | Treasury rates, major indices, commodities, multiple time horizons and event pauses | Feed timestamps can differ. Stale inputs suppress confirmation. |
| Equity and portfolio research | Screening pipeline for a 519-name universe, factor comparisons, put strategy research and separate paper portfolios | A current universe can bias historical results. The ETF study below excludes individual equities. |
| Delivery | Python, pandas, NumPy, JavaScript, bilingual browser views and a Cloudflare deployment. Local models can summarise checks. | Local collection and entitlements determine availability. The public site does not execute orders. |

## Matched replay

The 21-session study from 9 November to 8 December 2026 contained 53 original downside events on 15 dates. The existing screen retained 36 events on 13 dates. All five horizons reuse those same events. Signal construction uses proxy exposures and an options-implied underlying.

I processed ESZ6 market-by-order messages in receive order, tracked modifications and partial cancels, and sampled completed book events. Six seconds with crossed quotes on 25 November were outside the study windows. Fills were simulated at the bid for a short and the ask for a cover after a 250 ms delay, with an additional tick per side and $5 round-trip fees. SPXW puts used minute ask and bid snapshots and $1.30 round-trip fees. A single contract of each has different risk. Neither queue position nor a broker fill is observed.

| Hold | ES wins | ES mean | ES ex best day | Put wins | Put mean | Put ex best day |
|---|---:|---:|---:|---:|---:|---:|
| 1 min | 14 | −$69.93 | −$90.61 | 16 | −$47.41 | −$72.51 |
| 3 min | 18 | −$2.22 | −$21.67 | 17 | $22.03 | −$1.91 |
| 5 min | 21 | $54.03 | $42.08 | 18 | $77.59 | $50.70 |
| 10 min | 15 | $49.86 | −$5.37 | 11 | $38.70 | −$41.89 |
| 15 min | 16 | $45.00 | −$48.01 | 13 | $32.31 | −$109.24 |

At five minutes, 18 events were profitable in both instruments, three in ES only and 15 in neither. The day-bootstrap 95% intervals for mean net P&L were [−$33.41, $133.36] for ES and [−$24.50, $168.93] for puts. A trailing exit reduced the ES mean to $2.64. A strict depth screen selected zero events. I kept these results in the comparison.

## How much attention does the strategy require?

Selecting the first eligible event of each session reduced the sample to 13. ES averaged $10.38 and puts $7.93. Removing each instrument's best day turned both negative. The timing of a rare intraday opportunity remains demanding even with a daily cap.

I therefore ran a separate seven-ETF simulation with a slower decision cycle. It uses lagged rates, trend and volatility inputs and the next session's adjusted open. The test covers 4,244 sessions from 11 February 2010 through 24 December 2026, with five basis points charged on each dollar traded. Idle time between decisions allows weights to drift. Percentages in the first column identify the maximum target allocation to TQQQ in the model. SPY is a buy-and-hold reference.

| Review and rebalance | Trade dates | Annualised return | Maximum close drawdown |
|---|---:|---:|---:|
| SPY | 1 | 14.16% | −33.72% |
| Daily, 10% | 4,244 | 14.82% | −21.07% |
| Daily, 15% | 4,244 | 16.03% | −22.34% |
| Weekly, 10% | 881 | 13.49% | −19.40% |
| Weekly, 15% | 881 | 14.36% | −21.24% |
| Daily review, target changes only, 10% | 270 | 15.07% | −22.66% |
| Daily review, target changes only, 15% | 270 | 16.35% | −24.48% |
| Weekly review, target changes only, 10% | 135 | 13.60% | −20.44% |
| Weekly review, target changes only, 15% | 135 | 14.49% | −22.63% |

The weekly change-only schedule averaged eight trade dates per year. None of the displayed variants both exceeded SPY's annualised return and limited drawdown to 20%. This is an exploratory comparison using historical adjusted prices. Costs, taxes, data revisions and overnight execution can change results. No independent holdout has established a trading edge.

## Verification and next work

Run [`python examples/check_replay.py`](../examples/check_replay.py) with Python 3 to verify the matched-event totals and sensitivity to extra slippage. The check uses aggregate results. The full historical replay requires licensed data and private research code.

My next tests would freeze the decision rules before collecting new sessions, compare instruments at equal risk and measure actual alert arrival times. I welcome technical feedback on execution simulation, data integrity and research infrastructure.

[Databento order events](https://databento.com/docs/examples/order-book/order-tracking) · [CME ES specification](https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500/specs)
