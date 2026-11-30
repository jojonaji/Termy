import os, sys, json, hashlib, ssl, urllib.request, time
ROOT = sys.argv[1]; NAME = sys.argv[2] if len(sys.argv) > 2 else 'termy-demo'
CTX = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
API = 'https://api.vercel.com'
def req(method, path, body=None, headers=None, raw=False):
    h = {'Authorization': 'Bearer proxy-injected'}; h.update(headers or {})
    data = body if raw else (json.dumps(body).encode() if body is not None else None)
    if not raw and body is not None: h['Content-Type'] = 'application/json'
    r = urllib.request.Request(API + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(r, context=CTX, timeout=120) as res: return res.status, json.loads(res.read() or b'{}')
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b'{}')
files = []
for d, _, fs in os.walk(ROOT):
    for f in fs:
        p = os.path.join(d, f); rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
        b = open(p, 'rb').read(); sha = hashlib.sha1(b).hexdigest()
        st, res = req('POST', '/v2/files', b, {'Content-Type': 'application/octet-stream', 'x-vercel-digest': sha, 'Content-Length': str(len(b))}, raw=True)
        if st not in (200, 201): print('upload failed', rel, st, res); sys.exit(1)
        files.append({'file': rel, 'sha': sha, 'size': len(b)})
print('uploaded', len(files), 'files')
st, dep = req('POST', '/v13/deployments?skipAutoDetectionConfirmation=1', {
    'name': NAME, 'files': files, 'target': 'production',
    'projectSettings': {'framework': None, 'buildCommand': None, 'installCommand': None, 'outputDirectory': None}})
if st not in (200, 201): print('deploy failed', st, dep); sys.exit(1)
did = dep['id']; print('deployment', did, dep.get('url'))
for _ in range(60):
    st, d = req('GET', '/v13/deployments/' + did)
    s = d.get('readyState') or d.get('status')
    if s in ('READY', 'ERROR', 'CANCELED'): break
    time.sleep(3)
print('state', s); print('aliases', d.get('alias'))
