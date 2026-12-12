import React from 'react';
import {Membro, Pod, Pose, piscada, resolverPose, segmentos} from './corpo';

// Lucas, 22 anos, universitário. Mesmo desenho nas duas versões:
// "vape" (paleta fria, olheiras, postura curvada) e "livre" (paleta quente, postura aberta).
// Coordenadas internas: caixa 400 x 800, pés em (200, 780).

export type Expressao = 'neutro' | 'feliz' | 'sorriso' | 'cansado' | 'ansioso' | 'surpreso' | 'triste' | 'confiante';
export type Item = 'pod' | 'bola' | 'celular' | 'copo' | 'caixa' | null;

const PALETA = {
  vape: {pele: '#D4AE98', peleSombra: '#B8917D', moletom: '#5E6779', moletomEsc: '#4C5466', cordao: '#9AA1B3', jeans: '#434A5C', tenis: '#9097A6', sola: '#6B7182', cabelo: '#5A3E2B'},
  livre: {pele: '#EDB48A', peleSombra: '#D39770', moletom: '#3CC4A6', moletomEsc: '#2DA58B', cordao: '#FFC857', jeans: '#3B5E8C', tenis: '#FFFFFF', sola: '#FFC857', cabelo: '#6B4226'},
};

export type LucasProps = {
  versao: 'vape' | 'livre';
  x: number; // centro dos pés
  y: number; // linha dos pés
  escala?: number;
  pose?: string | Pose;
  expressao?: Expressao;
  boca?: number; // 0..1: boca falando (sobrepõe a expressão)
  frame?: number; // respiração e piscadas
  olhar?: number; // -1..1: para onde os olhos olham
  maoE?: Item;
  maoD?: Item;
  podNoBolso?: boolean;
  espelhar?: boolean;
};

const ItemNaMao: React.FC<{item: Item; x: number; y: number; lado: number}> = ({item, x, y, lado}) => {
  if (!item) return null;
  if (item === 'pod') return <Pod x={x} y={y - 6} ang={-lado * 12} />;
  if (item === 'bola')
    return (
      <g transform={`translate(${x},${y})`}>
        <circle r={26} fill="#FFFFFF" />
        <path d="M0,-9 L8.5,-2.8 L5.3,7.3 L-5.3,7.3 L-8.5,-2.8 Z" fill="#26313A" />
        <path d="M0,-9 L0,-26 M8.5,-2.8 L24,-8 M5.3,7.3 L15,21 M-5.3,7.3 L-15,21 M-8.5,-2.8 L-24,-8" stroke="#26313A" strokeWidth={3} />
      </g>
    );
  if (item === 'celular')
    return (
      <g transform={`translate(${x},${y - 10}) rotate(${-lado * 8})`}>
        <rect x={-16} y={-28} width={32} height={56} rx={6} fill="#1E2229" />
        <rect x={-12} y={-23} width={24} height={44} rx={3} fill="#8FB8DE" />
      </g>
    );
  if (item === 'copo')
    return (
      <g transform={`translate(${x},${y - 12})`}>
        <path d="M-14,-24 L14,-24 L10,22 L-10,22 Z" fill="#FFFFFF" opacity={0.9} />
        <path d="M-12,-8 L12,-8 L10,22 L-10,22 Z" fill="#F4A259" />
      </g>
    );
  if (item === 'caixa')
    return (
      <g transform={`translate(${x},${y - 8}) rotate(${-lado * 6})`}>
        <rect x={-30} y={-22} width={60} height={44} rx={4} fill="#C9B79C" />
        <rect x={-30} y={-22} width={60} height={10} fill="#B39F82" />
        <rect x={-6} y={-22} width={12} height={44} fill="#E0D2BC" />
      </g>
    );
  return null;
};

const Boca: React.FC<{expressao: Expressao; boca: number}> = ({expressao, boca}) => {
  if (boca > 0.04) {
    const h = 3 + boca * 15;
    return (
      <g>
        <ellipse cx={200} cy={216} rx={11 + boca * 2} ry={h / 2 + 2} fill="#5B2A2A" />
        <ellipse cx={200} cy={216 + h / 3} rx={7} ry={Math.max(1, h / 5)} fill="#E57E7E" />
      </g>
    );
  }
  switch (expressao) {
    case 'feliz':
      return (
        <g>
          <path d="M182,208 Q200,232 218,208 Z" fill="#5B2A2A" />
          <path d="M185,209 L215,209 Q212,215 200,215 Q188,215 185,209 Z" fill="#FFFFFF" />
        </g>
      );
    case 'sorriso':
    case 'confiante':
      return <path d={expressao === 'confiante' ? 'M186,212 Q202,222 216,208' : 'M185,211 Q200,224 215,211'} stroke="#5B2A2A" strokeWidth={5} strokeLinecap="round" fill="none" />;
    case 'cansado':
      return <path d="M188,217 L212,215" stroke="#5B2A2A" strokeWidth={5} strokeLinecap="round" />;
    case 'ansioso':
      return <path d="M184,218 q5,-5 8,0 q4,5 8,0 q4,-5 8,0 q4,5 8,0" stroke="#5B2A2A" strokeWidth={4} strokeLinecap="round" fill="none" />;
    case 'surpreso':
      return <ellipse cx={200} cy={217} rx={9} ry={12} fill="#5B2A2A" />;
    case 'triste':
      return <path d="M186,221 Q200,210 214,221" stroke="#5B2A2A" strokeWidth={5} strokeLinecap="round" fill="none" />;
    default:
      return <path d="M188,214 Q200,219 212,214" stroke="#5B2A2A" strokeWidth={5} strokeLinecap="round" fill="none" />;
  }
};

const Sobrancelhas: React.FC<{expressao: Expressao; cor: string}> = ({expressao, cor}) => {
  // [dy interno, dy externo]
  const m: Record<Expressao, [number, number]> = {
    neutro: [0, 0], feliz: [-4, -2], sorriso: [-2, -1], cansado: [3, 5], ansioso: [-8, 2],
    surpreso: [-10, -8], triste: [-6, 4], confiante: [2, -5],
  };
  const [i, e] = m[expressao];
  return (
    <g stroke={cor} strokeWidth={7} strokeLinecap="round">
      <path d={`M164,${154 + e} L190,${152 + i}`} />
      <path d={`M210,${152 + i} L236,${154 + e}`} />
    </g>
  );
};

export const Lucas: React.FC<LucasProps> = ({
  versao, x, y, escala = 1, pose = 'parado', expressao = 'neutro', boca = 0, frame = 0, olhar = 0,
  maoE = null, maoD = null, podNoBolso = false, espelhar = false,
}) => {
  const c = PALETA[versao];
  const p = resolverPose(pose);
  const curva = p.curva ?? 0;
  const resp = Math.sin(frame / 14) * 2.2; // respiração
  const pisca = piscada(frame, versao === 'vape' ? 3 : 11);
  const desce = curva * 10;

  const ombroY = 288 + curva * 8;
  const bE = segmentos(152, ombroY, -1, p.bracoE, 100, 96);
  const bD = segmentos(248, ombroY, 1, p.bracoD, 100, 96);
  const pE = segmentos(178, 514, -1, p.pernaE, 124, 116);
  const pD = segmentos(222, 514, 1, p.pernaD, 124, 116);

  const olhoY = 180;
  const olhosFechados = expressao === 'cansado' ? 0.55 : 1;
  const ry = 9 * pisca * olhosFechados;
  const ox = olhar * 4;

  const tenis = (px: number, py: number, lado: number) => (
    <g transform={`translate(${px},${py})`}>
      <path d={`M${-24 * (lado > 0 ? 0.6 : 1)},-10 Q0,-22 ${24 * (lado > 0 ? 1 : 0.6) + lado * 10},-4 L${24 * (lado > 0 ? 1 : 0.6) + lado * 10},8 L${-24 * (lado > 0 ? 0.6 : 1) - (lado < 0 ? 10 : 0)},8 Z`} fill={c.tenis} />
      <rect x={-30} y={4} width={60} height={9} rx={4} fill={c.sola} />
    </g>
  );

  return (
    <g transform={`translate(${x},${y}) scale(${espelhar ? -escala : escala},${escala}) translate(-200,-780)`}>
      {/* sombra no chão */}
      <ellipse cx={200} cy={782} rx={90} ry={12} fill="#000" opacity={0.15} />
      <g transform={`translate(0,${p.pulo ?? 0}) rotate(${p.inclina ?? 0},200,480)`}>
        {/* pernas */}
        <Membro ox={178} oy={514} {...pE} cor={c.jeans} largura={46} />
        <Membro ox={222} oy={514} {...pD} cor={c.jeans} largura={46} />
        {tenis(pE.x2 - 4, pE.y2 + 12, -1)}
        {tenis(pD.x2 + 4, pD.y2 + 12, 1)}

        <g transform={`translate(0,${36 + desce * 0.6 + resp * 0.3})`}>
          {/* capuz atrás do pescoço */}
          <ellipse cx={200} cy={270} rx={54} ry={22} fill={c.moletomEsc} />
          {/* tronco (moletom) */}
          <path d="M150,286 Q152,264 176,260 L224,260 Q248,264 250,286 L262,468 Q262,494 238,496 L162,496 Q138,494 138,468 Z" fill={c.moletom} />
          <rect x={140} y={470} width={120} height={26} rx={10} fill={c.moletomEsc} />
          {/* bolso canguru */}
          <path d="M162,402 L238,402 L250,462 L150,462 Z" fill={c.moletomEsc} />
          {podNoBolso && <Pod x={228} y={398} ang={12} escala={0.9} />}
          {/* cordões */}
          <path d="M188,272 L185,334 M212,272 L215,334" stroke={c.cordao} strokeWidth={5} strokeLinecap="round" />
          <circle cx={185} cy={338} r={5} fill={c.cordao} />
          <circle cx={215} cy={338} r={5} fill={c.cordao} />

          {/* pescoço e cabeça */}
          <g transform={`translate(0,${desce}) rotate(${p.cabeca ?? 0},200,250)`}>
            <rect x={184} y={222} width={32} height={46} rx={10} fill={c.peleSombra} />
            <circle cx={142} cy={182} r={13} fill={c.peleSombra} />
            <circle cx={258} cy={182} r={13} fill={c.peleSombra} />
            <ellipse cx={200} cy={174} rx={58} ry={66} fill={c.pele} />
            {/* cabelo castanho curto */}
            <path d="M141,170 Q132,100 198,90 Q266,94 260,170 Q254,136 238,126 Q226,140 204,132 Q182,142 168,130 Q150,140 141,170 Z" fill={c.cabelo} />
            <path d="M176,96 Q196,78 222,92 Q204,90 190,104 Z" fill={c.cabelo} />
            <Sobrancelhas expressao={expressao} cor={c.cabelo} />
            {/* olhos */}
            <ellipse cx={178 + ox} cy={olhoY} rx={7.5} ry={Math.max(1, ry)} fill="#2B2B33" />
            <ellipse cx={222 + ox} cy={olhoY} rx={7.5} ry={Math.max(1, ry)} fill="#2B2B33" />
            {ry > 4 && <circle cx={180 + ox} cy={olhoY - 3} r={2.2} fill="#fff" />}
            {ry > 4 && <circle cx={224 + ox} cy={olhoY - 3} r={2.2} fill="#fff" />}
            {/* olheiras leves (só Lucas Vape) */}
            {versao === 'vape' && (
              <g stroke="#7B6D8D" strokeWidth={3.5} fill="none" strokeLinecap="round" opacity={0.8}>
                <path d="M167,194 Q178,201 189,194" />
                <path d="M211,194 Q222,201 233,194" />
              </g>
            )}
            {versao === 'livre' && (
              <g fill="#F28C7A" opacity={0.35}>
                <ellipse cx={164} cy={204} rx={11} ry={6} />
                <ellipse cx={236} cy={204} rx={11} ry={6} />
              </g>
            )}
            <path d="M198,186 Q206,197 198,202" stroke={c.peleSombra} strokeWidth={4} fill="none" strokeLinecap="round" />
            <Boca expressao={expressao} boca={boca} />
          </g>

          {/* braços (mangas do moletom) e mãos */}
          <Membro ox={152} oy={ombroY - desce * 0.6} {...bE} y1={bE.y1 - desce * 0.6} y2={bE.y2 - desce * 0.6} cor={c.moletom} largura={40} />
          <Membro ox={248} oy={ombroY - desce * 0.6} {...bD} y1={bD.y1 - desce * 0.6} y2={bD.y2 - desce * 0.6} cor={c.moletom} largura={40} />
          <circle cx={bE.x2} cy={bE.y2 - desce * 0.6} r={19} fill={c.pele} />
          <circle cx={bD.x2} cy={bD.y2 - desce * 0.6} r={19} fill={c.pele} />
          <ItemNaMao item={maoE} x={bE.x2} y={bE.y2 - desce * 0.6} lado={-1} />
          <ItemNaMao item={maoD} x={bD.x2} y={bD.y2 - desce * 0.6} lado={1} />
        </g>
      </g>
    </g>
  );
};
