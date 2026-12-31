"""Linha do tempo do desafio, derivada do texto da narração.

Sem a voz gravada, o tempo de cada palavra é estimado para um ritmo médio de conversa
(~17 caracteres por segundo, pausas curtas entre frases). As legendas palavra por palavra e as
animações seguem esses tempos. Quando a voz for gravada, basta trocar os tempos por
os da gravação (data/parteN.json) e renderizar de novo.

Saídas: data/parte1.js, data/parte2.js (window.TL), data/parteN.json e out/narracao_parteN.txt.
"""
import json, re

ROOT = __file__.rsplit('/scripts/', 1)[0]
CPS = 17.5      # caracteres por segundo (ritmo médio de conversa, ~165 palavras por minuto)
P_CURTA, P_FRASE = .22, .38   # pausa após vírgula/dois-pontos e após ponto
LEAD, TAIL = .25, .45         # respiro no começo e no fim de cada cena

# cada cena: (chave, duração mínima pedida no roteiro, frases). '|' separa trechos com pausa.
PARTES = {
 1: [
  ('gancho', 4.2, "Bora juntar quinze mil reais a dois? | Começando com um real. | A tabela tá no link da bio. | Olha como funciona."),
  ('tabela', 4.8, "Sozinho parece muito, mas a dois fica leve. | É uma tabela só, com cento e setenta e seis quadradinhos, | do um ao cento e setenta e seis."),
  ('deposito', 6, "Cada um tem uma cor. | Você guardou quarenta? Pinta o quarenta de verde. | Quem tá com você guardou cem? | Pinta o cem de amarelo."),
  ('soma', 5, "Cada um no seu ritmo, | mas a tabela é uma só. | Marcaram todos? | Vocês juntaram mais de quinze mil reais."),
  ('ordem', 3, "Sozinho dá preguiça. | A dois, um lembra o outro."),
  ('outras', 4, "Dica: guardem numa conta separada, | que os dois consigam acompanhar."),
  ('cta', 11, "Marca aqui quem vai guardar com você. | Se a pessoa topar, vocês começam juntos. | Agora vem aqui no meu perfil. | Clica em seguir pra não perder nada. | E no link da bio, você pega a tabela de quinze mil a dois."),
 ],
}

def peso(w):
    return len(re.sub(r'[^\wÀ-ÿ%]', '', w)) + 1.2   # letras + transição entre palavras

def build(parte):
    t, scenes = 0.0, []
    for key, dmin, texto in PARTES[parte]:
        trechos = [s.strip() for s in texto.split('|')]
        s0 = t; tt = t + LEAD; words, phrases = [], []
        for k, tr in enumerate(trechos):
            p0 = tt; ws = tr.split()
            for w in ws:
                d = peso(w) / CPS
                words.append({'w': w, 't0': round(tt, 3), 't1': round(tt + d, 3), 'p': k}); tt += d
            phrases.append({'text': tr, 't0': round(p0, 3), 't1': round(tt, 3)})
            if k < len(trechos) - 1: tt += P_FRASE if tr[-1] in '.?!' else P_CURTA
        end = max(s0 + dmin, tt + TAIL)
        scenes.append({'key': key, 't0': round(s0, 3), 't1': round(end, 3), 'phrases': phrases, 'words': words})
        t = end
    return {'parte': parte, 'dur': round(t, 3), 'scenes': scenes}

if __name__ == '__main__':
    tl = build(1)
    json.dump(tl, open(f'{ROOT}/data/tl.json', 'w'), ensure_ascii=False, indent=1)
    open(f'{ROOT}/data/tl.js', 'w').write('window.TL = ' + json.dumps(tl, ensure_ascii=False) + ';\n')
    with open(f'{ROOT}/out/narracao.txt', 'w') as f:
        f.write('VIRADA 2027 · COMEÇA AMANHÃ · narração\n')
        f.write(f'Voz calma, tom de conversa, ritmo médio. Duração do vídeo: {tl["dur"]:.1f} s.\n')
        f.write('Marcas: [pausa curta] ≈ 0,2 s · [pausa] ≈ 0,4 s. O tempo no começo de cada cena é quando a fala começa.\n\n')
        for i, sc in enumerate(tl['scenes'], 1):
            f.write(f'[cena {i} · {sc["phrases"][0]["t0"]:.1f} s]\n')
            f.write(' '.join(p['text'] + (' [pausa]' if p['text'][-1] in '.?!' else ' [pausa curta]') for p in sc['phrases']).rsplit(' [', 1)[0] + '\n\n')
    print(tl['dur'], [(s['key'], round(s['t1'] - s['t0'], 2)) for s in tl['scenes']])
