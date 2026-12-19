"""Linha do tempo das duas partes, derivada do texto da narração.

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
  ('gancho', 4, "Ele pagava o cartão todo mês, certinho. | E a dívida só aumentava. | Sabe por quê?"),
  ('problema', 6, "Imagina uma fatura de dois mil reais. | Ele pagava só o mínimo. | E o resto ia para o rotativo do cartão."),
  ('perigo', 8, "O rotativo é um dos créditos mais caros do Brasil. | Os juros podem passar de dez por cento ao mês. | E no mês seguinte você paga juros em cima de juros."),
  ('bola', 8.5, "Sem pagar nada, a dívida cresce assim. | Em cerca de seis meses, | ela chega perto do dobro."),
  ('lei', 6, "Existe um limite: | por lei, juros e encargos do rotativo não podem passar do valor original da dívida. | Ou seja, ela pode dobrar. | E dobrar já é muito."),
  ('parte2', 6, "Na parte dois, eu te mostro a primeira coisa que ele fez | para parar essa bola de neve. | Segue para não perder."),
 ],
 2: [
  ('gancho', 4, "Primeira coisa: | ele parou de pagar dívida no escuro."),
  ('raiox', 10, "Ele pegou um papel | e listou todas as dívidas: | quanto devia, | os juros de cada uma | e o valor da parcela."),
  ('descoberta', 8, "E descobriu uma coisa: | a maior dívida era o empréstimo. | Mas a mais cara era o cartão, | porque os juros eram muito mais altos."),
  ('estrategia', 9, "Então ele mudou a ordem. | Atacou primeiro a dívida com os juros mais altos, | e só depois negociou as outras."),
  ('resultado', 4, "Resultado: | a bola de neve parou de crescer."),
  ('cta', 7, "O passo a passo completo, | com a planilha que organiza tudo isso, | está no link do perfil."),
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
    for parte in PARTES:
        tl = build(parte)
        json.dump(tl, open(f'{ROOT}/data/parte{parte}.json', 'w'), ensure_ascii=False, indent=1)
        open(f'{ROOT}/data/parte{parte}.js', 'w').write('window.TL = ' + json.dumps(tl, ensure_ascii=False) + ';\n')
        nomes = {1: 'Ele pagava a fatura todo mês e a dívida só crescia', 2: 'O que ele fez para sair da bola de neve'}
        with open(f'{ROOT}/out/narracao_parte{parte}.txt', 'w') as f:
            f.write(f'SAINDO DO VERMELHO · PARTE {parte} · "{nomes[parte]}"\n')
            f.write(f'Narração (voz calma, tom de conversa, ritmo médio). Duração total do vídeo: {tl["dur"]:.1f} s.\n')
            f.write('Marcas: [pausa curta] ≈ 0,2 s · [pausa] ≈ 0,4 s · [cena] = troca de cena (respire ~0,5 s).\n')
            f.write('O tempo entre colchetes no começo de cada cena é quando a fala deve começar no vídeo.\n\n')
            for i, sc in enumerate(tl['scenes'], 1):
                f.write(f'[cena {i} · {sc["phrases"][0]["t0"]:.1f} s]\n')
                partes = []
                for ph in sc['phrases']:
                    partes.append(ph['text'] + (' [pausa]' if ph['text'][-1] in '.?!' else ' [pausa curta]'))
                f.write(' '.join(partes).rsplit(' [', 1)[0] + '\n\n')
        print(parte, tl['dur'], [(s['key'], round(s['t1'] - s['t0'], 2)) for s in tl['scenes']])
