import React from 'react';
import {LIVRE, Lado, VAPE} from '../tema';

// Festa da faculdade. Lado vape: luz apagada e fria. Lado livre: bandeirinhas e luzes quentes.
export const Festa: React.FC<{lado: Lado; frame: number}> = ({lado, frame}) => {
  const v = lado === 'vape';
  const cores = v ? ['#5E6779', '#7B6D8D', '#4C566A'] : [LIVRE.amarelo, LIVRE.acento, '#F2845C', LIVRE.agua];
  return (
    <g>
      <rect x={-400} width={1340} height={1920} fill={v ? VAPE.fundo : LIVRE.fundo} />
      {/* luzes de palco */}
      {[90, 270, 450].map((x, i) => {
        const a = Math.sin(frame / 22 + i * 2) * 14;
        return <path key={i} d={`M${x},360 L${x - 150 + a * 3},1230 L${x + 150 + a * 3},1230 Z`} fill={cores[i % cores.length]} opacity={v ? 0.12 : 0.18} />;
      })}
      {/* varal de luzes / bandeirinhas */}
      <path d="M-10,430 Q270,520 550,430" stroke={v ? '#4C566A' : '#1F3B36'} strokeWidth={3} fill="none" />
      {Array.from({length: 10}).map((_, i) => {
        const x = 20 + i * 54;
        const y = 430 + Math.sin((x / 540) * Math.PI) * 66;
        return v ? (
          <circle key={i} cx={x} cy={y + 10} r={9} fill={cores[i % 3]} opacity={0.5 + 0.2 * Math.sin(frame / 10 + i)} />
        ) : (
          <path key={i} d={`M${x - 18},${y} L${x + 18},${y} L${x},${y + 38} Z`} fill={cores[i % cores.length]} />
        );
      })}
      {/* caixa de som */}
      <rect x={430} y={980} width={90} height={250} rx={10} fill={v ? '#3B4252' : '#1F3B36'} />
      <circle cx={475} cy={1060} r={28} fill={v ? '#2E3440' : '#2E4B45'} />
      <circle cx={475} cy={1160} r={36} fill={v ? '#2E3440' : '#2E4B45'} />
      {/* pista */}
      <rect x={-400} y={1230} width={1340} height={690} fill={v ? VAPE.fundo2 : LIVRE.fundo2} />
      {Array.from({length: 6}).map((_, i) => (
        <rect key={i} x={i * 90} y={1230} width={90} height={40} fill={v ? '#434C5E' : i % 2 ? '#BDE5DA' : '#D6F0E9'} />
      ))}
    </g>
  );
};
