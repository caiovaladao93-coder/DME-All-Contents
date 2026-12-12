import React from 'react';
import {LIVRE, Lado, VAPE} from '../tema';

// Campo de futebol ao ar livre.
export const Campo: React.FC<{lado: Lado; frame: number}> = ({lado, frame}) => {
  const v = lado === 'vape';
  return (
    <g>
      <rect x={-400} width={1340} height={1920} fill={v ? VAPE.fundo : '#DDF3FB'} />
      {!v && <circle cx={420} cy={520} r={60} fill={LIVRE.amarelo} />}
      {!v &&
        [0, 1].map((i) => (
          <g key={i} transform={`translate(${((frame * 0.4 + i * 280) % 700) - 120},${600 + i * 90})`}>
            <ellipse cx={0} cy={0} rx={60} ry={22} fill="#FFFFFF" />
            <ellipse cx={30} cy={-12} rx={34} ry={20} fill="#FFFFFF" />
          </g>
        ))}
      <rect x={-400} y={860} width={1340} height={1060} fill={v ? '#3E4A47' : LIVRE.acento} />
      {Array.from({length: 6}).map((_, i) => (
        <rect key={i} y={860 + i * 110} width={540} height={55} fill={v ? '#44504D' : '#35C281'} />
      ))}
      {/* trave */}
      <path d="M90,700 L90,900 M90,700 L330,700 L330,900" stroke="#FFFFFF" strokeWidth={12} fill="none" strokeLinecap="round" />
      <path d="M100,710 L320,710 L320,890 L100,890 Z" fill="none" stroke="#FFFFFF" strokeWidth={2} opacity={0.6} strokeDasharray="10 10" />
      <path d="M0,1230 L540,1230" stroke="#FFFFFF" strokeWidth={6} opacity={0.6} />
    </g>
  );
};
