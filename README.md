# Telegraph Mission 02 (Stablecoin) — Production V2 Miners & Evaluation Pool Contribution

Declarative **Telegraph Protocol V2** miners (`version: '1'`, `kind: miner`, `protocol: generic`) and verified **Mission 02 — Stablecoin** evaluation pool material for **Season II · Part 2** (`17 Dec 2026 – 1 Jan 2027`).

All 6 miners wrap **free, keyless, low-latency public HTTPS APIs** with strict V2 closed-schema compliance, explicit `params`, exact dot-path `intent_mapping`, rate/circuit guardrails, and automated live upstream verification tests.

## Mission 02 Workflow Fit

- **Target Operators:** Stablecoin issuers, machine-payment routers, and on-chain treasury/compliance desks.
- **Workflow Covered:** End-to-end pre-settlement verification before executing a cross-chain stablecoin transfer or treasury rebalance:
  1. **Reserve Backing & Attestation** (`sw08-ethena-reserves`)
  2. **Cross-Chain Payment Routes & Hypernative Token Verification** (`sw08-lifi-stable-routes`)
  3. **Counterparty AML/KYT & Sanctions Screening** (`sw08-goplus-wallet-kyt`)
  4. **Multi-DEX Liquidity Depth & Wash-Volume Signals** (`sw08-dexscreener-liquidity`)
  5. **Deterministic Smart-Contract Bytecode Verification** (`sw08-sourcify-contract-verify`)
  6. **Independent Spot USD FX Settlement Rates** (`sw08-fx-erapi`)

## Registered Production Miners (Ethereum Sepolia Testnet)

| Slug | Canonical Intents Served | Upstream API (No Key) | YAML |
|---|---|---|---|
| `sw08-ethena-reserves` | `ASSET_RESERVE_ATTESTATION_GENERAL` | `https://app.ethena.fi/api/positions/current/collateral` | [sw08-ethena-reserves.yaml](yamls/sw08-ethena-reserves.yaml) |
| `sw08-lifi-stable-routes` | `CROSS_CHAIN_STATE_VERIFY_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `https://li.quest/v1/token`, `/v1/quote` | [sw08-lifi-stable-routes.yaml](yamls/sw08-lifi-stable-routes.yaml) |
| `sw08-goplus-wallet-kyt` | `SANCTIONS_SCREENING_MATCH_GENERAL`, `TRANSACTION_RISK_GENERAL`, `FRAUD_RISK_GENERAL` | `https://api.gopluslabs.io/api/v1/address_security/{address}` | [sw08-goplus-wallet-kyt.yaml](yamls/sw08-goplus-wallet-kyt.yaml) |
| `sw08-dexscreener-liquidity` | `LIQUIDITY_DEPTH_VERIFY_GENERAL`, `WASH_TRADING_DETECTION_GENERAL` | `https://api.dexscreener.com/latest/dex/tokens/{address}` | [sw08-dexscreener-liquidity.yaml](yamls/sw08-dexscreener-liquidity.yaml) |
| `sw08-sourcify-contract-verify` | `SMART_CONTRACT_AUDIT_GENERAL`, `SECURITY_REVIEW_GENERAL` | `https://sourcify.dev/server/v2/contract/{chainId}/{address}` | [sw08-sourcify-contract-verify.yaml](yamls/sw08-sourcify-contract-verify.yaml) |
| `sw08-fx-erapi` | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK` | `https://open.er-api.com/v6/latest/USD` | [sw08-fx-erapi.yaml](yamls/sw08-fx-erapi.yaml) |

*(Live Sepolia on-chain `registration_id`s, tx hashes, and `devnode` `activation_status` receipts are appended immediately after on-chain confirmation.)*

## Additional Season II Part 2 Artifacts

- **Section 03 — Live Telegraph MCP Evidence:** [docs/MCP_EVIDENCE.md](docs/MCP_EVIDENCE.md) (`@telegraphprotocol/telegraph-protocol-mcp` v`2.4.3`, two paid Sepolia requests with verified `receipt_hash`, `signal_hash`, accounting delta, and observed quality-gap analysis).
- **Track 3 — Evaluation Pool Material (Zero-Leakage Summary):** [eval-pool/METHODOLOGY.md](eval-pool/METHODOLOGY.md) (32/32 `admitted` Mission 02 `preference_pair` rows across 4 underserved intents from submitter `0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B`).

## Reproducible Local Verification

```bash
# 1. Validate all 6 V2 miner YAMLs (closed-world schema + canonical intents + live HTTP 200 + dot-path extraction)
python scripts/validate_miners.py

# 2. Run automated unittest suite
python -m unittest discover -s tests -v
```

## Serving Economics & Limitations

- **Pricing:** Floor price `10000` (`$0.01` test USDC per call on Sepolia Diamond `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`).
- **Rate Limits:** Each YAML declares conservative `rate_limit_per_sec` (`1–2` req/s), `cache_ttl_sec` (`60–3600`s), and circuit-breaker thresholds (`5` failures / `60`s cooldown) to keep public upstreams reliable under bursty traffic.
- **License:** Apache-2.0 ([LICENSE](LICENSE)).
