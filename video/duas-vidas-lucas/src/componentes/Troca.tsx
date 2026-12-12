import React from 'react';
import {Easing, interpolate} from 'remotion';

// Troca de cenas de um lado do split no ritmo da narração (tempos em segundos).
// A cena nova entra de baixo e empurra a anterior para cima (8 quadros).
export type Trecho = {de: number; el: (tLocal: number) => React.ReactNode};

export const Troca: React.FC<{t: number; trechos: Trecho[]; dur?: number}> = ({t, trechos, dur = 8 / 30}) => {
  let i = -1;
  trechos.forEach((x, k) => {
    if (t >= x.de) i = k;
  });
  if (i < 0) return null;
  const atual = trechos[i];
  const p = interpolate(t - atual.de, [0, dur], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const ant = i > 0 && p < 1 ? trechos[i - 1] : null;
  return (
    <g>
      {ant && <g transform={`translate(0,${-p * 1920})`}>{ant.el(t - ant.de)}</g>}
      <g transform={`translate(0,${(1 - p) * 1920 * (ant ? 1 : 0)})`}>{atual.el(t - atual.de)}</g>
    </g>
  );
};

// Progresso suave 0→1 a partir de t0 durante `dur` segundos.
export const rampa = (t: number, t0: number, dur = 0.35) =>
  interpolate(t, [t0, t0 + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
