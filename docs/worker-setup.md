# Turn on instant lock and device-limited codes (Cloudflare Worker + KV)

The Worker is already deployed with the site (`worker/index.js`). Until you finish the 3 steps below it does nothing: every request goes straight to the static site. Free plan is enough (KV: 100,000 reads and 1,000 writes a day; a demo uses a tiny fraction).

## 1. Make the storage (2 minutes, in the Cloudflare dashboard)

1. Cloudflare dashboard, left menu: **Storage & databases**, then **Workers KV**.
2. **Create a namespace**, name it `termy-gate`.
3. Copy the **namespace ID** (a long string of letters and numbers). It is not a secret.
4. Send the ID to Claude, or put it in `wrangler.jsonc` yourself:

```jsonc
"kv_namespaces": [{ "binding": "GATE", "id": "PASTE_THE_ID_HERE" }]
```

Push to GitHub. The site redeploys with the binding.

## 2. Set your admin key (1 minute)

1. Make a long random string (a password manager can; 40 characters or more).
2. Dashboard: **Workers & Pages**, **termy**, **Settings**, **Variables and Secrets**, **Add**, type **Secret**, name `ADMIN_KEY`, paste it, **Deploy**.
3. Keep a copy in your password manager. Never put it in the project or in chat.

## 3. Connect HQ

Open `/hq` on the live site, then **Demo control**, then **4. Publishing**. Paste the admin key into "Worker admin key" and press Tab. The tag turns green: **Instant (Worker)**.

From then on:
- **Lock everyone out now** is instant: the server refuses every page, and open copies lock within about a minute.
- **Wiped** and **link expiry** are enforced by the server too, and installed copies get a service worker that deletes itself.
- **Invite codes** work on a set number of devices (1, 2, 3 or 5). A device is tied to a code by a cookie, so passing the link or code around stops working once the devices are used. **Reset** frees a code's devices. **Revoke** locks that code's devices at once.

## Honest limits

- KV is eventually consistent, so two devices redeeming the same code at the very same moment could both get in (rare, and only matters for the device limit).
- A person who clears cookies counts as a new device and needs a free slot. Reset it in HQ if a real tester gets stuck.
- Anyone can still open `/hq` (the page); nothing in it works without the admin key. Put Cloudflare Access (free for up to 50 people) in front of `/hq*` to hide it behind a login.
- If the Worker ever errors, it falls back to serving the static site, so the demo does not go down. That also means a Worker error would fail open (unlocked); the lock in the page itself still applies.

## Testing

- `node worker/worker.test.mjs`: 41 checks of the Worker logic, no account needed.
- `cd worker && npx wrangler dev -c wrangler.test.jsonc --local --port 8790 --var ADMIN_KEY:anything`: the real Workers runtime with a local KV, serving `deploy/site`.
