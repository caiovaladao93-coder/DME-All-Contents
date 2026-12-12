import React from 'react';
import {interpolate} from 'remotion';
import {FONTE} from '../tema';

// Etiqueta de tempo ("SEMANA SEGUINTE", "6 MESES DEPOIS") logo abaixo do rótulo do split.
export const Chip: React.FC<{texto: string; t: number; de: number; ate: number}> = ({texto, t, de, ate}) => {
  if (t < de || t > ate) return null;
  const o = Math.min(interpolate(t - de, [0, 0.2], [0, 1], {extrapolateRight: 'clamp'}), interpolate(ate - t, [0, 0.2], [0, 1], {extrapolateRight: 'clamp'}));
  return (
    <div style={{position: 'absolute', top: 372, left: 60, width: 900, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{background: '#FFFFFF', color: '#2E3440', fontFamily: FONTE, fontWeight: 800, fontSize: 38, letterSpacing: 2, padding: '10px 26px', borderRadius: 14, boxShadow: '0 8px 20px rgba(0,0,0,0.2)', transform: `translateY(${(1 - o) * -16}px)`}}>
        {texto}
      </div>
    </div>
  );
};
