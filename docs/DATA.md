# GammaTerra v2 · 离线快照

[使用方法](../README.md) · [理论与局限](METHOD.md)

页面接受一个或多个 UTF-8 JSON 文件。下面是可直接导入的虚构单帧。独立数据提供者只需提交结果。缺失的可选字段请省略或填 null，数值使用 JSON 数字。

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

## 帧与时间

- `symbol` 为 SPX 或 SPY。每个来源、标的和时间只提供一帧。相同键保留最后导入的有效记录。时间使用带时区的 ISO 字符串或 Unix 毫秒，显示按纽约时间分日。图按帧等距排列，间隔超过六分钟的现价线断开，最多显示最近 48 帧和附近 17 档。
- `source` 选 `egex`，逐档必填 `strike` 和 `egex`。外部 EHG 请使用 `snapshot` 和 `ehg`。每帧行权价必须唯一，Call 与 Put 放在同一档的 `legs` 内。请在上游完成同到期日、同单位和同时间对齐。
- `spot` 必须为正。可选 `net` 为同口径总额，`call / put / flip` 为上墙、下墙和零点。EM 需同时提供 `lower / upper / expiry`，到期日格式 YYYY-MM-DD。跨日和不同到期日请分组导入。
- 可选 `weak / delayed / fallback` 是证据受限、延迟与简化标记。覆盖率 `coverage` 使用 0 到 1，含义随来源而异。
- 各档可附 `sgex / ehg / gex`，分别是 SGEX、外部 EHG、Dealer GEX。敞口采用美元名义尺度，使用前核实数据商口径。地形 `terrain` 选 `well / mine / flat`。

## 合约与状态

| 字段 | 语义 |
| --- | --- |
| legs.right | C 或 P，每档每侧最多一条 |
| iv / svi / ivMove / priceMove | IV 与拟合值按百分数，变化按波动率点和权利金点 |
| delta / gamma / vega / oi | 单腿敏感度，Vega 按一个波动率点，OI 按合约张数 |
| pressure | buy 买方抬价增权，sell 卖方压价增权，mixed 未共振，missing 缺证据 |
| position | long 偏长 Gamma，short 偏短 Gamma，flat 未定，统一采用做市侧假设 |
| state.phase / velocity / acceleration | 归一化位置，参考边缘为正负一，速度与加速度按分钟 |
| regime / age | calm、transition、unstable 和 early、middle、late |
| crowding / purchasing | 0 到 100 的拥挤度和购买力分数 |
| effort / response | 主动净流与价格响应的标准分 |
| shortWave / mediumWave / longWave | 0 到 100 的短、中、长尺度能量 |
| iv30 / forecast30 / trailing30 | 30 日隐含、当时对未来的预测、过去实现波动率，年化百分数 |

页面支持旧 v1 封装和带逐档 EHG 的历史 summary。历史来源按源时间去重，跳过标为过期的主快照。旧 v1 自研快照的主列按原来源解释。缺少辅助列时显示空值，不能据此推断中性。

导出 CSV 只包含当前帧的逐档汇总。审计 JSON 另行导出，按帧记录输入、过程、纪律、选择、结果、备注和修订历史。审计记录仅驻留在当前页面，导出文件请自行妥善保存。
