"""Currency conversion with the free Frankfurter API (no API key needed)."""
import httpx

API = "https://api.frankfurter.dev/v1/latest"


def convert(amount: float, src: str, dst: str) -> float:
    src, dst = src.upper(), dst.upper()
    if src == dst:
        return round(amount, 2)
    r = httpx.get(API, params={"base": src, "symbols": dst}, timeout=10)
    r.raise_for_status()
    return round(amount * r.json()["rates"][dst], 2)
