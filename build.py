#!/usr/bin/env python3
"""Build index.html from src.html: fills the asset placeholders.

Usage: python3 build.py [outdir]
  Reads src.html, writes index.html next to it (or into outdir).
Placeholders:
  <!--__STRIP_PRELOAD__-->  -> preload for the mobile strip image
  __LOGO__                  -> assets/logo.webp
  __PH_GOLD__               -> assets/perfume-golden-smoke-woman.webp
  __PH_SPRAY__              -> assets/perfume-spray-light-rays.webp
  __PH_SSPRAY__             -> assets/strip-spray-360.webp
"""
import io, os, sys

here = os.path.dirname(os.path.abspath(__file__))
outdir = sys.argv[1] if len(sys.argv) > 1 else here
src = os.path.join(here, 'src.html')
out = os.path.join(outdir, 'index.html')

html = io.open(src, encoding='utf-8').read()
reps = [
    ('<!--__STRIP_PRELOAD__-->',
     '<link rel="preload" as="image" href="assets/strip-spray-360.webp" media="(max-width:639px)">'),
    ('__PH_SSPRAY__', 'assets/strip-spray-360.webp'),
    ('__PH_SPRAY__', 'assets/perfume-spray-light-rays.webp'),
    ('__PH_GOLD__', 'assets/perfume-golden-smoke-woman.webp'),
    ('__LOGO__', 'assets/logo.webp'),
]
for a, b in reps:
    html = html.replace(a, b)

left = [t for t in ('__LOGO__', '__PH_GOLD__', '__PH_SPRAY__', '__PH_SSPRAY__', '__STRIP_PRELOAD__') if t in html]
if left:
    sys.exit('unreplaced placeholders: %s' % left)

io.open(out, 'w', encoding='utf-8').write(html)
print('wrote %s (%d bytes)' % (out, len(html.encode('utf-8'))))
