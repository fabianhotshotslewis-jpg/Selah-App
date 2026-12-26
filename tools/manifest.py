"""Writes www/update.json: hashes of every file the app can update by itself, plus a fingerprint of the parts that need a new APK."""
import hashlib, json, os, sys
build, commit, repo = int(sys.argv[1]), sys.argv[2], sys.argv[3]
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
files, native = {}, hashlib.sha256()
def walk(d):
    for r, ds, fs in os.walk(d):
        ds.sort()
        for f in sorted(fs): yield os.path.join(r, f)
for p in walk('www'):
    rel = os.path.relpath(p, 'www').replace(os.sep, '/')
    if rel == 'update.json': continue
    if rel == 'app.html' or rel.endswith('.json'): files[rel] = h(p)
    else: native.update((rel + h(p)).encode())
for p in ['package.json', 'capacitor.config.json', *walk('assets'), *walk('signing')]:
    if os.path.isfile(p): native.update((p + h(p)).encode())
json.dump({'build': build, 'commit': commit, 'native': native.hexdigest()[:16],
           'apk': f'https://github.com/{repo}/releases/download/build-{build}/LCG-Study-Bible.apk', 'files': files},
          open('www/update.json', 'w'), separators=(',', ':'))
print(build, len(files), native.hexdigest()[:16])
