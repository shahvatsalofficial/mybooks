@app.get("/v1/version")
def version() -> dict[str, str]:
    return {"service": "supportpulse", "version": app.version}
