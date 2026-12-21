#!/usr/bin/env python3
import sys
import requests
from pathlib import Path

url = "https://d8j0ntlcm91z4.cloudfront.net/user_35lyfiSgSLvkrUZZbrEUDzPEpyK/hf_20261118_185319_2e69ea1a-2897-486f-93a4-9568773b7abc.png"
output_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test\G\shot-1.png"

try:
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'wb') as f:
        f.write(response.content)
    print(f"OK: saved to {output_path}, size={len(response.content)} bytes")
except Exception as e:
    print(f"ERROR: {e}")
    sys.exit(1)