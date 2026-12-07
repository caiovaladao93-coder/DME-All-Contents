"""Sons ORIGINAIS (numpy) só nas mensagens: "pop" grave e suave para mensagem recebida, "plim" curto mais agudo para mensagem enviada.
Não usa o som do WhatsApp. Saída: out/sons.wav (48 kHz estéreo, 27 s) e out/marcas-som.txt."""
import os, subprocess
import numpy as np
SR, DUR = 48000, 27.0
N = int(SR * DUR); mix = np.zeros(N)
def recebida():
    n = int(.22 * SR); t = np.arange(n) / SR
    f = 620 * np.exp(-t / .05) + 380                                # "pop": tom que desce rápido
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .045)
    s += .35 * np.sin(2 * np.pi * 1240 * t) * np.exp(-t / .02)
    return s * np.minimum(1, t / .002)
def enviada():
    n = int(.25 * SR); t = np.arange(n) / SR
    f = 900 + 500 * (1 - np.exp(-t / .03))                          # sobe: sensação de "saiu"
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .05) * .8
    return s * np.minimum(1, t / .002)
EV = [(2.1, 'r', 'recebida: "Flávia, me ajuda!"'), (4.3, 'r', 'recebida: "Aluguei esse espaço que era um antigo curso preparatório"'),
      (5.5, 'r', 'recebida: mensagem de vídeo (antes)'), (16.0, 'e', 'enviada (Flávia): "Como posso te ajudar?"'),
      (19.2, 'r', 'recebida: "Quero transformá-lo em uma academia de beleza..."'), (23.4, 'e', 'enviada (Flávia): "Beleza!"')]
for t0, k, _ in EV:
    s = recebida() if k == 'r' else enviada(); i = int(t0 * SR); mix[i:i + len(s)] += s
mix = mix / np.abs(mix).max() * 0.7
st = np.stack([mix, mix], 1)
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', f'{raiz}/out/sons.wav'], input=st.tobytes(), check=True)
with open(f'{raiz}/out/marcas-som.txt', 'w') as f:
    f.write('MARCAS DE SOM · FLÁVIA VALADÃO · CONVERSA NO WHATSAPP (só sons de mensagem, originais)\n\n')
    for t0, _, d in EV: f.write(f'{t0:6.2f}  {d}\n')
print('sons ok')
