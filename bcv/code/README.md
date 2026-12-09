# Blockchain Technology one-shot: hands-on code (TechVibe24)

Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University.

| Folder | What it is | How to run |
|---|---|---|
| `python/blockchain.py` | A blockchain from scratch: SHA-256, Merkle root, proof of work, validation | `python blockchain.py` (Python 3, no extra libraries) |
| `contracts/` | Solidity contracts: SimpleStorage, Bank, Voting, TechVibeToken (ERC-20), StudentCertificate (ERC-721, soulbound) | Paste into https://remix.ethereum.org and deploy on "Remix VM" |
| `contracts/security/` | The reentrancy bug (VulnerableBank + Attacker), for learning only | Never deploy with real money |
| `dapp/` | Voting DApp: HTML + ethers.js v6 + MetaMask | Deploy Voting.sol, paste its address in `app.js`, then run `python -m http.server` here and open http://localhost:8000 |
| `test/` | 14 Foundry tests (all pass) | `forge test` (needs OpenZeppelin 5.7.0 and forge-std in `lib/`) |
| `scripts/dapp_flow.mjs` | The DApp's calls, run against a local chain (anvil) | `anvil` then `node scripts/dapp_flow.mjs` |

Tested with Solidity 0.8.39, OpenZeppelin Contracts 5.7.0, Foundry 1.10.1, ethers 6.17.0 and Node 22.
Use test networks only (Remix VM, anvil or Sepolia). Never share your seed phrase or private key.
