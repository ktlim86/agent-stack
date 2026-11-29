# Sandbox Environment Specification (`env.md`)

- **Recorded At:** `<YYYY-MM-DD HH:MM UTC>`
- **Execution Mode:** `Cloud Sandbox (Default)`
- **Git Branch:** `research/<YYYY-MM-DD>-<topic-slug>`

## 1. Runtime & Package Manager & Libraries
- **OS / Platform:** `<e.g., Linux x86_64 cloud container>`
- **Python Version:** `<output of python --version>`
- **uv Version:** `<output of uv --version>`
- **Virtual Environment:** `.venv` managed via `uv` (`pyproject.toml` + `uv.lock`)
- **Libraries installed** - Refer to `pyproject.toml` or `requirements.txt`.

## 2. Market Data Sources & Constraints
- **Primary Data Feed:** `<e.g., Yahoo Finance via yfinance / EODHD API / local sandbox cache>`
- **API Keys / Env Vars Required:** `<e.g., None (public endpoint) or EODHD_API_KEY (set in sandbox env)> or refer to .env`
- **Known Limitations:** `<e.g., Daily OHLCV only; adjusted close used for total-return approximation>`
