import ctypes, os

print('=== Vanilla Houdini 22 process - missing modules omni_usd_resolver needs ===')
deps = [
    'omniclient.dll',
    'carb.dll',
    'python311.dll',
    'hboost_python311-mt-x64.dll',
    'libpxr_ar.dll',
    'tbb.dll',
    'libpxr_usd.dll',
    'libpxr_tf.dll',
]
for d in deps:
    try:
        h = ctypes.CDLL(d)
        print('  %-40s  OK (handle=%d)' % (d, h._handle or 0))
    except OSError as e:
        code = getattr(e, 'winerror', None)
        msg = getattr(e, 'strerror', str(e))
        print('  %-40s  FAIL (winerror=%s: %s)' % (d, code, msg))

print()
print('=== Now add omni resolver release dir to PATH and retry omni_usd_resolver.dll ===')
resolver_dir = r'C:\Users\xushaojun\Documents\houdini-connector-22\_build\target-deps\omni_usd_resolver\release'
os.environ['PATH'] = resolver_dir + ';' + os.environ.get('PATH','')
try:
    h = ctypes.CDLL(resolver_dir + r'\omni_usd_resolver.dll')
    print('  omni_usd_resolver.dll  OK (handle=%d)' % (h._handle or 0))
except OSError as e:
    code = getattr(e, 'winerror', None)
    msg = getattr(e, 'strerror', str(e))
    print('  omni_usd_resolver.dll  FAIL (winerror=%s: %s)' % (code, msg))
