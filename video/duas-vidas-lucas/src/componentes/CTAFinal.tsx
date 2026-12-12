import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {Lucas} from '../personagens/Lucas';
import {misturar, POSES} from '../personagens/corpo';
import {seg} from '../narracao';
import {FONTE, LIVRE} from '../tema';

export const PERFIL = '@SEUPERFIL'; // trocar pelo @ do perfil

// CTA final: tela cheia na paleta do Lucas Livre.
export const CTAFinal: React.FC<{inicio: number}> = ({inicio}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = seg(frame);
  if (t < inicio) return null;
  const f0 = Math.round(inicio * fps);
  const ent = (atraso: number) => spring({frame: frame - f0 - atraso, fps, config: {damping: 15, stiffness: 150}});
  const fundo = interpolate(frame - f0, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  const aceno = misturar(POSES.acenando, {...POSES.acenando, bracoD: [130, -70]}, (Math.sin((frame - f0) / 5) + 1) / 2);
  const bloco = (atraso: number): React.CSSProperties => ({opacity: ent(atraso), transform: `translateY(${(1 - ent(atraso)) * 40}px)`});
  return (
    <div style={{position: 'absolute', inset: 0, background: LIVRE.fundo, clipPath: `circle(${fundo * 150}% at 50% 50%)`}}>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        <circle cx={510} cy={1120} r={260} fill={LIVRE.fundo2} />
        <g opacity={ent(6)}>
          <Lucas versao="livre" x={510} y={1285} escala={0.62} pose={aceno} expressao="feliz" frame={frame} />
        </g>
      </svg>
      <div style={{position: 'absolute', left: 70, width: 880, top: 300, textAlign: 'center', fontFamily: FONTE}}>
        <div style={{...bloco(0), fontWeight: 800, fontSize: 86, lineHeight: 1.05, color: LIVRE.texto, letterSpacing: -1}}>Quer parar de usar vape?</div>
        <div style={{...bloco(4), fontWeight: 800, fontSize: 58, lineHeight: 1.15, color: LIVRE.acento, marginTop: 26}}>
          Manual gratuito<br />no link da bio <span style={{display: 'inline-block', transform: `translateY(${Math.sin(frame / 4) * -6}px)`}}>👆</span>
        </div>
        <div style={{...bloco(8), display: 'inline-block', marginTop: 30, background: LIVRE.amarelo, color: LIVRE.texto, fontWeight: 800, fontSize: 44, padding: '12px 30px', borderRadius: 40}}>
          {PERFIL}
        </div>
      </div>
    </div>
  );
};
