"""Boca do bonequinho: volume da voz por quadro (30 fps), com a voz em 0,25 s. python3 scripts/boca.py → data/boca.js"""
import subprocess, numpy as np, os, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = 0.25; DUR = 15.0; SR = 16000
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/voz/narracao.mp3', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
s = np.concatenate([np.zeros(int(O * SR)), np.frombuffer(raw, np.int16) / 32768]); h = SR / 30
r = np.array([np.sqrt(np.mean(s[int(i * h):int((i + 1) * h)] ** 2)) if int(i * h) < len(s) else 0 for i in range(int(DUR * 30) + 1)])
r = np.clip(r / np.percentile(r[r > .005], 90), 0, 1)
open(f'{R}/data/boca.js', 'w').write('window.BOCA=' + json.dumps([round(float(x), 2) for x in r]) + ';')
print('ok')
