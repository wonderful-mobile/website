# Wonderful Mobile Website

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

## Adding a device

1. Add the device entry (optimizations, Wonderful Kernel Manager support status,
   and download links) to `pages/assets/devices.json`.
2. Add the device card and feature summary in `pages/wonderful-kernel.md` and the
   manager matrix in `pages/wonderful-manager.md`.
3. Add its full documentation page in
   [wonderful-mobile/docs](https://github.com/wonderful-mobile/docs).

## License

Licensed under CC BY-SA 4.0, see [LICENSE](LICENSE).
