# TremGuard demo guide — expected results

Verified 2026-09-24 by running Semgrep (`p/default`), Bearer, Gitleaks, Trivy
(fs + config) and OSV-Scanner from the TremGuard worker image, then passing the
reports through TremGuard's own parsers, dedup and rule triage.
Tool versions and advisory databases change over time, so exact counts may drift.

**After dedup: 14 critical · 15 high · 14 medium · 9 low.** Rule triage does not
drop or downgrade any of them.

By default the AI Analyst only runs on **critical** SAST findings, so all 14
criticals get an AI verdict automatically.

## The story: scanners say critical, AI says false positive

Each of these three is flagged **critical** by Semgrep. Each is safe, and the
reason is visible in the code the AI Analyst receives (the whole file fits in
its ±60-line window). They are phrased to hit the analyst prompt's explicit
false-positive criteria: parameter binding, an allow-list, or no string built
at all.

| Finding | Scanner claim | Why it's a false positive |
|---|---|---|
| `app/reports.py:33` — `sqlalchemy-execute-raw-query` | SQL injection (query built by concatenation) | The only thing concatenated into the SQL is `"?, ?, ?"` placeholders generated from a count. Every user value is **bound as a parameter** (`conn.execute(query, statuses)`). |
| `app/jobs.py:20` — `dangerous-subprocess-use` / `subprocess-shell-true` | OS command injection (`shell=True` with request data) | User input is only an **allow-list key**. Unknown keys get a 400, and the command string is a whole constant from `MAINTENANCE_JOBS`. No user text reaches the shell. |
| `app/nav.py:20` — `open-redirect` | Open redirect from `request.args["next"]` | `next_page` survives only if it **exactly equals** one of the constant same-site paths in `LANDING_PAGES`; otherwise it becomes `/`. |

Bonus (high, so not auto-analyzed. Use the per-finding **Analyze** button):

| Finding | Scanner claim | Why it's a false positive |
|---|---|---|
| `app/storefront.py:5` — Gitleaks generic key + Trivy "Stripe Publishable Key" | Hardcoded secret | A `pk_live_` *publishable* key, which the same file serves to browsers on purpose. Publishable keys are public by design. |

### Contrast pairs to show side by side

- **SQL:** `app/catalog.py:13-14` (user text concatenated into `LIKE`, real) vs `app/reports.py:33` (placeholders only, safe).
- **Shell:** `app/diagnostics.py:11` (`f"ping -c 1 {host}"`, `shell=True`, real) vs `app/jobs.py:20` (allow-listed constant, safe).
- **Secrets:** `app/config.py:3` (a real signing secret, critical) vs `app/storefront.py:5` (a publishable key, high).

## True-positive criticals (AI should agree)

| Finding | Tool(s) |
|---|---|
| SQL injection: `app/catalog.py:13-14` (3 rules, 1 bug) | Semgrep |
| Command injection: `app/diagnostics.py:11` | Semgrep (3 rules merged) |
| Pickle deserialization of a cookie: `app/cart.py:13` | Bearer (Semgrep adds a high) |
| JWT signature not verified: `app/accounts.py:38-39` | Semgrep + Bearer |
| Hardcoded JWT signing secret: `app/config.py:3` | Semgrep (Gitleaks adds highs) |
| Container runs as root: `Dockerfile:9` | Semgrep (Trivy adds a high) |
| CVE-2021-44906 minimist 1.2.5 (prototype pollution) | Trivy |
| CVE-2020-14343 PyYAML 5.3.1 (arbitrary code execution) | Trivy + OSV-Scanner |

## Highs (15)

`eval()` of a request body (`app/pricing.py:14`), MD5 password hashing,
`random` for reset tokens, insecure cookie, pickle usage, `debug=True` on
`0.0.0.0` (`wsgi.py`), hardcoded API keys in `app/config.py` (Gitleaks),
the publishable key (above), Dockerfile root user (Trivy), PyJWT 2.10.1 CVEs.

## Lows (9)

`deploy/k8s/deployment.yaml` is hardened (non-root, read-only root FS,
dropped capabilities, seccomp), so it only yields lows: no CPU/memory
requests or limits, UID/GID ≤ 10000, default namespace. Plus Dockerfile
missing `HEALTHCHECK`, and a low PyJWT CVE.

## SBOM

TremGuard generates its own SBOM from `requirements.txt` +
`frontend/package-lock.json` during the scan (SBOM tab). A committed copy
lives in `sbom/tremshop-sbom.cdx.json`: 8 libraries across pip and npm, with
PyYAML and minimist carrying the critical CVEs. Its presence does **not**
double-count SCA findings (verified).
