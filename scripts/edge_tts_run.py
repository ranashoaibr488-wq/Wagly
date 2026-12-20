import os, sys
# Make aiohttp/certifi use the system CA bundle provided in this environment
try:
    import certifi
    _ca = os.environ.get("SSL_CERT_FILE")
    if _ca:
        certifi.where = lambda: _ca
except Exception:
    pass
if "--proxy" not in sys.argv and os.environ.get("https_proxy"):
    sys.argv += ["--proxy", os.environ["https_proxy"]]
from edge_tts.cli import main
sys.exit(main())
