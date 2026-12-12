import {staticFile} from 'remotion';
import {FPS} from './tema';

// Formato gerado por scripts/narrar.py (o mesmo vale para ElevenLabs ou voz gravada).
export type Palavra = {texto: string; inicio: number; fim: number; dado: string | null};
export type Fala = {
  i: number;
  voz: 'narrador' | 'bia';
  texto: string;
  inicio: number;
  fim: number;
  dados: {id: string; inicio: number; fim: number}[];
  palavras: Palavra[];
};
export type Narracao = {episodio: string; motor: string; duracao: number; falas: Fala[]};

export type EpProps = {ep: string; narracao: Narracao | null; musica: boolean};

export const RESPIRO = 1; // segundo de respiro no fim

// calculateMetadata: a duração do episódio vem do áudio.
export const metadadosDoAudio = async ({props}: {props: EpProps}) => {
  const r = await fetch(staticFile(`audio/${props.ep}.json`));
  if (!r.ok) throw new Error(`Falta public/audio/${props.ep}.json. Rode: python scripts/narrar.py ${props.ep}`);
  const narracao = (await r.json()) as Narracao;
  let musica = false;
  try {
    musica = (await fetch(staticFile('audio/musica.mp3'), {method: 'HEAD'})).ok;
  } catch {
    musica = false;
  }
  return {
    durationInFrames: Math.ceil((narracao.duracao + RESPIRO) * FPS),
    props: {...props, narracao, musica},
  };
};

export const seg = (frame: number) => frame / FPS;
export const quadro = (s: number) => Math.round(s * FPS);

const norm = (s: string) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]/g, '');

// Início (s) da primeira palavra da fala que bate com `palavra`; se não achar, `reserva` (fração da fala).
export const quando = (f: Fala, palavra: string, reserva = 0.5) => {
  const w = f.palavras.find((x) => norm(x.texto) === norm(palavra));
  return w ? w.inicio : f.inicio + (f.fim - f.inicio) * reserva;
};
