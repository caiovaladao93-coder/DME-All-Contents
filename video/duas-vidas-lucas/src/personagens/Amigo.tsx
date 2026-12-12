import React from 'react';
import {Membro, Pod, Pose, piscada, resolverPose, segmentos} from './corpo';

// Amigos da faculdade (adultos, figurantes). Mesmo esqueleto, rosto simples.
export type AmigoProps = {
  x: number; y: number; escala?: number; pose?: string | Pose; frame?: number;
  pele?: string; cabelo?: string; camisa?: string; calca?: string;
  penteado?: 'curto' | 'coque' | 'raspado' | 'liso';
  sorriso?: boolean; maoD?: 'pod' | 'copo' | null; semente?: number; apagado?: boolean;
};

export const Amigo: React.FC<AmigoProps> = ({
  x, y, escala = 1, pose = 'parado', frame = 0, pele = '#C68B64', cabelo = '#2A1E18', camisa = '#5B8DEF', calca = '#2F3B52',
  penteado = 'curto', sorriso = true, maoD = null, semente = 1, apagado = false,
}) => {
  const p = resolverPose(pose);
  const bE = segmentos(156, 292, -1, p.bracoE, 98, 94);
  const bD = segmentos(244, 292, 1, p.bracoD, 98, 94);
  const pE = segmentos(180, 516, -1, p.pernaE, 124, 114);
  const pD = segmentos(220, 516, 1, p.pernaD, 124, 114);
  const ry = 8 * piscada(frame, semente);
  return (
    <g transform={`translate(${x},${y}) scale(${escala}) translate(-200,-780)`} opacity={apagado ? 0.75 : 1}>
      <ellipse cx={200} cy={782} rx={84} ry={11} fill="#000" opacity={0.13} />
      <g transform={`translate(0,${p.pulo ?? 0}) rotate(${p.inclina ?? 0},200,480)`}>
        <Membro ox={180} oy={516} {...pE} cor={calca} largura={42} />
        <Membro ox={220} oy={516} {...pD} cor={calca} largura={42} />
        <ellipse cx={pE.x2 - 6} cy={pE.y2 + 14} rx={28} ry={11} fill="#2A2A2A" />
        <ellipse cx={pD.x2 + 6} cy={pD.y2 + 14} rx={28} ry={11} fill="#2A2A2A" />
        <g transform="translate(0,36)">
        <path d="M154,290 Q156,266 180,262 L220,262 Q244,266 246,290 L254,470 Q254,494 232,496 L168,496 Q146,494 146,470 Z" fill={camisa} />
        <g transform={`rotate(${p.cabeca ?? 0},200,250)`}>
          <rect x={185} y={224} width={30} height={42} rx={10} fill={pele} />
          {penteado === 'coque' && <circle cx={200} cy={96} r={30} fill={cabelo} />}
          {penteado === 'liso' && <path d="M140,170 Q136,100 200,98 Q264,100 260,170 L266,262 L236,262 L236,170 L164,170 L164,262 L134,262 Z" fill={cabelo} />}
          <ellipse cx={200} cy={176} rx={56} ry={64} fill={pele} />
          {penteado === 'curto' && <path d="M144,160 Q140,104 200,100 Q260,104 256,160 Q236,128 200,130 Q164,128 144,160 Z" fill={cabelo} />}
          {penteado === 'coque' && <path d="M144,170 Q140,112 200,110 Q260,112 256,170 Q240,136 200,138 Q160,136 144,170 Z" fill={cabelo} />}
          {penteado === 'liso' && <path d="M144,168 Q146,112 200,112 Q254,112 256,168 Q232,132 186,140 Q160,146 144,168 Z" fill={cabelo} />}
          {penteado === 'raspado' && <path d="M146,150 Q150,108 200,106 Q250,108 254,150 Q200,128 146,150 Z" fill={cabelo} opacity={0.85} />}
          <ellipse cx={180} cy={182} rx={7} ry={Math.max(1, ry)} fill="#1E1E24" />
          <ellipse cx={220} cy={182} rx={7} ry={Math.max(1, ry)} fill="#1E1E24" />
          <path d={sorriso ? 'M186,212 Q200,226 214,212' : 'M188,216 L212,216'} stroke="#4A1F22" strokeWidth={5} strokeLinecap="round" fill="none" />
        </g>
        <Membro ox={156} oy={292} {...bE} cor={camisa} largura={36} />
        <Membro ox={244} oy={292} {...bD} cor={camisa} largura={36} />
        <circle cx={bE.x2} cy={bE.y2} r={17} fill={pele} />
        <circle cx={bD.x2} cy={bD.y2} r={17} fill={pele} />
        {maoD === 'pod' && <Pod x={bD.x2} y={bD.y2 - 6} ang={-10} />}
        {maoD === 'copo' && <path d={`M${bD.x2 - 13},${bD.y2 - 36} L${bD.x2 + 13},${bD.y2 - 36} L${bD.x2 + 9},${bD.y2 + 6} L${bD.x2 - 9},${bD.y2 + 6} Z`} fill="#F4A259" />}
        </g>
      </g>
    </g>
  );
};
