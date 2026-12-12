import React from 'react';
import {Membro, Pose, piscada, resolverPose, segmentos} from './corpo';

// Bia, 23 anos, cabelo cacheado. Parou de usar vape antes e funciona como guia.
// Mesmo esqueleto do Lucas (caixa 400 x 800, pés em 200,780). `boca` 0..1 segue o áudio.

export type ExpressaoBia = 'neutro' | 'sorriso' | 'feliz' | 'serio' | 'surpresa';

const C = {pele: '#9C6644', peleSombra: '#7F5035', cabelo: '#2E1C14', cabeloLuz: '#4A2E21', blusa: '#F2845C', blusaEsc: '#D96C46', calca: '#2F4A6D', tenis: '#FFFFFF', sola: '#2BB673', brinco: '#FFC857'};

// cachos: círculos em volta da cabeça (posições fixas = mesmo cabelo em todo episódio)
const CACHOS: [number, number, number][] = [
  [200, 92, 34], [160, 102, 32], [240, 102, 32], [128, 132, 30], [272, 132, 30], [118, 172, 28], [282, 172, 28],
  [122, 212, 26], [278, 212, 26], [132, 248, 22], [268, 248, 22], [176, 86, 26], [224, 86, 26], [146, 116, 24], [254, 116, 24],
];

export type BiaProps = {
  x: number;
  y: number;
  escala?: number;
  pose?: string | Pose;
  expressao?: ExpressaoBia;
  boca?: number;
  frame?: number;
  olhar?: number;
  lupa?: boolean; // lupa na mão direita da tela
  espelhar?: boolean;
};

export const Bia: React.FC<BiaProps> = ({x, y, escala = 1, pose = 'parado', expressao = 'sorriso', boca = 0, frame = 0, olhar = 0, lupa = false, espelhar = false}) => {
  const p = resolverPose(pose);
  const resp = Math.sin(frame / 15 + 1) * 2.2;
  const pisca = piscada(frame, 7);
  const bE = segmentos(156, 292, -1, p.bracoE, 98, 94);
  const bD = segmentos(244, 292, 1, p.bracoD, 98, 94);
  const pE = segmentos(180, 516, -1, p.pernaE, 124, 114);
  const pD = segmentos(220, 516, 1, p.pernaD, 124, 114);
  const ox = olhar * 4;
  const ry = 9 * pisca;
  const sobr: Record<ExpressaoBia, [number, number]> = {neutro: [0, 0], sorriso: [0, 0], feliz: [-2, -2], serio: [4, 0], surpresa: [-9, -7]};
  const [si, se] = sobr[expressao];

  const bocaEl = () => {
    if (boca > 0.04) {
      const h = 3 + boca * 15;
      return (
        <g>
          <ellipse cx={200} cy={218} rx={11 + boca * 2} ry={h / 2 + 2} fill="#4A1F22" />
          <ellipse cx={200} cy={218 + h / 3} rx={7} ry={Math.max(1, h / 5)} fill="#D96A6A" />
        </g>
      );
    }
    if (expressao === 'feliz') return <path d="M183,210 Q200,232 217,210 Z" fill="#4A1F22" />;
    if (expressao === 'serio') return <path d="M188,217 L212,217" stroke="#4A1F22" strokeWidth={5} strokeLinecap="round" />;
    if (expressao === 'surpresa') return <ellipse cx={200} cy={218} rx={8} ry={11} fill="#4A1F22" />;
    if (expressao === 'neutro') return <path d="M188,215 Q200,220 212,215" stroke="#4A1F22" strokeWidth={5} strokeLinecap="round" fill="none" />;
    return <path d="M185,212 Q200,226 215,212" stroke="#4A1F22" strokeWidth={5} strokeLinecap="round" fill="none" />;
  };

  return (
    <g transform={`translate(${x},${y}) scale(${espelhar ? -escala : escala},${escala}) translate(-200,-780)`}>
      <ellipse cx={200} cy={782} rx={86} ry={12} fill="#000" opacity={0.15} />
      <g transform={`translate(0,${p.pulo ?? 0}) rotate(${p.inclina ?? 0},200,480)`}>
        <Membro ox={180} oy={516} {...pE} cor={C.calca} largura={42} />
        <Membro ox={220} oy={516} {...pD} cor={C.calca} largura={42} />
        {[pE, pD].map((q, i) => (
          <g key={i} transform={`translate(${q.x2 + (i ? 4 : -4)},${q.y2 + 12})`}>
            <path d="M-26,-8 Q0,-22 26,-6 L28,8 L-28,8 Z" fill={C.tenis} />
            <rect x={-30} y={4} width={60} height={8} rx={4} fill={C.sola} />
          </g>
        ))}
        <g transform={`translate(0,${36 + resp * 0.3})`}>
          {/* cabelo de trás */}
          <g transform={`rotate(${p.cabeca ?? 0},200,250)`}>
            {CACHOS.map(([cx, cy, r], i) => (
              <circle key={i} cx={cx} cy={cy + 6} r={r} fill={C.cabelo} />
            ))}
          </g>
          {/* blusa */}
          <path d="M154,290 Q156,266 180,262 L220,262 Q244,266 246,290 L254,470 Q254,494 232,496 L168,496 Q146,494 146,470 Z" fill={C.blusa} />
          <path d="M176,262 Q200,290 224,262 Z" fill={C.peleSombra} />
          <rect x={146} y={474} width={108} height={22} rx={9} fill={C.blusaEsc} />
          <g transform={`rotate(${p.cabeca ?? 0},200,250)`}>
            <rect x={185} y={224} width={30} height={42} rx={10} fill={C.peleSombra} />
            <ellipse cx={200} cy={176} rx={56} ry={64} fill={C.pele} />
            {/* cachos da frente (franja) */}
            {[[160, 118, 22], [186, 108, 24], [214, 108, 24], [240, 118, 22], [148, 140, 16], [252, 140, 16]].map(([cx, cy, r], i) => (
              <circle key={i} cx={cx} cy={cy} r={r} fill={i % 2 ? C.cabeloLuz : C.cabelo} />
            ))}
            <circle cx={146} cy={206} r={6} fill={C.brinco} />
            <circle cx={254} cy={206} r={6} fill={C.brinco} />
            <g stroke={C.cabelo} strokeWidth={6} strokeLinecap="round">
              <path d={`M166,${158 + se} Q178,${149 + (se + si) / 2} 190,${155 + si}`} fill="none" />
              <path d={`M210,${155 + si} Q222,${149 + (se + si) / 2} 234,${158 + se}`} fill="none" />
            </g>
            <ellipse cx={179 + ox} cy={182} rx={7.5} ry={Math.max(1, ry)} fill="#1E1416" />
            <ellipse cx={221 + ox} cy={182} rx={7.5} ry={Math.max(1, ry)} fill="#1E1416" />
            {ry > 4 && <circle cx={181 + ox} cy={179} r={2.2} fill="#fff" />}
            {ry > 4 && <circle cx={223 + ox} cy={179} r={2.2} fill="#fff" />}
            {/* cílios */}
            <path d="M169,175 L165,171 M231,175 L235,171" stroke="#1E1416" strokeWidth={3} strokeLinecap="round" />
            <g fill="#E0705C" opacity={0.3}>
              <ellipse cx={164} cy={204} rx={10} ry={6} />
              <ellipse cx={236} cy={204} rx={10} ry={6} />
            </g>
            <path d="M198,188 Q205,198 197,203" stroke={C.peleSombra} strokeWidth={4} fill="none" strokeLinecap="round" />
            {bocaEl()}
          </g>
          <Membro ox={156} oy={292} {...bE} cor={C.blusa} largura={36} />
          <Membro ox={244} oy={292} {...bD} cor={C.blusa} largura={36} />
          <circle cx={bE.x2} cy={bE.y2} r={17} fill={C.pele} />
          <circle cx={bD.x2} cy={bD.y2} r={17} fill={C.pele} />
          {lupa && (
            <g transform={`translate(${bD.x2},${bD.y2})`}>
              <path d="M0,0 L22,-34" stroke="#5B4636" strokeWidth={10} strokeLinecap="round" />
              <circle cx={34} cy={-54} r={30} fill="#DFF3FF" opacity={0.55} stroke="#3A3F4B" strokeWidth={8} />
              <path d="M22,-66 Q30,-74 42,-70" stroke="#fff" strokeWidth={4} fill="none" strokeLinecap="round" />
            </g>
          )}
        </g>
      </g>
    </g>
  );
};
