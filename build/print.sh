#!/usr/bin/env bash
# Maakt de cv-PDF's uit build/out/cv-*.html met playwright-cli.
# Stap 1:  python -I build/make_cv.py            (schrijft build/out/cv-*.html en qr/)
# Stap 2:  python -m http.server 8765 --bind 127.0.0.1 --directory .   (in een ander venster laten draaien)
# Stap 3:  bash build/print.sh
cd "$(dirname "$0")/.."
HERE="$(pwd -W 2>/dev/null || pwd)"
for l in nl en de; do
  playwright-cli open "http://127.0.0.1:8765/build/out/cv-$l.html" >/dev/null 2>&1; sleep 2
  playwright-cli pdf --filename="$HERE/cv/juul-sanders-cv-$l.pdf" >/dev/null 2>&1
  playwright-cli close >/dev/null 2>&1
  ls -la "cv/juul-sanders-cv-$l.pdf"
done
