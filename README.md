# Cloudflare Serverless Platform

A FastAPI application running as a Python Worker on Cloudflare Workers.

## Prerequisites

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- [Node.js](https://nodejs.org/) (required by Pywrangler)

## Run the Worker locally

Install the project dependencies and start the local Workers runtime:

```bash
uv sync --locked
uv run pywrangler dev
```

Pywrangler serves the Worker at <http://localhost:8787>.

- <http://localhost:8787/> — hello-world response
- <http://localhost:8787/health> — health check
- <http://localhost:8787/docs> — interactive API documentation

Stop the local server with `Ctrl+C`.

To run the FastAPI app directly, without the Workers runtime:

```bash
uv run uvicorn main:app --reload
```
