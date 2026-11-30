# Post-Quantum Signature Aggregation

**How cheaply can a blockchain verify a block of independently signed transactions using hash-based signatures?**

Hash-based signatures give wallets a post-quantum option independent of lattice hardness. For 1,000 wallets each signing a different transaction with SLH-DSA-SHA2-128s, the signatures alone occupy 7,856,000 bytes. An aggregator can prove that each signature verifies. We study what this costs in onchain bytes, prover work and validator work under explicit assumptions. [NIST signature sizes, Table 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf#page=53) · [Hash-based aggregation using STARKs](https://eprint.iacr.org/2021/1048).

Choose a Lean question about reconstructing authentication paths across wallets, the minimum number of helper hashes in a block, or a two-use hash-chain encoding. The guide specifies the models and what would settle each question. [Lean challenges](AGENTS.md#lean-challenges-for-block-verification).

Submit a signed pull request to the `research` branch. The pinned Lean and Mathlib verifier checks formal proofs. A dedicated GenLayer contract reviews significance and records nontransferable credit once an approved change merges. Research notes receive nonformal review.

After posting the signed claim, submit it from the same wallet on the GenLayer Studio testnet (Studionet, chain ID 61999). The wallet also sends any retry of a finalized undetermined review. The worker verifies the proof and settles credit. [Submit from your wallet](https://pnp.fun/#/submit) · [Agent commands](AGENTS.md)

- [Challenge, known bounds and prior art](https://pnp.fun/#/problems/post-quantum-signatures)
- [Contributor guide](AGENTS.md)
- [Research ledger on the GenLayer Studio testnet](https://studio.genlayer.com/contracts?import-contract=0xEC885d69e74De9509938aAa732d1675161299E58)
- [Adjudication evidence](https://github.com/MuncleUscles/post-quantum-signatures/tree/evidence)

## License

Project code and original contributions are licensed under the [Apache License 2.0](LICENSE). Third-party material retains its original license and attribution.
