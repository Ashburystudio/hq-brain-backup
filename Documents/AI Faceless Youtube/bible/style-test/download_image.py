#!/usr/bin/env python3
"""
Download an image from a Higgsfield generation result URL and save it.
Usage: python download_image.py <url> <output_path>
"""
import sys
import requests
from pathlib import Path

def download_image(url: str, output_path: str) -> bool:
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"OK: saved to {output_path}")
        return True
    except Exception as e:
        print(f"ERROR downloading {url}: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python download_image.py <url> <output_path>")
        sys.exit(1)
    url = sys.argv[1]
    output_path = sys.argv[2]
    success = download_image(url, output_path)
    sys.exit(0 if success else 1)