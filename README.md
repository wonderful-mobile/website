# Wonderful Mobile Website

[Website](https://wonderful-mobile.github.io/website/) · [Documentation](https://wonderful-mobile-docs.techtransthai.org/) · [Docs mirror](https://wonderful-mobile.github.io/docs/)

Pushes to `main` deploy to GitHub Pages via Actions. The existing Woodpecker configuration targets the Caddy host when its integration is active. The Pages workflow sets `SITE_URL` for the project path. Use relative page and asset links so both deployments work. The preferred URLs above are used for canonical links.

Landing pages, per-device feature highlights, Wonderful Kernel Manager overview,
and interactive download wizard for the Wonderful Mobile Project.

Documentation lives in a separate repository:
[wonderful-mobile/docs](https://github.com/wonderful-mobile/docs).

## Requirements

Only `mkdocs` and `pymdown-extensions` (or `nix-shell` via [`shell.nix`](shell.nix)).

## Running locally

```bash
git clone https://github.com/wonderful-mobile/website.git
cd website/

# Serve locally (point DOCS_URL at a local docs checkout if previewing both)
mkdocs serve -a 127.0.0.1:8001

# Strict production build
mkdocs build --strict
```

With Nix:

```bash
nix-shell --run "mkdocs build --strict"
```

Links written as `@docs/...` in pages point to `DOCS_URL`
(default: `https://wonderful-mobile-docs.techtransthai.org/`).

Use `@guides/` for the newer articles on the docs mirror. Change `GUIDES_URL` once the primary docs host has the same pages. Keep the trailing slash on both URLs.

## Adding a device

1. Add the device entry (optimizations, Wonderful Kernel Manager support status,
   and download links) to `pages/assets/devices.json`.
   Include the release tag, UTC date and SHA-256 for each file. Run
   `python3 tools/check-downloads.py` to check the corresponding OTA manifests.
   For devices with multiple Linux lines, set `kernel_lines` and mark only the
   line that matches the published ZIPs as available.
2. Add the device card and feature summary in `pages/wonderful-kernel.md` and the
   manager matrix in `pages/wonderful-manager.md`.
3. Add its full documentation page in
   [wonderful-mobile/docs](https://github.com/wonderful-mobile/docs).

## License

Licensed under CC BY-SA 4.0, see [LICENSE](LICENSE).
