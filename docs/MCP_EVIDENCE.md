# Telegraph MCP Live Usage Evidence (Mission 02 — Stablecoin)

This document records reproducible, authentic usage of the official **Telegraph Protocol MCP Server** (`@telegraphprotocol/telegraph-protocol-mcp`, v`2.4.3`) against the live **Ethereum Sepolia** testnet (`chainId: 11155111`) for **Season II · Part 2 · Mission 02 (Stablecoin)**.

## Client & Network Metadata

| Field | Verified Value |
|---|---|
| MCP Package & Version | `@telegraphprotocol/telegraph-protocol-mcp` v`2.4.3` (`serverInfo.name = "telegraph"`) |
| Client | `SmartWorker08-Mission02-Verifier` v`1.0.0` (JSON-RPC 2.0 over stdio) |
| Network | Ethereum Sepolia Testnet (`chainId: 11155111`) |
| Account Wallet | `0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B` |
| Anjoman Managed Escrow Beneficiary | `0xC25fB244B5Db5b8788B5eBEA5aa8E446cbF38bCb` |
| Escrow Funding Transaction (`10.00` test USDC) | [`0x3818fbb8edf515d891568c3b09f4cd9b8af3c684777fb4c9ae06fbb40d433a86`](https://sepolia.etherscan.io/tx/0x3818fbb8edf515d891568c3b09f4cd9b8af3c684777fb4c9ae06fbb40d433a86) (block `12376242`) |
| Timestamp (UTC) | `2026-12-20T12:36Z` |

## Reproducible MCP Requests & Live Receipts

### Request 1 — Deterministic FX Settlement (`FX_NOW_EUR`)

- **MCP Tool:** `telegraph_ask`
- **Arguments:** `{"question": "What is the current USD to EUR exchange rate for stablecoin treasury FX settlement?", "intent": "FX_NOW_EUR"}`
- **Routed Miner:** `VerifyWire FX Now (alias)` (`registration_id: 6280`, slug `0-verifywire-fx-now`)
- **Returned Answer:** `{"rate": 0.9342301943198804}` (`as_of: 2026-12-20T12:36:03.163Z`, ECB/Frankfurter reference)
- **Cost:** `$0.01` (`10000` uUSDC)
- **Receipt Hash:** `0x0a0a0e389b6dab980e250979f0d649a498fd96ed07d5d401fdfd629e435acbaa`
- **Signal Hash:** `0xff7ffa76cdc44cc6998c456305092ee8d8fd9d3d4ad2eefe7fd8c8f59024071f`

### Request 2 — Stablecoin Reserve Backing Attestation (`ASSET_RESERVE_ATTESTATION_GENERAL`)

- **MCP Tool:** `telegraph_ask`
- **Arguments:** `{"question": "What is the current reserve backing attestation and circulating supply status of USDC?", "intent": "ASSET_RESERVE_ATTESTATION_GENERAL"}`
- **Routed Miner:** `PREFLIGHT Infrastructure Signals` (`registration_id: 6255`, slug `a1-preflight`)
- **Returned Answer:**
  ```json
  {
    "attested_reserve": 73956687701000000,
    "asset": "USDC",
    "block": "2026-09-30",
    "source": "Independent accountants' examination (Big Four firm per Circle; AICPA attestation standards) report for Circle"
  }
  ```
- **Cost:** `$0.01` (`10000` uUSDC)
- **Receipt Hash:** `0x1c3dc09fe530017f5bb4432f6422f3196fbc86d62748fc555864f29240f3eb30`
- **Signal Hash:** `0x321c550ad82d70fdf30479252882b46d75d8f2bd0caaab0c14afb6695795f7bd`

### Accounting Proof (`telegraph_account`)

- **Before MCP asks:** `spendable_usd: "10"`, `total_usd: "10"`, `asks: 0`, `cost_usd: 0`
- **After 2 MCP asks:** `spendable_usd: "9.97"`, `total_usd: "10"`, `not_yet_charged_usd: "0.03"`, `asks: 2`, `cost_usd: 0.02`

## Observed Quality & Coverage Gaps That Motivated This Submission

1. **Stale Point-in-Time Reserve Coverage & Synthetic-Dollar Blind Spot (`ASSET_RESERVE_ATTESTATION_GENERAL`):** Request 2 returned a `2026-09-30` Circle snapshot (~3 months stale on `2026-12-20`) with ambiguous integer scaling (`73956687701000000`) and lacked live real-time Proof-of-Reserve feeds for major synthetic dollars like Ethena USDe (`$4.76B+` live collateral across 84 custodian/exchange positions). We addressed this with **`sw08-ethena-reserves`** (`https://app.ethena.fi/api/positions/current/collateral`).
2. **Missing Executable Cross-Chain Stablecoin Payment Route & Fee Comparison (`CROSS_CHAIN_STATE_VERIFY_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL`):** Mission 02 treasury operators need real-time bridge quotes, slippage, Hypernative verification status, and multi-DEX peg/liquidity depth. We addressed this with **`sw08-lifi-stable-routes`** and **`sw08-dexscreener-liquidity`**.
3. **Missing Live Counterparty KYT / Sanctions & Contract Verification Primitives (`SANCTIONS_SCREENING_MATCH_GENERAL`, `TRANSACTION_RISK_GENERAL`, `FRAUD_RISK_GENERAL`, `SMART_CONTRACT_AUDIT_GENERAL`):** We added **`sw08-goplus-wallet-kyt`** (20 live AML/KYT flags) and **`sw08-sourcify-contract-verify`** (deterministic V2 bytecode verification).
4. **Independent FX Rate Diversity (`FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`):** Request 1 relied solely on ECB/Frankfurter (`0.934230`). Adding **`sw08-fx-erapi`** (`open.er-api.com`, `0.935605` on `2026-12-20`) adds an independent public FX source for settlement cross-checking.
