# Mission 02 (Stablecoin) Evaluation Pool Methodology (Zero-Leakage Public Summary)

> **Zero-Leakage Notice:** Per `telegraphprotocol/bounties/CONTRIBUTING.md`, **no uploaded evaluation prompts, reference answers (`truth`), `chosen`, or `rejected` rows are stored in this public repository.** All evaluation rows were signed with EIP-191 (`personal_sign`) and uploaded directly to the live Telegraph Sepolia node (`POST https://devnode.telegraphprotocol.com/api/evalpool/submissions`).

## Submitter & Live Verification

- **Submitter EVM Address:** `0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B`
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Upload Endpoint:** `https://devnode.telegraphprotocol.com/api/evalpool/submissions`
- **Public Verification Command:**
  ```bash
  curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2D2cC5c4C69B74EDd1B3e4D2664e68Dd21626c4B&intent_id=ASSET_RESERVE_ATTESTATION_GENERAL"
  ```

## Contribution Inventory (Live `devnode` Verified `2026-12-20`)

All 32 newly submitted `preference_pair` rows passed Telegraph's `evalpool-quality-v2` checks and material check immediately with **0 rejections** and **0 duplicates**, reaching `status: "admitted"` (`provenance_class: "attested"` with primary authoritative `source_url` citations):

| Canonical Intent | Label Kind | Rows Uploaded | Live Status (`devnode`) | Provenance Class | Domain Coverage |
|---|---|---:|---|---|---|
| `ASSET_RESERVE_ATTESTATION_GENERAL` | `preference_pair` | 8 | **8 `admitted`** | `attested` | Circle AICPA attestation vs audit, Ethena OES delta-neutral backing, Paxos NYDFS rules, Tether BDO ISAE 3000R, Sky/Maker PSM, cross-chain double-counting, Ondo USDY vs USDC, Chainlink PoR heartbeat limits |
| `TRANSACTION_RISK_GENERAL` | `preference_pair` | 8 | **8 `admitted`** | `attested` | USDC `notBlacklisted` liquidation DoS, Ethereum USDT non-zero `approve` revert, EIP-2612 `permit` front-run griefing, vanity address poisoning, unlimited router allowance risk, multi-hop KYT mixer taint, `minAmountOut=0` MEV sandwich, fake-ERC-20 `status==1` payment spoofing |
| `PAYMENT_METHOD_VERIFY_GENERAL` | `preference_pair` | 8 | **8 `admitted`** | `attested` | SEPA Instant vs Base EURC, BIN/IIN issuer lookup scope, ACH R01/R10 clawback asymmetry vs Fedwire/USDC, IBAN Mod-97 vs Verification of Payee, MiCA EMT vs ART rules, SWIFT pacs.008/UETR vs CCTP, FedNow vs Fedwire weekend limits, card interchange vs L2 USDC unit economics |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | `preference_pair` | 8 | **8 `admitted`** | `attested` | Base native USDC vs bridged USDbC, CCTP burn-and-mint vs lock-and-mint bridge risk, 7-day optimistic withdrawal vs fast solvers, Ethereum 2-epoch Casper FFG finality vs 1-conf reorg risk, Arbitrum native USDC vs `USDC.e`, LayerZero OFT `USDT0` LockBox conservation, Wormhole 13/19 Guardian VAA checks, CCTP `sourceDomain` + `sender` spoofing |
| **Total Preference Pairs** | — | **32** | **32 `admitted` (100%)** | `attested` | **4 underserved Mission 02 core intents** |

## Quality & Provenance Standards Applied

1. **Self-Contained Inputs:** Every prompt includes exact contract addresses, chain names, protocol mechanics, or regulatory terms so providers and judges never require hidden attachments.
2. **Concise Expert `truth`:** Every `preference_pair` includes a structured expert `truth` reference (< 700 chars front-loaded with decisive facts) aligned with Telegraph's updated eval-pool row schema.
3. **Realistic Non-Trivial `rejected` Contrasts:** Every `rejected` answer represents a plausible real-world compliance, treasury, or smart-contract misconception (e.g., confusing AICPA attestations with GAAP audits, assuming ERC-20 symbols are globally unique, or assuming 1-confirmation Ethereum finality) rather than trivial gibberish.
4. **Authoritative Primary Citations:** Every row cites canonical primary sources (`circle.com`, `docs.ethena.fi`, `paxos.com`, `tether.to`, `docs.sky.money`, `eips.ethereum.org`, `ofac.treasury.gov`, `europeanpaymentscouncil.eu`, `nacha.org`, `eur-lex.europa.eu`, `frbservices.org`, `docs.arbitrum.io`, `ethereum.org`, `docs.layerzero.network`, `wormhole.com`).
