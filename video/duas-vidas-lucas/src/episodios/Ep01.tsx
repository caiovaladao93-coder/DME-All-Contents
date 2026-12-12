import React from 'react';
import {AbsoluteFill, Audio, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {CardDado} from '../componentes/CardDado';
import {Chip} from '../componentes/Chip';
import {CTAFinal} from '../componentes/CTAFinal';
import {Gancho} from '../componentes/Gancho';
import {Legenda} from '../componentes/Legenda';
import {SplitScreen} from '../componentes/SplitScreen';
import {rampa, Troca} from '../componentes/Troca';
import {Campo} from '../cenarios/Campo';
import {Faculdade} from '../cenarios/Faculdade';
import {Festa} from '../cenarios/Festa';
import {Quarto} from '../cenarios/Quarto';
import {carregarFontes} from '../fontes';
import {EpProps, quando, seg} from '../narracao';
import {Amigo} from '../personagens/Amigo';
import {misturar, POSES} from '../personagens/corpo';
import {Lucas} from '../personagens/Lucas';
import {LIVRE, VAPE} from '../tema';

carregarFontes();

// Ep01 — "Só no rolê"
// Falas: 0 gancho · 1 festa · 2 semana seguinte · 3 seis meses · 4 o outro Lucas · 5 dado · 6 CTA
const PE = 1225; // linha dos pés nas cenas
const ESC = 0.92;

const AMIGO_A = {pele: '#8D5A3B', cabelo: '#1E1410', camisa: '#E0A458', calca: '#3A3F4B', penteado: 'raspado' as const};
const AMIGO_B = {pele: '#F1C7A5', cabelo: '#C98B3C', camisa: '#7FA7E0', calca: '#4A4F5E', penteado: 'liso' as const};
const AMIGO_C = {pele: '#C68B64', cabelo: '#2A1E18', camisa: '#E46F6F', calca: '#2F3B52', penteado: 'coque' as const};
// no lado vape, os figurantes ficam com cores apagadas
const apagar = (a: typeof AMIGO_A) => ({...a, camisa: '#6B7385', calca: '#434A5C'});

export const Ep01: React.FC<EpProps> = ({ep, narracao, musica}) => {
  const frame = useCurrentFrame();
  const t = seg(frame);
  if (!narracao) return null;
  const F = narracao.falas;
  const dado = F[5].dados[0];

  // momentos-chave tirados dos tempos da narração
  const tOferece = quando(F[1], 'ofereceu,', 0.6);
  const tSoHoje = quando(F[1], 'hoje".', 0.9);
  const tProprio = quando(F[2], 'próprio', 0.7);
  const tChute = F[3].inicio + 0.6;
  const tAgora = F[4].inicio;
  const tVida = quando(F[4], 'vida', 0.8);

  // ---------- lado esquerdo (com vape) ----------
  const esquerda = (
    <Troca
      t={t}
      trechos={[
        {
          de: 0,
          el: () => (
            <g>
              <rect x={-400} width={1340} height={1920} fill={VAPE.fundo} />
              <rect x={-400} y={1560} width={1340} height={360} fill={VAPE.fundo2} />
              <Lucas versao="vape" x={270} y={1560} escala={0.72} pose="maosNoBolso" expressao="cansado" frame={frame} podNoBolso />
            </g>
          ),
        },
        {
          de: F[1].inicio,
          el: () => {
            const pega = rampa(t, tOferece + 0.15, 0.4);
            const guarda = rampa(t, tOferece + 0.7, 0.4);
            const pose = misturar(misturar(POSES.parado, POSES.pegando, pega), POSES.segurandoPod, guarda);
            return (
              <g>
                <Festa lado="vape" frame={frame} />
                <Amigo {...apagar(AMIGO_A)} x={120} y={PE} escala={0.86} frame={frame} pose={misturar(POSES.parado, {...POSES.parado, bracoD: [62, 30]}, rampa(t, tOferece - 0.4, 0.4) * (1 - guarda))} maoD={pega < 0.95 ? 'pod' : null} semente={4} />
                <Lucas versao="vape" x={370} y={PE} escala={ESC} espelhar pose={pose} frame={frame} olhar={-0.6}
                  expressao={t > tSoHoje ? 'sorriso' : 'neutro'} maoD={pega >= 0.95 ? 'pod' : null} />
              </g>
            );
          },
        },
        {
          de: F[2].inicio,
          el: () => {
            const tem = t >= tProprio;
            return (
              <g>
                <Quarto lado="vape" frame={frame} />
                <Lucas versao="vape" x={250} y={PE} escala={ESC} pose={tem ? 'segurandoPod' : 'celular'} frame={frame}
                  expressao="neutro" maoD={tem ? 'pod' : 'caixa'} maoE={null} olhar={0.3} />
              </g>
            );
          },
        },
        {
          de: F[3].inicio,
          el: () => {
            // montagem: muda o lugar, o pod continua na mão
            const d = (F[3].fim - F[3].inicio) / 3;
            const k = Math.min(2, Math.floor((t - F[3].inicio) / d));
            const Cen = [Faculdade, Quarto, Festa][k];
            return (
              <g>
                <Cen lado="vape" frame={frame} />
                <Lucas versao="vape" x={270} y={PE} escala={ESC} pose={k === 1 ? 'podNaBoca' : 'segurandoPod'} frame={frame} expressao="cansado" maoD="pod" />
              </g>
            );
          },
        },
        {
          de: tAgora,
          el: () => (
            <g>
              <Faculdade lado="vape" frame={frame} />
              <Lucas versao="vape" x={270} y={PE} escala={ESC} pose="segurandoPod" frame={frame} expressao="cansado" maoD="pod" olhar={0.8} />
            </g>
          ),
        },
      ]}
    />
  );

  // ---------- lado direito (sem vape) ----------
  const direita = (
    <Troca
      t={t}
      trechos={[
        {
          de: 0,
          el: () => (
            <g>
              <rect x={-400} width={1340} height={1920} fill={LIVRE.fundo} />
              <rect x={-400} y={1560} width={1340} height={360} fill={LIVRE.fundo2} />
              <Lucas versao="livre" x={270} y={1560} escala={0.72} pose="parado" expressao="sorriso" frame={frame} />
            </g>
          ),
        },
        {
          de: F[1].inicio,
          el: () => {
            const recusa = rampa(t, tOferece + 0.15, 0.35);
            const pista = rampa(t, tSoHoje - 0.2, 0.4);
            const danca = misturar(POSES.dancando, {...POSES.dancando, bracoE: [120, 10], bracoD: [150, -30], pulo: 0}, (Math.sin(frame / 5) + 1) / 2);
            const pose = pista > 0 ? misturar(POSES.recusando, danca, pista) : misturar(POSES.parado, POSES.recusando, recusa);
            return (
              <g>
                <Festa lado="livre" frame={frame} />
                <Amigo {...AMIGO_A} x={120 - pista * 40} y={PE} escala={0.86} frame={frame} pose={misturar(POSES.parado, {...POSES.parado, bracoD: [62, 30]}, rampa(t, tOferece - 0.4, 0.4) * (1 - pista))} maoD="pod" semente={4} sorriso={false} />
                <Lucas versao="livre" x={370 + pista * 30} y={PE} escala={ESC} espelhar={pista < 0.5} pose={pose} frame={frame}
                  expressao={pista > 0.5 ? 'feliz' : 'sorriso'} olhar={pista > 0.5 ? 0 : -0.6} />
              </g>
            );
          },
        },
        {
          de: F[2].inicio,
          el: () => {
            const ri = (Math.sin(frame / 6) + 1) / 2;
            return (
              <g>
                <Faculdade lado="livre" frame={frame} />
                <Amigo {...AMIGO_B} x={95} y={PE} escala={0.84} frame={frame} pose={misturar(POSES.parado, POSES.conversando, ri)} semente={2} />
                <Amigo {...AMIGO_C} x={450} y={PE} escala={0.84} frame={frame} pose="parado" semente={6} />
                <Lucas versao="livre" x={275} y={PE} escala={ESC} pose={misturar(POSES.parado, POSES.conversando, ri)} expressao="feliz" frame={frame} />
              </g>
            );
          },
        },
        {
          de: F[3].inicio,
          el: () => {
            const chute = rampa(t, tChute - 0.25, 0.2) * (1 - rampa(t, tChute + 0.25, 0.3));
            const voo = interpolate(t, [tChute, tChute + 0.7], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
            const gol = t > tChute + 0.75;
            const bx = interpolate(voo, [0, 1], [300, 190]);
            const by = interpolate(voo, [0, 1], [1210, 800]) - Math.sin(voo * Math.PI) * 120;
            return (
              <g>
                <Campo lado="livre" frame={frame} />
                <Lucas versao="livre" x={390} y={PE} escala={ESC} espelhar pose={gol ? misturar(POSES.parado, POSES.comemorando, rampa(t, tChute + 0.75, 0.3)) : misturar(POSES.parado, POSES.chutando, chute)}
                  expressao={gol ? 'feliz' : 'sorriso'} frame={frame} olhar={-0.5} />
                <g transform={`translate(${bx},${by}) rotate(${voo * 540}) scale(${1 - voo * 0.4})`}>
                  <circle r={26} fill="#FFFFFF" />
                  <path d="M0,-9 L8.5,-2.8 L5.3,7.3 L-5.3,7.3 L-8.5,-2.8 Z" fill="#26313A" />
                </g>
              </g>
            );
          },
        },
        {
          de: tAgora,
          el: () => {
            const vibra = (Math.sin(frame / 4) + 1) / 2;
            const pose = t > tVida ? misturar(POSES.acenando, {...POSES.acenando, bracoD: [130, -70]}, vibra) : misturar(POSES.comemorando, {...POSES.comemorando, pulo: 0}, vibra);
            return (
              <g>
                <Campo lado="livre" frame={frame} />
                <Amigo {...AMIGO_B} x={60} y={PE} escala={0.8} frame={frame} pose={misturar(POSES.comemorando, POSES.parado, vibra)} semente={2} />
                <Amigo {...AMIGO_C} x={480} y={PE} escala={0.8} frame={frame} pose={misturar(POSES.parado, POSES.comemorando, vibra)} semente={6} />
                <Lucas versao="livre" x={270} y={PE} escala={ESC} pose={pose} expressao="feliz" frame={frame} />
              </g>
            );
          },
        },
      ]}
    />
  );

  // foco no "outro Lucas": a divisória anda para a esquerda e volta no dado
  const foco = rampa(t, tAgora, 0.45) * (1 - rampa(t, F[5].inicio - 0.2, 0.4));
  const divisao = 540 - 230 * foco;
  const veuDado = rampa(t, dado.inicio - 0.1, 0.3);

  return (
    <AbsoluteFill style={{background: VAPE.fundo}}>
      <Audio src={staticFile(`audio/${ep}.mp3`)} />
      {musica && <Audio src={staticFile('audio/musica.mp3')} volume={(f) => (seg(f) < narracao.duracao ? 0.08 : 0.15)} />}

      <SplitScreen esquerda={esquerda} direita={direita} divisao={divisao} escurecer={[0.4 * foco + 0.45 * veuDado, 0.45 * veuDado]} />
      <Chip texto="SEMANA SEGUINTE" t={t} de={F[2].inicio} ate={F[2].fim + 0.2} />
      <Chip texto="6 MESES DEPOIS" t={t} de={F[3].inicio} ate={F[3].fim + 0.2} />

      <Gancho fala={F[0]} top={500} />
      <CardDado id={dado.id} inicio={dado.inicio} fim={F[5].fim} />
      <CTAFinal inicio={F[6].inicio} />
      <Legenda falas={F} desde={F[1].inicio} />
    </AbsoluteFill>
  );
};
