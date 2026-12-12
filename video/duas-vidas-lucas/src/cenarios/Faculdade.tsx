import React from 'react';
import {LIVRE, Lado, VAPE} from '../tema';

// Corredor da faculdade: janelas, mural e armários.
export const Faculdade: React.FC<{lado: Lado; frame: number}> = ({lado}) => {
  const v = lado === 'vape';
  return (
    <g>
      <rect x={-400} width={1340} height={1920} fill={v ? VAPE.fundo : LIVRE.fundo} />
      {[40, 200, 360].map((x) => (
        <g key={x}>
          <rect x={x} y={450} width={140} height={300} rx={8} fill={v ? '#3B4252' : '#C9ECFF'} />
          <path d={`M${x + 70},450 L${x + 70},750`} stroke={v ? '#2E3440' : '#FFFFFF'} strokeWidth={8} />
          {!v && <path d={`M${x + 10},700 Q${x + 40},650 ${x + 70},700 Q${x + 100},640 ${x + 130},700 L${x + 130},742 L${x + 10},742 Z`} fill={LIVRE.acento} opacity={0.5} />}
        </g>
      ))}
      {/* mural */}
      <rect x={60} y={800} width={180} height={120} rx={6} fill={v ? '#4C566A' : '#F4E1C1'} />
      {[[75, 815, '#7B6D8D', '#FFC857'], [150, 830, '#5E6779', '#F2845C'], [95, 865, '#6B7385', '#2BB673']].map(([x, y, cv, cl], i) => (
        <rect key={i} x={x as number} y={y as number} width={56} height={40} fill={(v ? cv : cl) as string} transform={`rotate(${i * 5 - 4},${x},${y})`} />
      ))}
      {/* armários */}
      {[300, 380, 460].map((x) => (
        <g key={x}>
          <rect x={x} y={830} width={74} height={400} fill={v ? '#434C5E' : '#9FD9C9'} />
          <rect x={x + 54} y={1000} width={8} height={40} rx={3} fill={v ? '#2E3440' : '#FFFFFF'} />
          <path d={`M${x + 14},860 L${x + 60},860 M${x + 14},876 L${x + 60},876`} stroke={v ? '#2E3440' : '#FFFFFF'} strokeWidth={4} />
        </g>
      ))}
      <rect x={-400} y={1230} width={1340} height={690} fill={v ? VAPE.fundo2 : '#CDEDE5'} />
      <rect x={-400} y={1230} width={1340} height={12} fill={v ? '#434C5E' : '#B5E0D4'} />
    </g>
  );
};
