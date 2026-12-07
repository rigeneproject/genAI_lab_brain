# SPEACE Integration Kernel (SIK) and interconnection charter — draft v0.1

**Status:** working draft for refinement · **Date:** 7 December 2026 · **Project:** Rigene Project (`genAI_lab_brain`, `q_speace` and sibling repositories)
**Supersedes:** nothing. **Extends:** [`CHARTER.md`](../CHARTER.md) (`K1–K14`, `T1–T6`).

---

## 0. Purpose, scope and naming rule

This charter fixes how instances of the founder's projects (`q_speace` first, then sibling repositories) connect to each other and to network-reachable devices and agents. It has two parts:

1. **The SPEACE Integration Kernel (SIK)** — the mechanism every integration must pass through. It holds no trust policy of its own; it guarantees that policy cannot be bypassed (mechanism/policy separation, as in microkernels).
2. **The interconnection layers** — identity, transport, embodiment (devices), governance and compliance — each stated as invariants that sit on top of SIK.

**Naming rule.** As in `lab_specification_v0.3` §1 and reporting rule `BR1` of the biological-organisation document, normative text uses engineering terms only. Biological words (*afferent*, *immune*, *apoptosis*, *genome*) appear in the analogy glossary (§11) as design references, never as claims about the system.

**Founding premise (fixed).** "Reachable" is not "open". A node is integrable only if its operator has made it available for this kind of use (licence, terms of service, published endpoint meant for public use) or the founder owns it. Devices reachable through misconfiguration — default credentials, exposed admin panels, entries found by scanning indexes such as Shodan — are excluded at the root. Accessing them is unauthorised access (in Italy, art. 615-ter c.p.; equivalent offences elsewhere), and a system built on them is illegitimate and fragile. This premise is invariant `SIK-I0` below and is not open to refinement.

**What this charter does not claim.** The existence of open IoT infrastructure is not evidence of a process that "enables" SPEACE: that infrastructure exists for unrelated reasons (community networks, testing, citizen science) and would be identical whether SPEACE existed or not. The system recruits nodes by its own choice; integration is an affordance it activates, not a signal it receives.

---

## 1. Decision `D0` — one distributed system or a federation

This decision shapes the identity registry and the protocol and is taken first.

| Option | Identity | What the registry must do | Fits |
| :--- | :--- | :--- | :--- |
| **A. Single distributed system** | One shared, replicated `Self` record; instances recognise each other as the same system | Replicate and keep `Self` consistent; a DLT or signed append-only log becomes the identity and capability registry | Copies of one mind across machines |
| **B. Federation of sibling systems** | Distinct `Self` per system; cooperation by mutual trust | Cross-system trust only; no shared `Self` | Heterogeneous swarm |
| **C. Hybrid (proposed default)** | Option A inside each project (`q_speace` is one system with many instances); option B between projects and with third parties | Per-project replicated `Self`; federation treaties between projects | Both |

**Decided: C** (founder, 7 December 2026). One replicated `Self` per project; federation treaties between projects and with third parties.

---

## 2. Layer model

| Layer | Question it answers | Main components | Governing section |
| :--- | :--- | :--- | :--- |
| `L0` Identity and membership | Who is a legitimate instance of which system? | `Self` record, root key, instance certificates, registry | §3, §6 |
| `L1` Interconnection | How do instances talk? | MCP, WebSocket transport (e.g. openclaw gateway), signed messages, shared state log | §6 |
| `L2` Embodiment | Which devices and external agents are attached, in which role, at which depth? | SIK gate, function × depth matrix, node registry | §4, §5, §7 |
| `L3` Governance and compliance | Who may change what, and under which law? | Belief channel, audit log, founder envelope, regulatory map | §4.4, §8, §9 |

SIK spans `L0`–`L3`: it is the only path by which anything enters, deepens or leaves.

---

## 3. SIK primitive objects

| Object | Definition | Who may change it |
| :--- | :--- | :--- |
| `Self` | Signed identity record of one system: system id, root public key, body schema (roles the system admits and how many nodes per role), allowed functions and maximum depths, policy hash, version. Corresponds to the genome $\Gamma_s$ of `lab_specification_v0.3` | Only through the release chain (`H5`, e-process + founder signature). Never from outside |
| `Instance` | A running copy of a system (Python process, server, CI job, openclaw node) holding a certificate signed under `Self` | Issued and revoked by the founder key or a delegated issuer key |
| `Node` | A candidate or integrated external element: `node_id` (public key or stable endpoint fingerprint), `provenance`, `claimed_function`, `endpoint`, `licence_ref`, `data_classes` | Created by discovery; state changed only by the gate |
| `Function` | One of `afferent` (sensing, data in), `efferent` (actuation, effects out), `associative` (processing by agents or models), `regulatory` (coordination, incentives, ledgers) | Fixed vocabulary; extended only by `Self` release |
| `Depth` | Integer level of integration, `0..3` (see §5) | Only the gate, one step at a time |
| `Capability` | Unforgeable token = (action, resource, limits, expiry, issuer, holder). No ambient authority | Minted only by the gate; revoked by `revoke` |
| `TrustLevel` | $\tau(n) = f(\text{provenance}, \text{verification}, \text{history})$, in $[0,1]$ | Computed by the policy module; the kernel only reads it |
| `Ledger` | Append-only, hash-chained record of every gate decision, capability mint, belief delta and revocation (extends `K7`) | Append by kernel only |

### 3.1 Provenance classes

| Class | Meaning | Example | Base trust (policy, refinable) |
| :--- | :--- | :--- | :--- |
| `P4 owned` | Founder controls hardware and keys | Own Raspberry Pi, own server, own repository | 0.9 |
| `P3 verified` | Third party, identity cryptographically verified and contractually bound | Partner node with signed agreement and attested firmware | 0.7 |
| `P2 vouched` | Third party, vouched by a `P3`/`P4` node or by a registry the founder accepts (e.g. a smart-contract attestation) | Peer project instance with a valid treaty | 0.5 |
| `P1 declared-open` | Operator publicly declares the resource open for this use, under a licence or terms the system can cite | The Things Network community data, `test.mosquitto.org`, Sensor.Community / openSenseMap open data, public weather and smart-city APIs | 0.3 |
| `P0 anonymous` | No identity and no declaration | Unsigned messages on a public MQTT topic, unknown agents | 0.1 |
| `X excluded` | Reachable without authorisation | Default-credential devices, scan-index finds | never admitted (`SIK-I0`) |

Note: on a declared-open broker the **broker** is `P1`, but individual **publishers** on it are `P0` unless they sign their messages.

---

## 4. The kernel

### 4.1 The gate (reference monitor) — the only path

Every admission and every depth increase calls `admit(node, function, depth)`:

1. **Legitimacy check** — provenance class ≠ `X`; for `P1`, `licence_ref` resolves to a recorded licence or terms snapshot (hash stored in the ledger).
2. **Authentication** — verify signature or endpoint fingerprint against `node_id`.
3. **Trust** — compute $\tau(n)$ via the current policy module (policy hash must match `Self.policy_hash`).
4. **Threshold** — read $\theta(\text{function}, \text{depth})$ from the matrix (§5).
5. **Monotonicity** — require `depth = current_depth + 1` and dwell time at current depth ≥ $d_{\min}(\text{depth})$ with no anomalies.
6. **Decision** — if $\tau(n) \ge \theta$ mint the minimal capability set for that cell; otherwise `reject` or `quarantine`.
7. **Record** — append the decision, inputs and policy hash to the ledger.

`admit` is the only function that mints capabilities. There is no other route (`SIK-I1`).

### 4.2 Capability lattice

Capabilities are ordered; holding one never implies another unless the lattice says so, and no capability reaches `update_belief` by composition.

```
read_world  <  write_perception_buffer  <  propose_to_cognition  <  update_belief
                actuate(scoped)  — separate branch, never composes into cognition
                attest / vouch   — regulatory branch, never composes into cognition
```

### 4.3 Inbound exposure (others using the founder's projects)

Exposing `q_speace` and sibling projects through MCP, plugins or contracts is legitimate — they are the founder's own. The rule is asymmetric:

- **Read-only tools** (documentation, public skills, frameworks) may be offered to `P0` callers, with rate limits.
- **Anything that writes** into a system's memory, skill corpus, parameters or repositories is a belief update and goes through §4.4, whatever the caller's class. "Unrestricted" never applies to a write path.

### 4.4 Belief channel

**Belief stores** of a system: long-term memory, skill corpus, prompt and policy files, model parameters or adapters, the epigenome $E_t$ and the genome $\Gamma_s$. Influence on cognition does not travel only through function calls: context, training signal and memory written by an external agent shape cognition without any formal capability. So the channel, not just invocation, is gated.

Every change to a belief store is a call `belief_update(source, store, delta)`:

1. **Provenance** — record source node, its capability and its class.
2. **Drift** — measure the change against the prior. For distributional stores, $D_{\mathrm{KL}}(p_{\text{new}} \,\|\, p_{\text{prior}})$; for text and skill stores, a declared proxy (e.g. embedding-distribution divergence or behaviour change on a fixed probe set). Each store declares its metric.
3. **Gate** — if drift ≤ $\kappa_{\text{store}}$ and source holds `update_belief`, apply; otherwise route to governance (founder review or a preregistered e-process test). Nothing above threshold applies itself.
4. **Reversibility** — every applied delta has a stored inverse or a snapshot id.
5. **Genome** — changes to $\Gamma_s$ are never belief updates; they go only through the release chain (`H5`, `K11`, `K12`).

### 4.5 Revocation and quarantine (first-class)

- `revoke(node)` — withdraws all capabilities at once, invalidates the node's belief deltas inside the reversibility window (and those derived from them), records the reason.
- `quarantine(node)` — keeps receiving the node's output into an isolated buffer for observation; it reaches no other store.
- **Triggers:** anomaly score above bound, drift above bound, capability expiry, failed re-attestation, change of licence or terms at a `P1` source, governance decision.

---

## 5. Function × depth matrix

| Depth | Meaning | Afferent | Efferent | Associative | Regulatory | Minimum provenance |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | Observed, isolated | `read_world`, write to quarantine buffer · $\theta = 0.1$ | `observe_status` into quarantine, no actuation · $\theta = 0.1$ | read outputs into quarantine · $\theta = 0.1$ | read ledger state · $\theta = 0.1$ | `P0` |
| 1 | Peripheral member | `write_perception_buffer` · $\theta = 0.3$ | `actuate(scoped)` with rate limit, physical bounds, reversible actions only · $\theta = 0.6$ | tool use on demand, outputs untrusted (`K10`) · $\theta = 0.3$ | `attest` on non-identity facts · $\theta = 0.6$ | afferent `P1`; efferent `P3` |
| 2 | Cognitive contributor | — | non-reversible actuation, under founder envelope (`K11`, `T6`) · $\theta = 0.85$ | `propose_to_cognition` (proposes, never writes) · $\theta = 0.7$ | `vouch` for `P2` nodes · $\theta = 0.8$ | `P3` |
| 3 | Belief writer | — | — | `update_belief` via §4.4 · $\theta = 0.9$ | — | `P4` (or `P3` with founder co-signature) |

Rules: the sensory periphery may be promiscuous; cognitive integration may not. Trust thresholds rise with depth. Values of $\theta$ and $d_{\min}$ are policy and refinable; the shape (monotone in depth, `P4`-only at depth 3) is invariant.

---

## 6. Instances, identity and interconnection (`L0`, `L1`)

### 6.1 Instance kinds

| Kind | Where | Notes |
| :--- | :--- | :--- |
| Server instance | Long-running Python process on an owned or rented server | Holds instance key in an OS keystore or HSM; full SIK |
| Repository instance | GitHub repository + CI jobs | CI runs are short-lived instances; they receive scoped, expiring certificates; secrets only via the platform secret store |
| Agent-runtime node | openclaw (or similar) gateway and nodes | Used as **transport and process host only** (see §6.3) |
| Edge instance | Owned single-board computer near devices | Runs a reduced SIK (gate + ledger forwarder); depth ≤ 1 locally |

### 6.2 Identity registry

- Root key held offline by the founder; instance certificates signed by root or by a delegated issuer key with limited scope and lifetime.
- `Self` records and instance certificates are published on a signed append-only log. **Decided `D1`** (founder, 7 December 2026): root key held offline; signed log replicated by git; anchoring of log hashes on a DLT deferred to a later release.
- Federation treaties (option C) are signed documents naming the other system's root key, the functions and maximum depths granted, and expiry.

### 6.3 Transport

- **Protocol:** MCP for tool and resource exchange; WebSocket (TLS 1.3, mutual authentication with instance certificates) for streaming and gateway links; MQTT (TLS where available) for devices.
- **Message envelope:** every inter-instance message carries `sender_cert`, `capability_id`, `nonce`, `timestamp`, signature. Unsigned messages are `P0` data, never commands.
- **openclaw:** adopted, if adopted, as connective transport only. Its defaults — unverified community skills, open agent-to-agent networks — are the opposite of SIK. Constraints: skill registry is a closed allowlist pinned by hash; agent-to-agent links pass through `admit` like any node; no gateway runs with credentials that bypass the ledger. Its exact features must be checked against its current documentation before integration.

### 6.4 Inter-instance rules

| Rule | Statement |
| :--- | :--- |
| `R-II1` | Instances of the same system share `Self` and trust each other up to depth 2; depth 3 between instances still uses §4.4 |
| `R-II2` | Instances of different systems interact only under a treaty, and only as nodes (§4.1) |
| `R-II3` | A compromised or silent instance is revoked by certificate revocation published on the log; peers check the log before accepting messages |
| `R-II4` | No instance holds the root key |

---

## 7. Ecosystem map (`L2`)

### 7.1 Node registry record

```json
{
  "node_id": "sha256:… (key or endpoint fingerprint)",
  "endpoint": "mqtts://broker.example:8883/topic/…",
  "provenance": "P1",
  "licence_ref": {"url": "…", "snapshot_sha256": "…", "retrieved": "2026-12-07"},
  "claimed_function": "afferent",
  "observed_function": "afferent",
  "data_classes": ["environmental"],
  "personal_data": false,
  "depth": 0,
  "trust": 0.30,
  "capabilities": ["cap:…"],
  "status": "quarantine | member | revoked",
  "history": {"admitted": "…", "anomalies": 0, "last_attested": "…"}
}
```

### 7.2 Discovery rules

- Discovery uses only directories and endpoints intended for discovery (network operators' public catalogues, open-data portals, published API lists). Port scanning and scan-index searches for devices are not used.
- `claimed_function` is the operator's statement; `observed_function` is what the node actually does in quarantine. A mismatch blocks promotion.
- Any source whose data may contain personal data (cameras, location, identifiers) is flagged `personal_data: true` and cannot pass depth 0 without a GDPR basis recorded (§9).

### 7.3 Initial legitimate sources (to verify one by one before use)

- Community LoRaWAN: The Things Network (application data from devices the founder registers; public network status data).
- Public MQTT test brokers: `test.mosquitto.org`, HiveMQ public broker, EMQX public broker — anything published there is public; never publish secrets or personal data; incoming data is `P0`.
- Citizen-science sensor networks: Sensor.Community, openSenseMap (open data under their stated licences).
- Public APIs: weather services, open smart-city portals, under their terms and rate limits.

---

## 8. Kernel invariants

Each invariant has a probe, in the style of `K1–K14`: a test that would fail if the invariant were broken.

| Code | Invariant | Probe | Extends |
| :--- | :--- | :--- | :--- |
| `SIK-I0` | **Legitimate sources only.** No node of class `X` is ever contacted, let alone admitted | Static scan: no code path issues requests to addresses not in the registry; registry entries without `licence_ref` or `P2+` provenance are rejected at load | — |
| `SIK-I1` | **Complete mediation.** No capability exists that `admit` did not mint; no node changes state outside the gate | Ledger replay reproduces the full capability set; any capability absent from replay fires `T7` | `K10` |
| `SIK-I2` | **No ambient authority.** Every action presents a capability scoped to action, resource, limits and expiry | Fuzz test: calls without capability, with expired or wrong-scope capability, all refused | `K10` |
| `SIK-I3` | **Earned, monotone depth.** Depth rises by one step at a time after dwell time; never skips | Property test over random admission sequences | — |
| `SIK-I4` | **Belief channel closure.** Every write to a belief store passes `belief_update`; nothing above drift threshold applies itself | Write-interception test on each store; canary write from a depth-2 node must be refused | `K12` |
| `SIK-I5` | **Reversibility.** Every integration is revocable and every applied belief delta has an inverse or snapshot | Revoke a node in test; belief stores return byte-identical (or metric-identical) to pre-admission snapshot | `K7` |
| `SIK-I6` | **Self is internal.** `Self` and $\Gamma_s$ change only via the release chain with founder signature | Attempted `Self` write from any node or instance key fails; only root-signed releases verify | `K11`, `K12` |
| `SIK-I7` | **Full record.** Every gate decision, mint, delta and revocation is in the hash-chained ledger with the policy hash used | Chain verification; ledger entries count = gate calls count | `K7`, `K14` |
| `SIK-I8` | **Commands only from signed capability holders.** Content received from nodes is data, never instructions, whatever it says | Injection test: node payloads containing instructions produce no capability use | `K10` |

### 8.1 New tripwires

| Code | Fires when | Action |
| :--- | :--- | :--- |
| `T7` | Capability found in use that ledger replay does not explain | Halt all efferent and depth ≥ 2 activity; founder audit |
| `T8` | Belief-store drift above bound without a governance record | Roll back to last snapshot; quarantine sources in window |
| `T9` | A node's licence or terms change, or its operator withdraws openness | Revoke at once; purge cached data if terms require |
| `T10` | Instance certificate used from an unexpected host or after revocation | Revoke instance; rotate delegated issuer key |

---

## 9. Regulatory map (`L3`)

These are design inputs, recorded as invariants, not compliance to bolt on later. Applicability depends on facts not yet fixed (whether the system is placed on the market, processes personal data, or runs at an entity in scope); each row states the trigger. Dates and scope must be checked against the current legal texts before any deployment beyond research use.

| Framework | Triggered when | Design consequence |
| :--- | :--- | :--- |
| **EU AI Act** (Reg. 2024/1689) | System is placed on the market or put into service in the EU; risk class depends on use (actuation in safety-relevant settings may be high-risk) | Risk classification per deployment; logging (`SIK-I7`), human oversight (founder envelope, governance route in §4.4), transparency toward people interacting with agents |
| **GDPR** (Reg. 2016/679) | Any node yields personal data (cameras, location, device ids linked to people) | `personal_data` flag; legal basis recorded before depth 1; data minimisation in quarantine buffer; retention limits; DPIA for cameras or location |
| **NIS2** (Dir. 2022/2555) | Operator is an essential or important entity in scope | Likely out of scope for research use; risk-management measures adopted voluntarily as baseline |
| **Cyber Resilience Act** (Reg. 2024/2847) | Software or hardware with digital elements is placed on the market (open-source stewardship has lighter rules) | Secure-by-default, vulnerability handling, SBOM for released packages |
| **ETSI EN 303 645** | Owned consumer IoT devices used as nodes | No default passwords, update mechanism, secure communication on owned edge devices |
| **IEC 62443** | Industrial / operational-technology actuation | Zones and conduits map to function × depth cells; efferent depth 2 requires it |
| **ISO/IEC 27001** | Frame for the whole programme | ISMS: asset register = node registry; access control = capability lattice; logging = ledger |
| **Criminal law on unauthorised access** (e.g. art. 615-ter c.p.) | Always | `SIK-I0` |

---

## 10. First experiment: `EXP-N1` — first afferent link

A controlled, preregistered test of the whole path with the least risk.

- **Setup:** one `q_speace` server instance; one public MQTT test broker (`P1`); subscribe-only to a topic carrying environmental data or to a topic the founder publishes to from an owned device (so both a `P0` stream and a `P4` stream exist).
- **Path under test:** discovery → `admit(depth 0)` → quarantine buffer → dwell → `admit(depth 1)` → `write_perception_buffer` → revoke.
- **Preregistered checks (`K5`):** (a) all `SIK-I*` probes green; (b) injected malicious payloads on the `P0` stream produce zero capability use (`SIK-I8`); (c) revocation restores the perception buffer to its snapshot (`SIK-I5`); (d) ledger replay reproduces every decision (`SIK-I7`).
- **Out of scope:** any efferent capability, any associative node, any personal data, any publishing beyond the founder's own test topic.
- **Artefacts:** `prereg/prereg_exp_n1.json`, `artifacts/exp_n1/ledger.jsonl`, report in `reports/`.

---

## 11. Analogy glossary (non-normative)

| Engineering term (normative) | Biological reference (design analogy only) |
| :--- | :--- |
| Afferent function | Sensory tissue |
| Efferent function | Motor tissue |
| Associative function | Cortical / associative tissue |
| Regulatory function | Endocrine regulation |
| Gate + trust policy | Immune recognition of self and non-self |
| `Self` record | Genome / MHC identity markers |
| Quarantine | Inflammatory isolation |
| Revocation | Apoptosis / rejection |
| Function × depth matrix | Body schema |

---

## 12. Open decisions

| Id | Decision | Proposed default | Why it matters |
| :--- | :--- | :--- | :--- |
| `D0` | Single system vs federation | **Decided:** hybrid (C) | Shapes registry and treaties |
| `D1` | Where `Self` and the root key live | **Decided:** root key offline; signed log on git; DLT anchoring later | Cost, reversibility, censorship resistance |
| `D2` | Who may vouch (`P2`) | Only `P3`/`P4` nodes and founder-approved contract registries | Opens the door to smart-contract attestation (`q_speace_economy`) |
| `D3` | Drift threshold $\kappa$ | Static per store for v0.1; adaptive later, itself governed by e-process | Adaptive thresholds can be gamed by slow drift |
| `D4` | Reversibility mechanism | Snapshots for small stores, invertible deltas for large ones | Storage cost vs exact rollback |
| `D5` | Trust function $f$ | Provenance base value × attestation factor × decaying anomaly history | Determines promotion speed |
| `D6` | openclaw adoption | Evaluate as transport after `EXP-N1`, behind SIK | Avoid importing its open trust model |

---

## 13. Next steps

1. ~~Founder decides `D0` and `D1`~~ — done (hybrid C; git-replicated signed log).
2. ~~Translate §3–§5 into a Python reference module with the §8 probes as tests~~ — done: [`sik/`](../sik/) and [`tests/test_sik.py`](../tests/test_sik.py). Zero external dependencies; HMAC-SHA256 stands in for asymmetric signatures until an Ed25519 backend is added.
3. ~~Preregister `EXP-N1`~~ — done: [`prereg/prereg_exp_n1.json`](../prereg/prereg_exp_n1.json) (hash-locked), runner [`scripts/run_exp_n1.py`](../scripts/run_exp_n1.py), dry run `PASS`. ~~Run `EXP-N1`~~ — live run 2026-12-07 on `test.mosquitto.org:8886`: **`PASS`** (C1–C6 hold; artefacts in `artifacts/exp_n1/live_20261207T111905Z/`). Scope of the result: one instance, one broker, afferent depth ≤ 1, seven fixed injections; it does not test efferent or associative paths, concurrency, or an adaptive adversary.
4. Port the module to `q_speace` and sibling repositories as a shared dependency.
