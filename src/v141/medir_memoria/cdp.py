"""Cliente CDP mínimo (sem bibliotecas) para medir a memória do jogo num Chrome headless.
1.4.1 · itens 4/20 do teste da 1.4.0 (memória do navegador), 07–10/12/2026.
uso: python cdp.py eval  <arquivo.js|-e expr> [--match X] [--port 9340]
     python cdp.py shot  saida.png [--match X]
     python cdp.py click x y | move x y | key Tecla | type texto | gc  [--match X]
     python cdp.py nova URL            (abre aba nova)
     python cdp.py btn "texto"         (clica no botão visível que começa com o texto)"""
import sys, json, socket, base64, os, struct, urllib.request
sys.stdout.reconfigure(encoding="utf-8")


def arg(n, d=None):
    if n in sys.argv:
        i = sys.argv.index(n); v = sys.argv[i + 1]; del sys.argv[i:i + 2]; return v
    return d


PORT = int(arg('--port', '9340')); MATCH = arg('--match', ''); TMO = float(arg('--t', '300'))


class WS:
    def __init__(s, url):
        host, path = url[5:].split('/', 1); h, p = host.split(':')
        s.s = socket.create_connection((h, int(p))); s.s.settimeout(TMO + 10)
        k = base64.b64encode(os.urandom(16)).decode()
        s.s.sendall(('GET /%s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n' % (path, host, k)).encode())
        b = b''
        while b'\r\n\r\n' not in b: b += s.s.recv(4096)
        s.buf = b.split(b'\r\n\r\n', 1)[1]; s.n = 0

    def _rx(s, n):
        while len(s.buf) < n:
            c = s.s.recv(1 << 20)
            if not c: raise EOFError
            s.buf += c
        r, s.buf = s.buf[:n], s.buf[n:]; return r

    def send(s, o):
        d = json.dumps(o).encode(); m = os.urandom(4); L = len(d)
        hd = bytes([0x81]) + (bytes([0x80 | L]) if L < 126 else bytes([0x80 | 126]) + struct.pack('>H', L) if L < 65536 else bytes([0x80 | 127]) + struct.pack('>Q', L))
        s.s.sendall(hd + m + bytes(b ^ m[i % 4] for i, b in enumerate(d)))

    def recv(s):
        out = b''
        while True:
            a, b = s._rx(2)
            L = b & 127
            if L == 126: L = struct.unpack('>H', s._rx(2))[0]
            elif L == 127: L = struct.unpack('>Q', s._rx(8))[0]
            out += s._rx(L)
            if a & 0x80: return out

    def call(s, method, params=None):
        s.n += 1; i = s.n; s.send({'id': i, 'method': method, 'params': params or {}})
        while True:
            o = json.loads(s.recv())
            if o.get('id') == i: return o


def aba():
    tabs = json.load(urllib.request.urlopen('http://127.0.0.1:%d/json' % PORT))
    return WS([t for t in tabs if t['type'] == 'page' and MATCH in t['url']][0]['webSocketDebuggerUrl'])


def navegador():
    v = json.load(urllib.request.urlopen('http://127.0.0.1:%d/json/version' % PORT))
    return WS(v['webSocketDebuggerUrl'])


def avaliar(ws, e):
    r = ws.call('Runtime.evaluate', {'expression': e, 'awaitPromise': True, 'returnByValue': True, 'timeout': TMO * 1000})
    res = r.get('result', {})
    if 'exceptionDetails' in res: return 'EXCEPTION ' + json.dumps(res['exceptionDetails'].get('exception', {}).get('description', ''))[:400]
    v = res.get('result', {}).get('value')
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)


BTN = """(()=>{const t=%s;const b=[...document.querySelectorAll('button,[role=button],a')].find(b=>b.offsetParent&&b.textContent.trim().startsWith(t));if(!b)return 'sem botão: '+t;b.click();return 'clicou: '+b.textContent.trim().slice(0,30)})()"""

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'nova':
        req = urllib.request.Request('http://127.0.0.1:%d/json/new?%s' % (PORT, sys.argv[2]), method='PUT'); urllib.request.urlopen(req); print('ok'); sys.exit()
    ws = aba()
    if cmd == 'eval':
        e = sys.argv[3] if sys.argv[2] == '-e' else open(sys.argv[2], encoding='utf-8').read()
        print(avaliar(ws, e))
    elif cmd == 'btn':
        print(avaliar(ws, BTN % json.dumps(sys.argv[2], ensure_ascii=False)))
    elif cmd == 'shot':
        r = ws.call('Page.captureScreenshot', {'format': 'png'})
        open(sys.argv[2], 'wb').write(base64.b64decode(r['result']['data'])); print('ok', sys.argv[2])
    elif cmd in ('click', 'move'):
        x, y = float(sys.argv[2]), float(sys.argv[3])
        ws.call('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y})
        if cmd == 'click':
            ws.call('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
            ws.call('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
        print('ok')
    elif cmd == 'key':
        k = sys.argv[2]
        ws.call('Input.dispatchKeyEvent', {'type': 'keyDown', 'key': k, 'code': k, 'windowsVirtualKeyCode': {'Enter': 13, 'Escape': 27}.get(k, 0)})
        ws.call('Input.dispatchKeyEvent', {'type': 'keyUp', 'key': k, 'code': k}); print('ok')
    elif cmd == 'type':
        ws.call('Input.insertText', {'text': sys.argv[2]}); print('ok')
    elif cmd == 'gc':
        ws.call('HeapProfiler.collectGarbage'); print('ok')
