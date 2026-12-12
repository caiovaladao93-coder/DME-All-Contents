import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {dado as pegarDado} from '../dados';
import {seg} from '../narracao';
import {FONTE, LIVRE, VAPE} from '../tema';

// Card de dado: fundo branco, número grande, texto do dados.ts e fonte em letra pequena.
// Só aceita dados confirmados (dado() lança erro se confirmar: true).
export const CardDado: React.FC<{id: string; inicio: number; fim: number; canto?: boolean}> = ({id, inicio, fim, canto = false}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = seg(frame);
  if (t < inicio - 0.05 || t > fim + 0.35) return null;
  const d = pegarDado(id);
  const ent = spring({frame: frame - Math.round(inicio * fps), fps, config: {damping: 14, stiffness: 140}});
  const sai = interpolate(t, [fim + 0.1, fim + 0.35], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const escala = canto ? 0.52 : 1;
  return (
    <div
      style={{
        position: 'absolute', left: canto ? 70 : 90, top: canto ? 330 : 520, width: 780, transformOrigin: canto ? 'top left' : 'center',
        transform: `scale(${escala * (0.85 + 0.15 * ent)}) translateY(${sai * 40}px)`, opacity: Math.min(ent, 1 - sai),
        background: '#FFFFFF', borderRadius: 40, padding: '46px 54px 40px', boxShadow: '0 24px 60px rgba(0,0,0,0.28)', fontFamily: FONTE,
      }}
    >
      <div style={{display: 'inline-block', background: LIVRE.amarelo, color: VAPE.fundo, fontWeight: 800, fontSize: 30, letterSpacing: 3, padding: '8px 18px', borderRadius: 12}}>
        DADO REAL
      </div>
      {d.destaque && (
        <div style={{fontWeight: 800, fontSize: 200, lineHeight: 1, color: VAPE.fundo, marginTop: 24, letterSpacing: -6}}>{d.destaque}</div>
      )}
      <div style={{fontWeight: 700, fontSize: 44, lineHeight: 1.25, color: '#2E3440', marginTop: 22}}>{d.texto}</div>
      <div style={{fontWeight: 700, fontSize: 26, color: '#7A8394', marginTop: 28}}>Fonte: {d.fonte}</div>
    </div>
  );
};
