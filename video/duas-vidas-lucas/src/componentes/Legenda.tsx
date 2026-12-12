import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {Fala, Palavra, seg} from '../narracao';
import {AMARELO, FONTE} from '../tema';

// Legenda palavra a palavra: no máximo 4 palavras por vez, palavra falada em amarelo.
type Grupo = {palavras: Palavra[]; inicio: number; fim: number};

export const montarGrupos = (falas: Fala[], max = 4): Grupo[] => {
  const grupos: Grupo[] = [];
  falas.forEach((f, fi) => {
    let atual: Palavra[] = [];
    const fecha = () => {
      if (atual.length) grupos.push({palavras: atual, inicio: atual[0].inicio, fim: 0});
      atual = [];
    };
    f.palavras.forEach((w, i) => {
      atual.push(w);
      const ultimo = i === f.palavras.length - 1;
      const pontua = /[.?!…]"?$/.test(w.texto) || (/[,;:]$/.test(w.texto) && atual.length >= 2);
      if (atual.length >= max || pontua || ultimo) fecha();
    });
    const prox = falas[fi + 1];
    // cada grupo fica até o próximo começar; o último da fala fica até a próxima fala
    const daFala = grupos.filter((g) => g.inicio >= f.inicio && g.inicio <= f.fim && g.fim === 0);
    daFala.forEach((g, k) => {
      g.fim = daFala[k + 1] ? daFala[k + 1].inicio : prox ? prox.inicio : f.fim + 1.5;
    });
  });
  return grupos;
};

export const Legenda: React.FC<{falas: Fala[]; desde?: number; ate?: number; y?: number}> = ({falas, desde = 0, ate = Infinity, y = 1300}) => {
  const frame = useCurrentFrame();
  const t = seg(frame);
  if (t < desde || t >= ate) return null;
  const grupos = montarGrupos(falas);
  const g = grupos.find((x) => t >= x.inicio && t < x.fim);
  if (!g) return null;
  const entrada = interpolate(t - g.inicio, [0, 0.12], [0.9, 1], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 60, width: 900, top: y, display: 'flex', justifyContent: 'center'}}>
      <div
        style={{
          transform: `scale(${entrada})`, background: 'rgba(22,26,33,0.88)', borderRadius: 26, padding: '16px 30px 20px',
          fontFamily: FONTE, fontWeight: 700, fontSize: 64, lineHeight: 1.18, color: '#FFFFFF', textAlign: 'center', maxWidth: 900,
        }}
      >
        {g.palavras.map((w, i) => {
          const prox = g.palavras[i + 1];
          const ativa = t >= w.inicio && t < (prox ? prox.inicio : g.fim);
          return (
            <span key={i} style={{color: ativa ? AMARELO : '#FFFFFF'}}>
              {w.texto}
              {i < g.palavras.length - 1 ? ' ' : ''}
            </span>
          );
        })}
      </div>
    </div>
  );
};
