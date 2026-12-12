import React from 'react';
import {FONTE, H, W} from '../tema';

// Tela dividida: cada lado recebe conteúdo SVG em coordenadas 540 x 1920.
// `divisao` (px) move a linha branca; o conteúdo de cada lado fica centralizado no seu painel.
export const SplitScreen: React.FC<{
  esquerda: React.ReactNode;
  direita: React.ReactNode;
  divisao?: number;
  rotulo?: boolean;
  escurecer?: [number, number]; // opacidade de um véu escuro sobre cada lado
}> = ({esquerda, direita, divisao = W / 2, rotulo = true, escurecer = [0, 0]}) => {
  const painel = (conteudo: React.ReactNode, x: number, w: number, veu: number) => (
    <div style={{position: 'absolute', left: x, top: 0, width: w, height: H, overflow: 'hidden'}}>
      <svg width={540} height={H} viewBox={`0 0 540 ${H}`} style={{position: 'absolute', left: (w - 540) / 2, top: 0, overflow: 'visible'}}>
        {conteudo}
      </svg>
      {veu > 0 && <div style={{position: 'absolute', inset: 0, background: '#11141A', opacity: veu}} />}
    </div>
  );
  return (
    <div style={{position: 'absolute', inset: 0}}>
      {painel(esquerda, 0, divisao, escurecer[0])}
      {painel(direita, divisao, W - divisao, escurecer[1])}
      <div style={{position: 'absolute', left: divisao - 4, top: 0, width: 8, height: H, background: '#FFFFFF', boxShadow: '0 0 0 2px rgba(0,0,0,0.12)'}} />
      {rotulo && <RotuloSplit divisao={divisao} />}
    </div>
  );
};

// "COM VAPE | SEM VAPE" logo abaixo da área de interface do topo (y > 250).
export const RotuloSplit: React.FC<{divisao?: number; opacidade?: number}> = ({divisao = W / 2, opacidade = 1}) => {
  const estilo: React.CSSProperties = {
    position: 'absolute', top: 278, fontFamily: FONTE, fontWeight: 800, fontSize: 40, letterSpacing: 2,
    padding: '10px 22px', borderRadius: 40, whiteSpace: 'nowrap', transform: 'translateX(-50%)', opacity: opacidade,
  };
  return (
    <>
      <div style={{...estilo, left: Math.min(divisao / 2, divisao - 150), background: '#7B6D8D', color: '#FFFFFF'}}>COM VAPE</div>
      <div style={{...estilo, left: Math.max(divisao + (W - 120 - divisao) / 2, divisao + 150), background: '#2BB673', color: '#FFFFFF'}}>SEM VAPE</div>
    </>
  );
};
