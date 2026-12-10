"""Print API routes from the running server's OpenAPI document."""
import httpx

spec = httpx.get("http://127.0.0.1:8000/openapi.json", timeout=30).json()
for path, item in sorted(spec["paths"].items()):
    if any(k in path for k in ("surrogate", "global-batches", "optimizations", "robustness", "simulations", "comparisons")):
        print(",".join(m.upper() for m in item), path)
