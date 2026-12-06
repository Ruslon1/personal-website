# Deployment and launch evidence

## 1. Live HTTPS deployment on personal VPS (completed 06 Dec 2026)

- **Public HTTPS URL:** `https://ruslan.5-222-75-218.sslip.io/` (locales: `/`, `/kk/`, `/en/`)
- **Host:** Ubuntu 26.04 LTS VPS (`5.222.75.218`) running Caddy 2.6.2 with automatic Let's Encrypt TLS certificate and HTTP/2 + HTTP/3.
- **Resource isolation (systemd cgroup v2 drop-in `/etc/systemd/system/caddy.service.d/limits.conf`):**
  - `CPUQuota=20%` (max 0.20 of 1 vCPU core), `GOMAXPROCS=1`
  - `MemoryHigh=96M`, `MemoryMax=128M`, `MemorySwapMax=0`, `GOMEMLIMIT=96MiB` (live usage ~12 MB RAM)
  - `TasksMax=32`
- **Security & HTTP checks verified on live URL:**
  - HTTP `http://ruslan.5-222-75-218.sslip.io/` -> `308 Permanent Redirect` to HTTPS
  - `/`, `/kk/`, `/en/` -> `HTTP/2 200` with `content-type: text/html; charset=utf-8`, HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, and strict CSP in HTML
  - Unknown path `/nonexistent` -> `HTTP/2 404` serving custom multilingual `404.html`

## 2. InfinityFree deployment (if required strictly by course rubric)

The assignment slides specify free InfinityFree hosting (`YourName.freedev.app` or similar free subdomain). Because `site/` is 100% portable static HTML/CSS/JS (~320 KB total) with `.htaccess` included, uploading `InfinityFree_upload.zip` (contents of `site/`) into InfinityFree's `htdocs/` works without code changes:
1. Create a free InfinityFree account & subdomain (do not buy any paid plan or domain).
2. Upload the contents of `02_Source/site/` into `htdocs/` via File Manager or FTP.
3. Enable free SSL in the InfinityFree panel, update `site_url` in `content/profile.json` if desired, and verify `/`, `/kk/`, `/en/`.
