import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {SplitScreen} from './componentes/SplitScreen';
import {carregarFontes} from './fontes';
import {Bia} from './personagens/Bia';
import {Lucas} from './personagens/Lucas';
import {FONTE, LIVRE, VAPE} from './tema';

carregarFontes();

// Folha de personagens: confere o desenho, as expressões e as poses.
export const Teste: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#F4F4F4'}}>
      <SplitScreen
        esquerda={
          <g>
            <rect width={540} height={1920} fill={VAPE.fundo} />
            <rect y={1225} width={540} height={700} fill={VAPE.fundo2} />
            <Lucas versao="vape" x={270} y={1225} escala={0.92} pose="segurandoPod" expressao="cansado" maoD="pod" frame={frame} />
            {(['ansioso', 'triste', 'surpreso'] as const).map((e, i) => (
              <Lucas key={e} versao="vape" x={95 + i * 175} y={1760} escala={0.42} pose="maosNoBolso" expressao={e} frame={frame} podNoBolso />
            ))}
          </g>
        }
        direita={
          <g>
            <rect width={540} height={1920} fill={LIVRE.fundo} />
            <rect y={1225} width={540} height={700} fill={LIVRE.fundo2} />
            <Lucas versao="livre" x={200} y={1225} escala={0.92} pose="acenando" expressao="feliz" frame={frame} />
            <Bia x={440} y={1225} escala={0.82} pose="lupa" lupa expressao="sorriso" boca={0.6} frame={frame} />
            {(['confiante', 'sorriso', 'surpreso'] as const).map((e, i) => (
              <Lucas key={e} versao="livre" x={95 + i * 175} y={1760} escala={0.42} pose={i === 2 ? 'comemorando' : 'parado'} expressao={e} frame={frame} />
            ))}
          </g>
        }
      />
      <div style={{position: 'absolute', top: 1840, width: '100%', textAlign: 'center', fontFamily: FONTE, fontWeight: 700, fontSize: 30, color: '#999'}}>folha de personagens · teste</div>
    </AbsoluteFill>
  );
};
