from workers import asgi

from main import app

# Adapt the existing FastAPI application to Cloudflare Workers' ASGI runtime.
Default = asgi.entrypoint(app)
