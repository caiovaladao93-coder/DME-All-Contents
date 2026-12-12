import React from 'react';

// Esqueleto compartilhado por Lucas e Bia: braços e pernas em dois segmentos,
// desenhados como traços arredondados (estilo flat). Ângulos em graus:
// 0 = para baixo; positivo = para fora do corpo. A dobra (cotovelo/joelho)
// é relativa ao segmento de cima: positiva dobra para dentro/para cima.

export type Pose = {
  bracoE: [number, number]; // lado esquerdo da tela
  bracoD: [number, number]; // lado direito da tela
  pernaE: [number, number];
  pernaD: [number, number];
  inclina?: number; // rotação do corpo (graus)
  cabeca?: number; // rotação da cabeça (graus)
  curva?: number; // 0 = ereto, 1 = curvado (ombros caídos, cabeça baixa)
  pulo?: number; // deslocamento vertical do corpo (px, negativo = sobe)
};

export const POSES: Record<string, Pose> = {
  parado: {bracoE: [8, 6], bracoD: [8, 6], pernaE: [3, 0], pernaD: [3, 0]},
  curvado: {bracoE: [4, 10], bracoD: [4, 10], pernaE: [2, 0], pernaD: [2, 0], curva: 1, cabeca: -4},
  maosNoBolso: {bracoE: [14, 62], bracoD: [14, 62], pernaE: [3, 0], pernaD: [3, 0], curva: 1, cabeca: -3},
  segurandoPod: {bracoE: [8, 8], bracoD: [18, 128], pernaE: [3, 0], pernaD: [3, 0], curva: 1, cabeca: -5},
  podNaBoca: {bracoE: [8, 8], bracoD: [14, 150], pernaE: [3, 0], pernaD: [3, 0], curva: 0.8, cabeca: -2},
  pegando: {bracoE: [8, 8], bracoD: [55, 40], pernaE: [3, 0], pernaD: [3, 0], curva: 0.6, inclina: 4},
  recusando: {bracoE: [8, 6], bracoD: [62, -100], pernaE: [3, 0], pernaD: [3, 0], cabeca: 4},
  acenando: {bracoE: [8, 6], bracoD: [130, -30], pernaE: [3, 0], pernaD: [3, 0], cabeca: 4},
  dancando: {bracoE: [140, -20], bracoD: [140, -20], pernaE: [10, 20], pernaD: [10, 20], pulo: -10},
  comemorando: {bracoE: [155, -5], bracoD: [155, -5], pernaE: [6, 0], pernaD: [6, 0], pulo: -16, cabeca: 3},
  chutando: {bracoE: [40, -20], bracoD: [30, -10], pernaE: [4, 0], pernaD: [52, 70], inclina: -6},
  conversando: {bracoE: [8, 6], bracoD: [30, 95], pernaE: [3, 0], pernaD: [3, 0], cabeca: 3},
  celular: {bracoE: [16, 120], bracoD: [16, 120], pernaE: [3, 0], pernaD: [3, 0], curva: 0.9, cabeca: -8},
  apontando: {bracoE: [8, 6], bracoD: [100, 0], pernaE: [3, 0], pernaD: [3, 0], cabeca: 4},
  lupa: {bracoE: [8, 6], bracoD: [70, 60], pernaE: [3, 0], pernaD: [3, 0], cabeca: 4},
};

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const l2 = (a: [number, number], b: [number, number], t: number): [number, number] => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];

export const misturar = (a: Pose, b: Pose, t: number): Pose => ({
  bracoE: l2(a.bracoE, b.bracoE, t),
  bracoD: l2(a.bracoD, b.bracoD, t),
  pernaE: l2(a.pernaE, b.pernaE, t),
  pernaD: l2(a.pernaD, b.pernaD, t),
  inclina: lerp(a.inclina ?? 0, b.inclina ?? 0, t),
  cabeca: lerp(a.cabeca ?? 0, b.cabeca ?? 0, t),
  curva: lerp(a.curva ?? 0, b.curva ?? 0, t),
  pulo: lerp(a.pulo ?? 0, b.pulo ?? 0, t),
});

export const resolverPose = (p: string | Pose): Pose => (typeof p === 'string' ? POSES[p] ?? POSES.parado : p);

const rad = (g: number) => (g * Math.PI) / 180;

// Calcula cotovelo e mão. lado = -1 (esquerda da tela) ou +1 (direita).
export const segmentos = (
  ox: number,
  oy: number,
  lado: number,
  [a, b]: [number, number],
  l1: number,
  l2: number,
) => {
  const x1 = ox + Math.sin(rad(a)) * lado * l1;
  const y1 = oy + Math.cos(rad(a)) * l1;
  const c = a - b;
  const x2 = x1 + Math.sin(rad(c)) * lado * l2;
  const y2 = y1 + Math.cos(rad(c)) * l2;
  return {x1, y1, x2, y2, angMao: c};
};

export const Membro: React.FC<{
  ox: number;
  oy: number;
  x1: number;
  y1: number;
  x2: number;
  y2: number;
  cor: string;
  largura: number;
}> = ({ox, oy, x1, y1, x2, y2, cor, largura}) => (
  <path
    d={`M${ox},${oy} L${x1},${y1} L${x2},${y2}`}
    stroke={cor}
    strokeWidth={largura}
    strokeLinecap="round"
    strokeLinejoin="round"
    fill="none"
  />
);

// Pod genérico (sem marca): corpo arredondado com bocal e uma luz pequena.
export const Pod: React.FC<{x: number; y: number; ang?: number; escala?: number}> = ({x, y, ang = 0, escala = 1}) => (
  <g transform={`translate(${x},${y}) rotate(${ang}) scale(${escala})`}>
    <rect x={-11} y={-30} width={22} height={50} rx={9} fill="#8C93A6" />
    <rect x={-7} y={-40} width={14} height={14} rx={5} fill="#5A6072" />
    <rect x={-11} y={2} width={22} height={6} fill="#6F768A" />
    <circle cx={0} cy={12} r={3} fill="#B9A5D6" />
  </g>
);

// Piscadas determinísticas a partir do quadro.
export const piscada = (frame: number, semente = 0) => {
  const ciclo = 95 + (semente % 23);
  const f = (frame + semente * 17) % ciclo;
  return f < 3 ? [0.5, 0.1, 0.5][f] : 1;
};
