import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {Fala, seg} from '../narracao';
import {AMARELO, FONTE} from '../tema';

// Gancho (0–3 s): a primeira frase, grande, legível desde o quadro 0; a palavra falada fica amarela.
export const Gancho: React.FC<{fala: Fala; top?: number; tamanho?: number; saida?: number}> = ({fala, top = 560, tamanho = 112, saida}) => {
  const frame = useCurrentFrame();
  const t = seg(frame);
  const fim = saida ?? fala.fim + 0.3;
  const sai = interpolate(t, [fim - 0.2, fim], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (sai >= 1) return null;
  return (
    <div style={{position: 'absolute', left: 70, width: 880, top, transform: `translateY(${-sai * 160}px)`, opacity: 1 - sai, textAlign: 'center'}}>
      <div style={{fontFamily: FONTE, fontWeight: 800, fontSize: tamanho, lineHeight: 1.08, color: '#FFFFFF', paintOrder: 'stroke', WebkitTextStroke: '16px #1B1F27', letterSpacing: -1}}>
        {fala.palavras.map((w, i) => {
          const prox = fala.palavras[i + 1];
          const ativa = t >= w.inicio && t < (prox ? prox.inicio : fala.fim + 0.3);
          const pop = ativa ? interpolate(t - w.inicio, [0, 0.1, 0.2], [1, 1.08, 1], {extrapolateRight: 'clamp'}) : 1;
          return (
            <span key={i} style={{color: ativa ? AMARELO : '#FFFFFF', display: 'inline-block', transform: `scale(${pop})`, margin: '0 14px'}}>
              {w.texto}
            </span>
          );
        })}
      </div>
    </div>
  );
};
