# TremShop

A small Flask storefront API (catalog, cart, pricing, reports, partner status)
with a lightweight jQuery frontend bundle.

> **Intentionally vulnerable.** This repository is a scan target for security
> tooling demos. Do not deploy it. All credentials in it are randomly generated
> throwaway values that grant access to nothing.

## Layout

| Path | What |
|------|------|
| `app/` | Flask blueprints |
| `wsgi.py` | Entrypoint |
| `requirements.txt` | Python dependencies (pinned) |
| `frontend/` | npm manifest + lockfile |
| `Dockerfile`, `deploy/k8s/` | Container + Kubernetes manifests |
| `sbom/tremshop-sbom.cdx.json` | CycloneDX 1.7 SBOM of the dependency tree |

## SBOM

`sbom/tremshop-sbom.cdx.json` was generated with Trivy:

```sh
trivy fs --format cyclonedx --output sbom/tremshop-sbom.cdx.json .
```

Regenerate it after changing `requirements.txt` or `frontend/package-lock.json`.

See `DEMO_GUIDE.md` for the expected scan results.
