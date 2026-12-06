# Deployment & Launch

- **Live HTTPS URL:** `https://ruslan.5-222-75-218.sslip.io/` (`/`, `/kk/`, `/en/`)
- **Server & TLS:** Ubuntu 26.04 VPS (`5.222.75.218`), Caddy 2.6.2, automatic Let's Encrypt TLS, HTTP/2 & HTTP/3.
- **Resource Limits (`/etc/systemd/system/caddy.service.d/limits.conf`):** `CPUQuota=20%`, `GOMAXPROCS=1`, `MemoryHigh=96M`, `MemoryMax=128M`, `MemorySwapMax=0` (~12 MB live RAM), `TasksMax=32`.
- **Hosted Verification:** `HTTP -> HTTPS` `308` redirect; `200 OK` UTF-8 responses on all 3 locales; HSTS + `nosniff` + `X-Frame-Options: DENY`; custom `404.html` (`HTTP/2 404`).
- **InfinityFree Portability:** `InfinityFree_upload.zip` contains the pure static `site/` directory (~318 KB) with `.htaccess`, ready for `htdocs/` upload on any free InfinityFree subdomain (`*.freedev.app`).
