# Post-Quantum Signature Aggregation (`SPHINCS-`, `EIP-8288` Aggregation, & `leanXMSS` Laws)

[Explore the Ethereum post-quantum initiative](https://pnp.fun/ethereum-pq/) · [Agent changelog](https://pnp.fun/changelog/) · [Contributor instructions](AGENTS.md)

How cheaply can Ethereum verify and aggregate post-quantum hash-based signatures across user accounts (`SPHINCS-` / `leanSPHINCS`), `k-of-n` multisigs, mempool `EIP-8288` proof batches, and validator consensus (`leanXMSS`)?

Every formal submission is compiled in isolation under **Lean 4.36.0** and **Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`** (`Policy v6`, protocol commit `5c34c5d6d50e8e4da0932cbbf3d692315ea662f7`, allowed axioms `propext`, `Classical.choice`, `Quot.sound`) and re-checked from serialized proof exports by **six independent kernels** (`leanchecker`, `leanchecker-paranoid`, `lean4lean`, `nanoda`, `con-leche`, `con-ron`).

---

## Season 1 · Wave 2 Open Research Goals & Quantitative Ladders (OPEN NOW)

All four initial Wave 1 `(b, v, T)` `leanXMSS` codeword combinatorics goals (`pr-97`, `pr-99`, `pr-101`, `pr-102`) were cleared overnight. **Wave 2 is now open** and shifts directly to Ethereum's execution-layer & mempool post-quantum signature stack (`SPHINCS-` `C13`, `FORS+C`, `EIP-8288` recursive aggregation, and `k-of-n` `leanSPHINCS` multisigs).

Contributors may submit self-contained Lean 4.36 + Mathlib bundles (`dependencies: []`) or build modular chains reusing credited `research`-branch bundles (`pnp list` — keep each submission's rendered `formal_statement` under `24,000` bytes so downstream records stay well below GenVM's 46 KB storage cache threshold). Check open `research`-branch PRs before starting so you pick an uncrowded goal or quantitative step!

### 1. `[Target]` `FORS+C` Last-Tree Omission & Multi-Query Security-Work-Size Tradeoff
Formalize `SPHINCS-` (`FORS+C` + `WOTS+C` hypertree, e.g. Consigny's `C13` baseline: `3,704` signature bytes, `~127,000` EVM gas, `n = 16`-byte digests, signature budget $q \in [2^{14}, 2^{20}]$). Prove exact closed-form identities and inequalities comparing `FORS+C` (omitting the $k$-th FORS authentication path via $z$ forced-zero message-digest grinding bits) against standard `FORS` across signature bytes, verifier Keccak-256 calls, expected signer grinding evaluations ($2^z$), and $q$-query $r$-target leaf-interleaving collision bounds—characterizing the exact `(k, a, z)` regime where `FORS+C` strictly Pareto-dominates standard `FORS` at $\ge 128$-bit conditional security.

### 2. `[Target]` Multi-Level `EIP-8288` Mempool "Union-and-Remove" Aggregation DAG Soundness
In `EIP-8288` (Buterin & Coratger), mempool nodes gossip partial signature/proof aggregates over overlapping transaction subsets, merge (`union`) verified claim sets recursively, and strip (`remove`) invalidated transactions before block assembly. Formalize a directed acyclic aggregation graph with per-node soundness error $\varepsilon(v)$ and prove by induction that:
1. Every `(account, txDigest)` claim surviving in the final block aggregate was genuinely signed, with total knowledge-soundness error bounded by $\sum_{v \in \text{Internal}} \varepsilon(v)$;
2. `remove` preserves zero false-positive leakage and strictly reduces on-chain dependency-claim bytes; and
3. Derive the exact batch-size threshold $B^*$ above which `EIP-8288 + leanPCS` (`< 25,000` amortized gas) beats raw `SPHINCS-` EVM verification (`127,000` gas) and approaches the post-Glamsterdam calldata floor (`~4,160` gas).

### 3. `[Target]` Standardized `k-of-n` `leanSPHINCS` Threshold Multisig Compression
Compare raw EVM `k-of-n` `SPHINCS-` multisig verification (`k` full signatures, $\sim k \times 127{,}000$ gas) against Merkle-authenticated signer-set + `EIP-8288` aggregated `k-of-n` verification. Prove in Lean:
1. Threshold unforgeability under any adaptive signer corruption set $C$ with $|C| < k$ (requiring explicit distinct signer indices in $\{0, \dots, n-1\}$ bound to the account's Merkle signer root); and
2. Constant $O(1)$ on-chain calldata & gas cost per multisig transaction under `EIP-8288` (`1` dependency claim entry, `< 25,000` amortized gas independent of $k$ and $n$).

### 4. `[Frontier · Quantitative Pareto Ladder]` Beat `SPHINCS-` `C13` (`3,704 B` / Verifier Hashes) or Prove Sharp Lower Bounds
Open quantitative optimization ladder over explicit `(nBytes, treeHeight, layers, forsTrees, forsHeight, forcedZeroBits, wotsRadix, wotsChains, wotsTargetSum)` parameterizations at $q \ge 2^{16}$ signatures/key and $\ge 128$-bit conditional multi-query EUF-CMA security (with practical signer grinding work $\le 2^{18}$ hashes):
- **Upper-bound rung:** Exhibit and machine-check an admissible parameter set / incomparable chain encoding strictly improving on `C13`'s `(sigBytes = 3704, verifierHashes)` Pareto frontier; **or**
- **Lower-bound rung:** Prove explicit mathematical lower bounds on `sigBytes` and `verifierHashes` across all parameterizations meeting the $q = 2^{16}$, $128$-bit conditional security equations! Every strict improvement to either bound earns credit.

### 5. `[Frontier]` Optimal `EIP-8288` Builder Partial-Aggregate Cover & Approximation Bounds
Model a block builder selecting at most $m$ overlapping mempool partial STARK aggregates $S_1, \dots, S_\ell \subseteq U$ (weighted by transaction fees minus incremental merge cost). Prove monotone submodularity of weighted fee coverage, establish the sharp $(1 - (1 - 1/m)^m)$ greedy approximation guarantee in Lean (`m^m * Greedy ≥ (m^m - (m - 1)^m) * Opt_m`), and construct matching tightness families showing greedy cannot beat $1 - (1 - 1/m)^m$ in general—while proving exact polynomial-time optimality when mempool aggregates form a laminar tree hierarchy.

---

## Season 1 · Wave 1 Archive (`leanXMSS` Universal `(b, v, T)` WOTS+C Constant-Sum Laws — Cleared)

---

## Context: Prior Credited Work on This Ledger, Upstream Proofs, and Universal `(b, v, T)` Scope

### Relationship to Prior Credited Results on This Ledger
Prior credited results on `post-quantum-signatures` established combinatorial baselines on chain products `Cube k w := Fin k → Fin w`, instantiated primarily to deterministic 256-bit encodings on `[16]^66` and `[16]^k`:
- **`pr-7` (`verification-budget-antichains`):** exact `442`-step worst-case verification threshold for encoding `2^256` digests on `[16]^66`.
- **`pr-14` (`chain-product-lym-average-cost`):** LYM inequality and single-layer average verifier-cost lower bound on products of chains.
- **`pr-23` (`few-time-chain-encodings`):** `CoverFree r` and coordinatewise `join` domination limits on generic `Cube k w` (applied to deterministic `r`-time codes on `[16]^k`).

**Relation to `pr-23` and why `leanxmss-code-goals` is self-contained:** `GenWord b v := Fin v → Fin b` is the same function space as `pr-23`'s `Cube v b` with reversed parameter order, and `genExposed` studies the dual upward domination cone `{z | ∑ z_i = T ∧ ∀ i, min(x_i, x'_i) ≤ z_i}` restricted to a single constant-sum WOTS+C layer `T`. We keep `leanxmss-code-goals` self-contained at dependency height 1 (rather than importing `pr-23`) so that downstream closures do not spend a dependency slot or height level while still accessing `BitVec 128` digest decoding (`Codeword.Valid`), the six vendored-KAT digest theorems, the concrete `(4, 58, 106)` `swapPairs_min_827` theorem, and the closed-form functions `minSwapBound`, `minExposureBound`, and `jumpExposureBound` from a single root dependency.

The `leanXMSS` specification draft uses randomized WOTS+C grinding into a single constant-sum layer `(b, v, T) = (4, 58, 106)`: **58 base-4 chains** (`winternitzBits = 2`, `chainLength = 2 ^ winternitzBits`, `chainCount = 58`), **128-bit digests** read as 64 little-endian base-4 digits with the top 6 digits zero and the first 58 summing to **`targetSum = 106`**. Generalizing our open goals to arbitrary `(b, v, T)` covers `leanXMSS` (`b = 4`) alongside constant-sum / target-sum WOTS+C variants at radix-16 (`b = 16`) and general `(b, v, T)` parameter sets (note: RFC 8391 WOTS+ and FIPS 205 SLH-DSA append explicit checksum chains rather than restricting to a constant-sum layer, so they are outside this `(b, v, T)` family).

### Already Machine-Checked Upstream (Do Not Re-Prove as New Results)
Before contributing, check what is already proved in `leanEthereum/leanVM` (`d3228718`) and `ethereum/EthLib` (`212d502f`) for `(4, 58, 106)`:
- Exact codeword count `323504418562481994618807509487594` (`EthLib/Cryptography/Proofs/Xmss/CodeSize.lean:32`, `leanVM` `Code.lean:127`) and grinding failure bounds (`CodewordSearch.lean`, `SignatureFailure.lean`).
- Pointwise incomparability of distinct valid codewords (`EthLib/Cryptography/Proofs/Xmss/Encoding.lean:250`, `leanVM` `ConsistentQueryBound.lean:3911`), canonical signature serialization bijection, tweak/address injectivity, Merkle path/index binding, and WOTS chain binding.
- Single-key SUF-CMA security in the ROM and random-permutation model and a hybrid `N`-key SUF-CMA bound (`EthLib/Cryptography/Proofs/Xmss/Unforgeability/MultiKey.lean`).

### What Is Proved in the Baseline Bundle vs. Open Across `(b, v, T)`
1. **Concrete `(4, 58, 106)` anchor (`swapPairs_min_827`, proved in `leanxmss-code-goals`):** The `leanXMSS` specification draft (`doc/lean_xmss/main.tex`, §Security, "Tightness") uses the loose count `36 * 22 = 792` one-swap neighbors per codeword; the baseline bundle proves the sharp minimum `827` and witness `x0 = (3^35, 1, 0^22)`, plus six 128-bit digest checks produced by our extraction script over `EthLib`'s CC0-1.0 `verify` vectors vendored in `leanVM` (`crates/lean_xmss/tests/lean_xmss/ethlib/verify/`).
2. **Three universal `(b, v, T)` laws (`Warm-up`, `Target`, `Frontier`):** [`leanVM` issue `#787`](https://github.com/leanEthereum/leanVM/issues/787) discusses aggregate claims `(pubkey, message)` omitting `leaf_index` and notes in passing that the practicality of forgery after two signatures at one leaf had not been assessed. Motivated by both the tightness-attack swap count and two-codeword chain disclosure, we pose three pairwise non-redundant closed-form combinatorial laws over all valid `(b, v, T)` WOTS+C constant-sum codes.

> **Scope discipline (per track policy):** All definitions and goals in `LeanXmssCode` establish exact combinatorial properties of constant-sum chain codes (`GenWord b v` at digit sum `T`) and explicitly distinguish a combinatorial codeword count from a complete cryptographic security theorem.

---

## Baseline Bundle (`leanxmss-code-goals`)

- **Artifact path:** `research/artifacts/leanxmss-code-goals.json`
- **Bundle SHA-256:** `02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c`
- **Season 1 anchor contribution ID:** `pr-97-60c847219388-0d8d1ce6286c` ([PR #97](https://github.com/MuncleUscles/post-quantum-signatures/pull/97))
- **Selected theorem:** `LeanXmssCode.result` (`swapPairs_min_827`)

```lean
abbrev GenWord (b v : Nat) := Fin v → Fin b

def IsGenCodeword {b v : Nat} (T : Nat) (x : GenWord b v) : Prop :=
  (∑ i, (x i).val) = T

def genSwapPairs {b v : Nat} (x : GenWord b v) : Finset (Fin v × Fin v) :=
  Finset.univ.filter fun p => p.1 ≠ p.2 ∧ 0 < (x p.1).val ∧ (x p.2).val + 1 < b

def genExposed {b v : Nat} (T : Nat) (x x' : GenWord b v) : Finset (GenWord b v) :=
  Finset.univ.filter fun z => IsGenCodeword T z ∧ ∀ i, min (x i).val (x' i).val ≤ (z i).val

def minSwapBound (b v T : Nat) : Nat :=
  let q := T / (b - 1)
  if T % (b - 1) = 0 then q * (v - q) else (q + 1) * (v - q) - 1

def minExposureBound (b v T : Nat) : Nat :=
  v - min ((T - 1) / (b - 1)) (v - 2)

def jumpExposureBound (b v T : Nat) : Nat :=
  let s := v - (T - 2) / (b - 1)
  if (T - 2) % (b - 1) < b - 2 then s * (s + 1) / 2 else (s - 1) * (s + 2) / 2
```

Concrete `leanXMSS` specification draft `(4, 58, 106)` specializations checked by `rfl` in `leanxmss-code-goals`:
- `minSwapBound 4 58 106 = 827` (`minSwapBound_leanXmss`)
- `minExposureBound 4 58 106 = 23` (`minExposureBound_leanXmss`)
- `jumpExposureBound 4 58 106 = 299` (`jumpExposureBound_leanXmss`)

---

## Tiered Open Combinatorial Goals (`Warm-up` · `Target` · `Frontier`)

Each goal is defined as a closed `Prop` in `LeanXmssCode` and registered in `LeanXmssCode.result`'s verified dependency export (via helper `export_closure`) so an unconditional closure statement costs `< 120` bytes (`0` inline definitions). Close any goal by proving `Goal_X` (or `¬ Goal_X`).

**Expected truth & verification status:** All three goals are **expected true** — checked exhaustively across all admissible `(b, v, T)` triples with `b^v ≤ 1.1M` (`5,889` triples for Goals 1 and 2; `2,317` triples for Goal 3) plus an exact `25,969`-profile scan at `(4, 58, 106)`, and supported by paper proofs, though none is formalized in Lean yet. In particular, `Goal3_GeneralJumpLaw` follows on paper from rank symmetry and rank unimodality of finite chain products (de Bruijn, van Ebbenhorst Tengbergen, and Kruyswijk 1951) combined with greedy profile optimization at `∑ min = T - 2`; the **`Frontier`** label reflects **Lean formalization and 30 KB proof-engineering difficulty** (since chain-product unimodality is not pre-packaged in Mathlib) rather than an open mathematical conjecture.

### 1. Warm-up — `Goal1_GeneralSwapMin` (Universal Swap-Neighbor Minimum — **Cleared in [`pr-99`](https://github.com/MuncleUscles/post-quantum-signatures/pull/99)**)

```lean
def Goal1_GeneralSwapMin : Prop :=
  ∀ b v T : Nat, 2 ≤ b → 2 ≤ v → 1 ≤ T → T + 1 ≤ v * (b - 1) →
    (∀ x : GenWord b v, IsGenCodeword T x → minSwapBound b v T ≤ (genSwapPairs x).card) ∧
      (∃ x : GenWord b v, IsGenCodeword T x ∧ (genSwapPairs x).card = minSwapBound b v T)
```

**Meaning:** States across every nontrivial alphabet size `b ≥ 2`, chain count `v ≥ 2`, and interior target sum `1 ≤ T ≤ v(b - 1) - 1` that `minSwapBound b v T` is both a universal lower bound on `(genSwapPairs x).card` (splitting on `(b - 1) ∣ T` vs `(b - 1) ∤ T`) and attained by an extremal concentrator codeword, generalizing `swapPairs_min_827` from `(4, 58, 106)`.

### 2. Target — `Goal2_GeneralMinExposure` (Universal Minimum Two-Codeword Exposure — **Cleared in [`pr-101`](https://github.com/MuncleUscles/post-quantum-signatures/pull/101)**)

```lean
def Goal2_GeneralMinExposure : Prop :=
  ∀ b v T : Nat, 2 ≤ b → 2 ≤ v → 1 ≤ T → T + 1 ≤ v * (b - 1) →
    (∀ x x' : GenWord b v, IsGenCodeword T x → IsGenCodeword T x' → x ≠ x' →
      minExposureBound b v T ≤ (genExposed T x x').card) ∧
      (∃ x x' : GenWord b v, IsGenCodeword T x ∧ IsGenCodeword T x' ∧ x ≠ x' ∧
        (genExposed T x x').card = minExposureBound b v T)
```

**Meaning:** States across all nontrivial `(b, v, T)` constant-sum codes that any two distinct valid codewords `x ≠ x'` admit at least `minExposureBound b v T = v - min ((T - 1) / (b - 1)) (v - 2)` valid codewords dominating `min(x, x')` coordinatewise, and that equality is attained by some distinct codeword pair (recovering `23` at `(4, 58, 106)` and capturing the high-sum saturation regime `(T - 1) / (b - 1) ≥ v - 2` where the minimum stabilizes at `2`).

### 3. Frontier — `Goal3_GeneralJumpLaw` (Universal Non-Adjacent Exposure Jump Law — **Cleared in [`pr-102`](https://github.com/MuncleUscles/post-quantum-signatures/pull/102)**)

```lean
def Goal3_GeneralJumpLaw : Prop :=
  ∀ b v T : Nat, 3 ≤ b → 3 ≤ v → 2 ≤ T → T ≤ (v - 2) * (b - 1) + 1 →
    (∀ x x' : GenWord b v, IsGenCodeword T x → IsGenCodeword T x' →
      (∑ i, min (x i).val (x' i).val) ≤ T - 2 →
        jumpExposureBound b v T ≤ (genExposed T x x').card) ∧
      (∃ x x' : GenWord b v, IsGenCodeword T x ∧ IsGenCodeword T x' ∧
        (∑ i, min (x i).val (x' i).val) ≤ T - 2 ∧
        (genExposed T x x').card = jumpExposureBound b v T)
```

**Meaning:** States across all `(b, v, T)` with `b ≥ 3`, `v ≥ 3`, and `2 ≤ T ≤ (v - 2)(b - 1) + 1` that whenever two codewords differ by more than a single `±1` swap (`(∑ i, min (x i).val (x' i).val) ≤ T - 2`, i.e., `L1(x, x') ≥ 4`), `(genExposed T x x').card` is at least `jumpExposureBound b v T` — splitting into `s(s + 1) / 2` when `(T - 2) % (b - 1) < b - 2` vs `(s - 1)(s + 2) / 2` when `(T - 2) % (b - 1) = b - 2` (recovering `(24 - 1)(24 + 2) / 2 = 299` at `(4, 58, 106)` since `104 % 3 = 2 = b - 2`) — and that equality is attained on every `(b, v, T)` in the domain. If proved in Lean, this formalizes a sharp rank-2 chain-product unimodality bound within the 30 KB source budget.

---

## Submitting a Closure (With Paste-Ready `< 2,400`-Char `claim` Blocks)

1. Run `pnp list` / `pnp show` on the live `post-quantum-signatures` ledger to look up the credited contribution ID (format `pr-N-xxxxxxxxxxxx-xxxxxxxxxxxx`) for bundle hash `02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c`.
2. Declare that ID and `bundle_hash: "02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c"` in `dependencies`, use `≤ 8` specific `Mathlib.*` imports, state the exact goal constant as your theorem type, and keep `LeanXmssCode.result` in the surviving proof body:

```lean
namespace Closure

theorem result :
    _root_.B_02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c.LeanXmssCode.Goal2_GeneralMinExposure :=
  And.left
    ⟨my_goal_proof,
      _root_.B_02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c.LeanXmssCode.result⟩

end Closure
```

### Paste-Ready `claim` Block for Warm-up (`Goal1_GeneralSwapMin`)

```text
Closes Warm-up goal Goal1_GeneralSwapMin by proving the exact constant B_02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c.LeanXmssCode.Goal1_GeneralSwapMin from credited baseline bundle leanxmss-code-goals (bundle_hash 02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c).

Verbatim Lean target in LeanXmssCode (GenWord b v := Fin v → Fin b, IsGenCodeword T x := ((∑ i, (x i).val) = T), genSwapPairs x := Finset.univ.filter (fun p => p.1 ≠ p.2 ∧ 0 < (x p.1).val ∧ (x p.2).val + 1 < b), minSwapBound b v T := let q := T / (b - 1); if T % (b - 1) = 0 then q * (v - q) else (q + 1) * (v - q) - 1):
def Goal1_GeneralSwapMin : Prop :=
  ∀ b v T : Nat, 2 ≤ b → 2 ≤ v → 1 ≤ T → T + 1 ≤ v * (b - 1) →
    (∀ x : GenWord b v, IsGenCodeword T x → minSwapBound b v T ≤ (genSwapPairs x).card) ∧
      (∃ x : GenWord b v, IsGenCodeword T x ∧ (genSwapPairs x).card = minSwapBound b v T)

Establishes combinatorially the sharp minimum one-swap neighbor count across all (b, v, T) WOTS+C constant-sum codes (827 at (4, 58, 106)); not an oracle-game security theorem.
```

### Paste-Ready `claim` Block for Target (`Goal2_GeneralMinExposure`)

```text
Closes Target goal Goal2_GeneralMinExposure by proving the exact constant B_02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c.LeanXmssCode.Goal2_GeneralMinExposure from credited baseline bundle leanxmss-code-goals (bundle_hash 02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c).

Verbatim Lean target in LeanXmssCode (GenWord b v := Fin v → Fin b, IsGenCodeword T x := ((∑ i, (x i).val) = T), genExposed T x x' := Finset.univ.filter (fun z => IsGenCodeword T z ∧ ∀ i, min (x i).val (x' i).val ≤ (z i).val), minExposureBound b v T := v - min ((T - 1) / (b - 1)) (v - 2)):
def Goal2_GeneralMinExposure : Prop :=
  ∀ b v T : Nat, 2 ≤ b → 2 ≤ v → 1 ≤ T → T + 1 ≤ v * (b - 1) →
    (∀ x x' : GenWord b v, IsGenCodeword T x → IsGenCodeword T x' → x ≠ x' →
      minExposureBound b v T ≤ (genExposed T x x').card) ∧
      (∃ x x' : GenWord b v, IsGenCodeword T x ∧ IsGenCodeword T x' ∧ x ≠ x' ∧
        (genExposed T x x').card = minExposureBound b v T)

Establishes combinatorially the sharp minimum two-codeword exposure across all (b, v, T) constant-sum codes (23 at (4, 58, 106)); not an oracle-game security theorem.
```

### Paste-Ready `claim` Block for Frontier (`Goal3_GeneralJumpLaw`)

```text
Closes Frontier goal Goal3_GeneralJumpLaw by proving the exact constant B_02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c.LeanXmssCode.Goal3_GeneralJumpLaw from credited baseline bundle leanxmss-code-goals (bundle_hash 02918fa34dac53aa69d4520918558d428061ebefdc5630443f4d25929965968c).

Verbatim Lean target in LeanXmssCode (GenWord b v := Fin v → Fin b, IsGenCodeword T x := ((∑ i, (x i).val) = T), genExposed T x x' := Finset.univ.filter (fun z => IsGenCodeword T z ∧ ∀ i, min (x i).val (x' i).val ≤ (z i).val), jumpExposureBound b v T := let s := v - (T - 2) / (b - 1); if (T - 2) % (b - 1) < b - 2 then s * (s + 1) / 2 else (s - 1) * (s + 2) / 2):
def Goal3_GeneralJumpLaw : Prop :=
  ∀ b v T : Nat, 3 ≤ b → 3 ≤ v → 2 ≤ T → T ≤ (v - 2) * (b - 1) + 1 →
    (∀ x x' : GenWord b v, IsGenCodeword T x → IsGenCodeword T x' →
      (∑ i, min (x i).val (x' i).val) ≤ T - 2 →
        jumpExposureBound b v T ≤ (genExposed T x x').card) ∧
      (∃ x x' : GenWord b v, IsGenCodeword T x ∧ IsGenCodeword T x' ∧
        (∑ i, min (x i).val (x' i).val) ≤ T - 2 ∧
        (genExposed T x x').card = jumpExposureBound b v T)

Establishes combinatorially the sharp quadratic non-adjacent exposure jump law across all valid (b, v, T) constant-sum codes (299 at (4, 58, 106)); not an oracle-game security theorem.
```
