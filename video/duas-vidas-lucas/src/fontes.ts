import {continueRender, delayRender, staticFile} from 'remotion';

// Montserrat local (OFL): 700 (legendas) e 800 (títulos).
const arquivos = [
  ['700', 'montserrat-latin-700-normal.woff2'],
  ['700', 'montserrat-latin-ext-700-normal.woff2'],
  ['800', 'montserrat-latin-800-normal.woff2'],
  ['800', 'montserrat-latin-ext-800-normal.woff2'],
] as const;

let carregado = false;
export const carregarFontes = () => {
  if (carregado || typeof document === 'undefined') return;
  carregado = true;
  const h = delayRender('Montserrat');
  Promise.all(
    arquivos.map(([peso, arq]) => {
      const f = new FontFace('Montserrat', `url(${staticFile(`fonts/${arq}`)}) format('woff2')`, {weight: peso});
      return f.load().then((x) => document.fonts.add(x));
    }),
  )
    .then(() => continueRender(h))
    .catch((e) => {
      console.error(e);
      continueRender(h);
    });
};
