# Reading EGEX

[Open the dashboard](https://xhy1314250-cloud.github.io/Gamma-Terra/) · [Snapshot format](DATA.md)

A strike with large open interest can coincide with repeated reversals in one session and rapid acceleration in another. GammaTerra separates the size of the position, the evidence for its direction and the price response that follows.

## Model layers and coverage

The reference for current and legacy GammaTerra projects is *Effective Dealer Gamma Exposure: A Posterior Inventory and Reaction-Band Framework* (May 2026, sections 4–13 and 15–17). The paper uses **EGEX**. **EHG** is the project’s historical label for the same concept. The labels do not specify where the data came from or guarantee identical implementations.

**Effective Dealer Gamma Exposure** describes how estimated dealer hedging demand responds to a change in the underlying at a particular price, time and horizon. The interpretation depends on likely inventory, volatility dynamics and the liquidity available to absorb hedging activity.

| Layer | What it represents |
| --- | --- |
| Raw GEX | Nominal exposure from the available inventory and sensitivities |
| Dealer-signed GEX | Inferred dealer positioning and effective inventory |
| Volatility-adjusted GEX | Sensitivity to changes in the volatility surface, including skew and vanna |
| Active EGEX | The potential hedging response as price enters or leaves a strike’s reaction band, with maturity and product context |
| Impact-adjusted EGEX (IEGEX) | The potential price impact of active exposure given market depth and liquidity |

The effective flip refers to a sign change in net effective exposure along the price axis. A raw exposure crossing alone cannot establish this boundary. A strike-level sign suggests a local tendency. Assessing the overall feedback regime also requires liquidity and impact information.

**Coverage matters.** The viewer displays observations supplied to it. The local research adapter produces a simplified estimate. Legacy snapshots preserve the provider’s original numbers. Neither the display label nor an imported field certifies that the full active or impact-adjusted model was evaluated. SGEX remains a separate project comparator.

## From a quote to an exposure estimate

### 1. Establish the volatility baseline

Matched calls and puts provide a forward reference for the expiry. The private engine estimates implied volatility and contract sensitivities from usable quotes. An SVI smile gives a smooth reference across strikes for that expiry.

On the chart, gold dots are observations and the green line is the fitted reference. A move across the entire smile may reflect a broad repricing of risk. A single outlying strike calls for closer inspection of its spread, trade history and quote timing. Thin markets and poor fits can create misleading deviations.

### 2. Infer positioning

Open interest counts outstanding contracts. It cannot identify the dealer side of a trade. GammaTerra uses relative pricing and identifiable trade pressure to update a working assessment of long or short dealer gamma. A synchronized saved estimate can also inform a research calculation. Comparing an estimate with its own inputs cannot independently validate it.

The displayed position describes one contract. Exposure at a strike combines the available legs, so a large call and put can partially offset each other.

### 3. Look for evidence of repricing

The engine compares matched observations of the same contract with trades between them. When the direction of aggressive trading agrees with changes in both the option midpoint and IV, that contract can carry greater weight.

| Observation | Interpretation | Alternative explanation to check |
| --- | --- | --- |
| Buyers lift offers as midpoint and IV rise | Buyers appear willing to pay more for volatility | A broad volatility shock or delayed quotes |
| Sellers hit bids as midpoint and IV fall | Selling pressure may be lowering the price of volatility | Event risk has passed or liquidity has shifted |
| Quotes, IV and trades disagree | Directional evidence is mixed | Underlying movement, time decay or spread trades |
| First frame or unmatched observations | The change cannot be assessed | Missing information leaves the direction unresolved |

Buyers can lift volatility in either calls or puts. The two trades have different directional implications for the underlying. Trade classification alone does not establish the identity or subsequent hedge of a counterparty.

### 4. Compare structure with current conditions

SGEX describes the distribution of signed gamma exposure across open positions. EGEX considers how active each strike may be given current pricing, spot proximity and evidence of repricing. Compare signs, locations and data coverage first. Changes in the set of contracts can shift cross-sectional readings.

## Reading the terrain

| Feature | What to watch | Reason to reassess |
| --- | --- | --- |
| Pinning well | Excursions shrink as spot returns to the same area | Persistent drift and failed reclaims |
| Acceleration zone | A move continues after crossing the strike | A quick return with fading momentum |
| Call or put wall | Rejection, absorption or passage on the first approach | Repeated crossings or a shift in the wall |
| Flip | A possible change in the sign of hedging feedback | Unstable pricing or no reliable crossing |
| Expected move (EM) | A volatility scale for a specified horizon | A new event or a material repricing |

Positive exposure suggests potential damping. Negative exposure suggests potential amplification in either direction. A local reading can have the opposite sign from the aggregate. Legacy snapshots retain the source definitions of walls and crossings.

## Pendulum and flow

The pendulum describes displacement relative to a reference center. Velocity and acceleration describe how price approaches an edge. A slowdown may warrant checking for absorption. Continued movement and a failed retest weaken a reversion hypothesis. The pendulum is a visual analogy, and a phase reading alone cannot establish a transition.

- **Position age and crowding** summarize evidence about accumulation over time. A single open-interest observation cannot reveal how long individual investors have held a position.
- **Buying power and price response** put aggressive flow alongside the observed move. Strong buying with little upward movement may reflect absorption, replenished liquidity or complex trades. Options flow and underlying order-book imbalance measure different activity.
- **Wavelet energy** compares recent activity across time scales. Energy has no directional sign. Interpretation requires a sufficiently continuous history.
- **Constrained flows** are a hypothesis to investigate. Record which participant may be constrained, what could trigger an adjustment and what observation would contradict it.

## Volatility premium

The forward spread compares 30-day implied volatility with a forecast of realized volatility for the same future window. The trailing spread is a historical reference. Both are volatility proxies. A variance risk premium analysis also requires matched variance measures, tail coverage and allowances for jumps, discrete replication and costs.

Keep forecasts frozen at the observation time. A 30-day observation should be evaluated separately from a same-day expected move.

## Decision review

Before advancing the replay, record the boundary, horizon, invalidation condition and planned exit. Track approaches, breaks, reclaims and extensions separately. If a target and stop were both reached between snapshots and the order is unknown, mark the path unknown. Include skipped opportunities to examine selection bias.

The journal separates process quality from outcomes. Testing predictive value would require chronological holdouts, comparable baselines and executable prices including spreads and fees. The demo reports no calibrated win probability or investment performance.
