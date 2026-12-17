# PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md

> How Pro is sold, proved, restored, renewed and expired — designed for an
> app that holds **no payment secrets** and (per the selected network
> architecture, Option A) ships **without the INTERNET permission** in the
> MVP. Created in Phase 0.1 to close finding F-010 (the v1 foundation had
> no entitlement design at all, and a one-line "Razorpay subscriptions"
> note that contradicted the offline architecture).

## 1. Constraints that shape the design

1. **No mandatory account.** Users buy and use Pro without registering.
2. **The app never holds a payment-gateway secret.** Anything inside an
   APK must be treated as public; only a **public verification key**
   ships in the app.
3. **The app has no network permission (Option A).** Payment happens in
   the browser; proof of payment travels back as a signed, offline-
   verifiable **licence key**.
4. **A static website or a locally stored flag is not proof of payment**
   (owner directive). The licence is an **Ed25519-signed statement from
   the seller's backend**, produced only after the payment gateway's
   webhook confirms payment server-side.
5. **Expiry never locks data** (product law, D-010): the ledger, history
   and export remain free forever; a lapsed licence pauses Pro surfaces
   only.

## 2. The licence (entitlement token)

A licence key is a compact, base64-encoded payload + Ed25519 signature:

```text
payload  = {
  "v": 1,                    # licence format version
  "kid": "rr-2027-01",       # signing key id (rotation support)
  "plan": "pro-annual",      # "pro-annual" | "pro-founder"
  "order": "order_XY27...",  # gateway order id (proof-of-purchase link)
  "issued_at": 1797648000,  # UTC seconds
  "expires_at": 1829184000,  # UTC seconds; ABSENT for founder (lifetime)
  "device": "8f3c..."       # optional device code (see §6)
}
licence  = base64(payload) || "." || base64(ed25519_sign(payload))
```

- The app ships a **set of trusted public keys** (key id → public key).
  Rotation: new orders sign with a new key id; old keys stay trusted until
  all their licences have naturally expired, then are dropped in an app
  update. Compromise of the signing key is recoverable via rotation —
  compromise of a gateway secret inside the APK would not be.
- Verification is **offline and instant** (Ed25519 verify on-device).
- The signature, not the file's presence, is the proof; copying a licence
  to another device without the right device binding is a deliberate
  business tolerance decision (§6).

## 3. Payment sequence (browser checkout)

```mermaid
sequenceDiagram
    participant U as User's phone
    participant A as Richy Rich app (no network)
    participant B as Browser
    participant W as Website (static + checkout)
    participant R as Razorpay
    participant S as Signing backend (serverless)
    U->>A: open Pro screen
    A->>U: "Continue to secure checkout" (deep link) + optional device code
    U->>B: opens https://…/pro?plan=yearly&device=8f3c…
    B->>W: load checkout page
    W->>R: create order (server-side key, never in the app)
    U->>R: pays by UPI/card/netbanking
    R->>S: webhook: payment.captured (order, amount, plan)
    S->>S: verify webhook signature, check amount/plan
    S->>B: render licence key + QR (also emailed if provided)
    U->>A: types/pastes the key (or scans the QR with the camera)
    A->>A: verify Ed25519 signature offline, store licence, unlock Pro
```

- The website is static hosting + the gateway's hosted checkout; the
  **only** backend is a small serverless function that receives the
  payment webhook, verifies it with the gateway's signing secret
  (server-side only), and returns the signed licence. This is the
  **minimal backend** — no database of users, no accounts, no financial
  data stored (the function logs order ids only).
- QR scanning uses the camera (a runtime permission, off by default,
  unrelated to network); typing the key always works without any
  permission.

## 4. Entitlement state machine (on-device)

```mermaid
stateDiagram-v2
    [*] --> Unlicensed: no valid licence stored
    Unlicensed --> Active: licence installed + signature valid
    Active --> ExpiringSoon: 30 days before expires_at (local reminder)
    ExpiringSoon --> Active: renewed (new licence installed)
    ExpiringSoon --> Expired: device clock passes expires_at
    Expired --> Active: renewed (new licence installed)
    Active --> Invalid: signature/key-id check fails after app update
    Invalid --> Active: updated licence accepted
    note right of Expired
        Data is NEVER locked. Pro surfaces
        pause; free core (ledger, history,
        export, backup) continues untouched.
    end note
```

**Clock manipulation policy (trust-max).** The licence's `issued_at` and
`expires_at` are signed, so they cannot be forged — but a device clock can
be wrong. The app stores the maximum UTC instant it has ever observed and
compares expiry against `max(device_clock, last_seen)`. A clock set
backwards beyond 48 h shows a warning ("your device clock looks wrong")
but **keeps Pro active** — never punish a paying customer for a clock
problem; the worst case is a user gaining Pro days early, an accepted
tolerance for a ₹499 product.

## 5. Storage and transport

- The licence is stored in the app's private storage, wrapped by the same
  at-rest encryption as other app data (`SECURITY_ARCHITECTURE.md` § 2);
  it contains **no personal data** (no name, email or phone number).
- Backups include the licence (it is data the user owns); restoring on a
  new device keeps Pro working.
- A lapsed licence never deletes anything — it only returns Pro surfaces
  to their free state.

## 6. Devices, reinstall, revocation, piracy — the honest positions

| Question | Position |
| --- | --- |
| Device change? | The licence is **not device-bound by default** (no phone-home possible). Optionally the buyer supplies the app's device code at checkout; the licence then carries it and other devices reject it. |
| Multiple devices? | One licence is meant for one person's devices. Without a server there is no enforcement — this is a stated tolerance, not an oversight. |
| Reinstall? | The licence survives in backups; the purchase page also re-issues a licence for a known order id (gateway-verified) — no account needed. |
| Refunds? | The gateway processes the refund; the licence order id is added to a **revocation list published on the website** (a plain, signed JSON file the user can import with the same "verify licence" flow, and which the app applies when seen). Automated revocation without network is impossible — stated plainly. |
| Chargebacks? | Same as refunds: order id revoked on the public list; new purchases require a new order. |
| Piracy (key sharing)? | Accepted risk at this price point; the signed-key design makes forgery cryptographically impossible, which is the boundary that matters. If abuse grows, device-code binding becomes the default and the tolerance is revisited. |
| Lifetime plan liability? | The founder plan is capped and sold only while costs are near-zero (`MONETISATION.md` § 4); its licence omits `expires_at`. |

## 7. What each side never sees

| Party | Sees | Never sees |
| --- | --- | --- |
| The app | Public keys, licence payload, order id | Gateway secrets, the user's payment credentials, any server state |
| The website/signing function | Order id, amount, plan, device code (optional) | The user's financial data, ledger, identity beyond what the buyer volunteers |
| Razorpay | The payment, as normal | Anything about the app's data |

## 8. Economics sanity check (fees on ₹499 and ₹999)

At Razorpay's published pricing (2% platform fee + 18% GST on the fee,
`MONETISATION.md` § 3): a ₹499 order costs about ₹11.78 in fees → net
≈ ₹487.22; a ₹999 order costs about ₹23.58 → net ≈ ₹975.42. Payment
costs are therefore ~2.4% — the pricing model absorbs them without
change. (Exact arithmetic recomputed in the Phase 0.1 business review,
`../../docs/business/PRICING_STRATEGY.md`.)

## 9. Deferred items (explicit)

- **Auto-renewing subscriptions** (gateway mandates) are deferred: without
  network the app cannot receive a silent renewal; the MVP model is an
  **annual pass** with a local renewal reminder. Auto-renewal is revisited
  if/when Option B (declared network) is ever chosen.
- **Server-side device management** — deferred with the same rationale.
- **In-app checkout** — only if the owner later selects Option B.

## 10. Acceptance criteria (when implemented)

1. A forged or altered licence (any byte flipped) fails verification and
   changes nothing.
2. A licence from a rotated-out key id is rejected with a clear "update
   the app" message.
3. Expiry pauses exactly the Pro surfaces; ledger/history/export/backup
   continue — verified by E2E test.
4. A device clock set backwards 6 months does not extend Pro beyond the
   last observed instant; the warning is shown.
5. Refund → revocation-list import marks the licence inactive.
6. No branch of the payment flow requires the app to hold any secret —
   verified by the permission and dependency audit.
