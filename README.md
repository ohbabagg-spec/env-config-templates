# Env & Config Templates

[![Docker](https://img.shields.io/badge/Docker-non--root%20hardened-2496ED?logo=docker&logoColor=white)](#included-files)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-blue)](#env-drift-checker)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Battle-tested starter config files every project needs — `.editorconfig`, hardened non-root multi-stage Dockerfiles for Python & Node.js, `.env.example`, and a **zero-dependency `.env` drift checker** that verifies required keys exist *without ever printing secret values*.

---

## Included Files

| File | Purpose |
| --- | --- |
| `.editorconfig` | Consistent indentation, line endings, and charset across IDEs |
| `.env.example` | Clean template for web/API/AI projects |
| `Dockerfile.python` | Slim, non-root Python container template |
| `Dockerfile.node` | Multi-stage, non-root Node.js production container template |
| `check_env.py` | Verifies `.env` has every key listed in `.env.example` (never prints secret values) |

## Env Drift Checker

```bash
python check_env.py --example .env.example --env .env
```

Exits with code `1` in CI or startup scripts if any required variable is missing or empty.

## License

Released under the [MIT License](LICENSE).
