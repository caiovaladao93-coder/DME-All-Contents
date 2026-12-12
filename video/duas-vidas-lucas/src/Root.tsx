import React from 'react';
import {Composition} from 'remotion';
import {Ep01} from './episodios/Ep01';
import {EpProps, metadadosDoAudio} from './narracao';
import {FPS, H, W} from './tema';
import {Teste} from './Teste';

// Cada episódio é uma composition; a duração vem do áudio (calculateMetadata).
const ep = (id: string): EpProps => ({ep: id, narracao: null, musica: false});

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Ep01" component={Ep01} width={W} height={H} fps={FPS} durationInFrames={30 * 35} defaultProps={ep('ep01')} calculateMetadata={metadadosDoAudio} />
    <Composition id="Teste" component={Teste} width={W} height={H} fps={FPS} durationInFrames={60} />
  </>
);
