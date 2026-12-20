# Telegraph Mission 02 (Stablecoin) — Production V2 Miners & Evaluation Pool Contribution

Declarative **Telegraph Protocol V2** miners (`version: '1'`, `kind: miner`, `protocol: generic`) and verified **Mission 02 — Stablecoin** evaluation pool material for **Season II · Part 2** (`17 Dec 2026 – 1 Jan 2027`).

All 6 miners wrap **free, keyless, low-latency public HTTPS APIs** with strict V2 closed-schema compliance, explicit `params`, exact dot-path `intent_mapping`, rate/circuit guardrails, and automated live upstream verification tests.

## Mission 02 Workflow Fit

- **Target Operators:** Stablecoin issuers, machine-payment routers, and on-chain treasury/compliance desks.
- **Workflow Covered:** End-to-end pre-settlement verification before executing a cross-chain stablecoin transfer or treasury rebalance:
  1. **Reserve Backing & Live Collateral Attestation** (`sw08-ethena-reserves`, `#6637`)
  2. **Cross-Chain Payment Routes & Hypernative Token Verification** (`sw08-lifi-stable-routes`, `#6640`)
  3. **Counterparty AML/KYT & Sanctions Screening** (`sw08-goplus-wallet-kyt`, `#6639`)
  4. **Multi-DEX Liquidity Depth & Wash-Volume Signals** (`sw08-dexscreener-liquidity`, `#6636`)
  5. **Deterministic Smart-Contract Bytecode Verification** (`sw08-sourcify-contract-verify`, `#6641`)
  6. **Independent Spot USD FX Settlement Rates** (`sw08-fx-erapi`, `#6638`)

## Live Registered Production Miners (Ethereum Sepolia Diamond `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`)

- **Owner & Fee Address:** `0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B`
- **Pinned Immutable YAML Commit:** `bd3e575ef4a095526148abc556d9be2794f83bd5`
- **Floor Price:** `10000` (`$0.01` test USDC per call)

| Reg ID | Slug | Canonical Intents Served | Upstream API (No Key) | Sepolia Registration Tx (Block) |
|---:|---|---|---|---|
| **#6636** | `sw08-dexscreener-liquidity` | `LIQUIDITY_DEPTH_VERIFY_GENERAL`, `WASH_TRADING_DETECTION_GENERAL` | `https://api.dexscreener.com/latest/dex/tokens/{address}` | [`0x39270c...99d8`](https://sepolia.etherscan.io/tx/0x39270ccc2b1f538e7162ffeef4ca81a16c1e4e957c017f6cca196ca42d3f99d8) (`12376265`) |
| **#6637** | `sw08-ethena-reserves` | `ASSET_RESERVE_ATTESTATION_GENERAL` | `https://app.ethena.fi/api/positions/current/collateral` | [`0x1ba2c5...eafe`](https://sepolia.etherscan.io/tx/0x1ba2c540688f37ca27f7207da2bcd430e7b3db87a57c5a0611568e90e4a6eafe) (`12376266`) |
| **#6638** | `sw08-fx-erapi` | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK` | `https://open.er-api.com/v6/latest/USD` | [`0x560c87...147f`](https://sepolia.etherscan.io/tx/0x560c87e8bd0acb7005eedd8a4ff46d177a9dc33a258532da0a9a750d20db147f) (`12376267`) |
| **#6639** | `sw08-goplus-wallet-kyt` | `SANCTIONS_SCREENING_MATCH_GENERAL`, `TRANSACTION_RISK_GENERAL`, `FRAUD_RISK_GENERAL` | `https://api.gopluslabs.io/api/v1/address_security/{address}` | [`0x82668a...a834`](https://sepolia.etherscan.io/tx/0x82668a6c403b736cb3500f6ef465719bbdb14ecac588eecb5e9a2deb3ea1a834) (`12376268`) |
| **#6640** | `sw08-lifi-stable-routes` | `CROSS_CHAIN_STATE_VERIFY_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `https://li.quest/v1/token`, `/v1/quote` | [`0x6b9b01...5289`](https://sepolia.etherscan.io/tx/0x6b9b01a60bb8e0dcf527487dc915772d3c7aada50732f81435acdb2c28d95289) (`12376269`) |
| **#6641** | `sw08-sourcify-contract-verify` | `SMART_CONTRACT_AUDIT_GENERAL`, `SECURITY_REVIEW_GENERAL` | `https://sourcify.dev/server/v2/contract/{chainId}/{address}` | [`0x6ab959...7fdf`](https://sepolia.etherscan.io/tx/0x6ab959635daa7bc3b6245f6938730ca36a6532b674bc300a3c43c9d7b0f67fdf) (`12376270`) |

## Additional Season II Part 2 Artifacts

- **Section 03 — Live Telegraph MCP Evidence:** [docs/MCP_EVIDENCE.md](docs/MCP_EVIDENCE.md) (`@telegraphprotocol/telegraph-protocol-mcp` v`2.4.3`, two paid Sepolia requests with verified `receipt_hash`, `signal_hash`, accounting delta `$10.00 -> $9.97`, and observed quality-gap analysis).
- **Track 3 — Evaluation Pool Material (Zero-Leakage Summary):** [eval-pool/METHODOLOGY.md](eval-pool/METHODOLOGY.md) (**48/48 `admitted`** Mission 02 `preference_pair` rows across **6 underserved core intents** from submitter `0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B`, zero rejections, zero duplicates).

## Reproducible Local Verification

```bash
# 1. Validate all 6 V2 miner YAMLs (closed-world schema + canonical intents + live HTTP 200 + dot-path extraction)
python scripts/validate_miners.py

# 2. Run automated unittest suite (all 6 live upstreams + schema invariants)
python -m unittest discover -s tests -v

# 3. Verify live devnode status for any registered miner or eval-pool intent
curl -s "https://devnode.telegraphprotocol.com/api/miners/6637"
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B&intent_id=ASSET_RESERVE_ATTESTATION_GENERAL"
```

## Serving Economics & Limitations

- **Pricing:** Floor price `10000` (`$0.01` test USDC per call on Sepolia Diamond `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`).
- **Rate Limits:** Each YAML declares conservative `rate_limit_per_sec` (`1–2` req/s), `cache_ttl_sec` (`60–3600`s), and circuit-breaker thresholds (`5` failures / `60`s cooldown) to keep public upstreams reliable under bursty traffic.
- **License:** Apache-2.0 ([LICENSE](LICENSE)).
