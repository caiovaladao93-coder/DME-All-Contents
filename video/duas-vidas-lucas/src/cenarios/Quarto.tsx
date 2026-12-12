import React from 'react';
import {LIVRE, Lado, VAPE} from '../tema';

// Quarto do Lucas. Vape: noite, luz fraca. Livre: manhã clara.
export const Quarto: React.FC<{lado: Lado; frame: number}> = ({lado}) => {
  const v = lado === 'vape';
  return (
    <g>
      <rect x={-400} width={1340} height={1920} fill={v ? VAPE.fundo : LIVRE.fundo} />
      {/* janela */}
      <rect x={60} y={470} width={200} height={240} rx={10} fill={v ? '#1F2430' : '#BFE8FF'} stroke={v ? '#4C566A' : '#FFFFFF'} strokeWidth={12} />
      <path d="M160,470 L160,710 M60,590 L260,590" stroke={v ? '#4C566A' : '#FFFFFF'} strokeWidth={8} />
      {v ? <circle cx={215} cy={520} r={20} fill="#D8DEE9" opacity={0.7} /> : <circle cx={210} cy={530} r={30} fill={LIVRE.amarelo} />}
      {/* quadro */}
      <rect x={330} y={480} width={140} height={110} rx={6} fill={v ? '#3B4252' : '#FFFFFF'} />
      <path d="M345,570 L385,520 L415,555 L435,535 L460,570 Z" fill={v ? VAPE.acento : LIVRE.acento} opacity={0.8} />
      {/* cama */}
      <rect x={290} y={1040} width={270} height={150} rx={18} fill={v ? '#4C566A' : '#FFFFFF'} />
      <rect x={290} y={1100} width={270} height={130} rx={10} fill={v ? '#5E5A73' : LIVRE.agua} />
      <rect x={300} y={1010} width={110} height={60} rx={22} fill={v ? '#6B7385' : '#FFF4D6'} />
      {/* planta (livre) / caixas (vape) */}
      {v ? (
        <g>
          <rect x={20} y={1150} width={70} height={80} rx={6} fill="#4A4F5E" />
          <rect x={30} y={1100} width={54} height={50} rx={6} fill="#555B6C" />
        </g>
      ) : (
        <g>
          <rect x={30} y={1150} width={60} height={80} rx={8} fill="#F2845C" />
          <path d="M60,1150 Q20,1090 40,1060 Q60,1110 60,1150 Q70,1080 100,1070 Q90,1120 60,1150" fill={LIVRE.acento} />
        </g>
      )}
      <rect x={-400} y={1230} width={1340} height={690} fill={v ? VAPE.fundo2 : '#D9C9B0'} />
      <rect x={-400} y={1230} width={1340} height={14} fill={v ? '#434C5E' : '#C7B597'} />
    </g>
  );
};
