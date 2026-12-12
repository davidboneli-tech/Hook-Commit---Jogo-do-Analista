"""Memória do Chrome de medição por processo (privada e working set) e, opcionalmente, o dump do memory-infra.
uso: python memoria.py               → uma linha por processo + total
     python memoria.py dump saida.json → dump detalhado (partition_alloc, v8, web_cache...) do processo de cada aba
     python memoria.py resumo saida.json"""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp

def processos():
    ws = cdp.navegador()
    ps = ws.call('SystemInfo.getProcessInfo')['result']['processInfo']
    ids = ','.join(str(p['id']) for p in ps)
    out = subprocess.run(['powershell', '-NoProfile', '-Command', "Get-Process -Id %s -ErrorAction SilentlyContinue | ForEach-Object { '{0} {1} {2}' -f $_.Id,[int]($_.PrivateMemorySize64/1MB),[int]($_.WorkingSet64/1MB) }" % ids], capture_output=True, text=True).stdout
    mem = {int(l.split()[0]): (int(l.split()[1]), int(l.split()[2])) for l in out.split('\n') if l.strip()}
    return [(p['type'], p['id']) + mem.get(p['id'], (0, 0)) for p in ps]


def dump(saida):
    ws = cdp.navegador()
    ws.call('Tracing.start', {'traceConfig': {'includedCategories': ['disabled-by-default-memory-infra'], 'excludedCategories': ['*'], 'memoryDumpConfig': {'triggers': []}}, 'transferMode': 'ReportEvents'})
    time.sleep(1)
    ws.call('Tracing.requestMemoryDump', {'deterministic': True, 'levelOfDetail': 'detailed'})
    ws.n += 1; i = ws.n; ws.send({'id': i, 'method': 'Tracing.end'})
    evs = []
    while True:
        o = json.loads(ws.recv())
        if o.get('method') == 'Tracing.dataCollected': evs += o['params']['value']
        if o.get('method') == 'Tracing.tracingComplete': break
    json.dump(evs, open(saida, 'w'))


def resumo(arq):
    evs = json.load(open(arq))
    for e in evs:
        if e.get('ph') != 'v': continue
        A = e['args']['dumps'].get('allocators', {})
        def sz(k):
            a = A.get(k, {}).get('attrs', {}).get('size', {}); return int(a.get('value', '0'), 16) / 1e6 if a else 0
        chaves = ['partition_alloc/partitions/array_buffer', 'partition_alloc/partitions/buffer', 'partition_alloc/partitions/fast_malloc',
                  'partition_alloc/partitions/layout', 'v8', 'web_cache', 'web_cache/Script_resources', 'malloc', 'gpu', 'webgl', 'blink_gc']
        tot = sz('partition_alloc') + sz('v8') + sz('malloc')
        if tot < 20: continue
        print('pid', e['pid'], ' '.join('%s=%.0f' % (k.split('/')[-1], sz(k)) for k in chaves if sz(k) >= 1))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'dump':
        dump(sys.argv[2]); resumo(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == 'resumo':
        resumo(sys.argv[2])
    else:
        t = [0, 0]
        for tipo, pid, pv, wsz in sorted(processos(), key=lambda x: -x[2]):
            if pv >= 20: print('%-10s %6d privado %5d MB  ws %5d MB' % (tipo[:10], pid, pv, wsz))
            t[0] += pv; t[1] += wsz
        print('TOTAL privado %d MB  ws %d MB' % tuple(t))
