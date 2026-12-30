#!/bin/sh
# Solo localhost: la demo non deve essere raggiungibile dalla rete locale.
cd "$(dirname "$0")" && echo "Neural Vault demo: http://127.0.0.1:8765" && python3 -m http.server 8765 --bind 127.0.0.1
