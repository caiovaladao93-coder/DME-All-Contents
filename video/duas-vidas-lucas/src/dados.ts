// Banco de dados permitidos. Só estes números e afirmações podem ir para a tela e para a narração.
// `destaque` é o número grande do card e sai do próprio `texto` (não é dado novo).
// `confirmar: true` bloqueia o narrar.py e o render do episódio que usar o dado.
export type Dado = {
  id: string;
  texto: string;
  narracao: string;
  fonte: string;
  confirmar: boolean;
  destaque?: string;
};

export const dados: Dado[] = [
  {
    id: "ibge-experimentacao",
    texto: "A experimentação de vape entre estudantes de 13 a 17 anos quase dobrou: de 16,8% em 2019 para 29,6% em 2024",
    narracao: "No Brasil, quase três em cada dez estudantes de 13 a 17 anos já experimentaram vape.",
    fonte: "IBGE, PeNSE 2024",
    confirmar: false,
    destaque: "29,6%",
  },
  {
    id: "proibicao",
    texto: "A venda de cigarro eletrônico é proibida no Brasil desde 2009",
    narracao: "E detalhe: a venda de vape é proibida no Brasil desde 2009.",
    fonte: "Anvisa",
    confirmar: false,
    destaque: "2009",
  },
  {
    id: "custo-anual",
    texto: "Gastando R$ [VALOR] por semana, são R$ [VALOR x 52] por ano",
    narracao: "em um ano, foram [VALOR x 52] reais.",
    fonte: "Cálculo do perfil",
    confirmar: true, // preencher o valor médio gasto por semana
  },
  {
    id: "nicotina-dependencia",
    texto: "[Dado sobre nicotina e dependência]",
    narracao: "[Frase falada sobre nicotina e dependência]",
    fonte: "INCA",
    confirmar: true,
  },
  {
    id: "aerossol",
    texto: "[Dado sobre substâncias tóxicas no aerossol do vape]",
    narracao: "[Frase falada sobre o que tem no aerossol]",
    fonte: "INCA / Ministério da Saúde",
    confirmar: true,
  },
];

export const dado = (id: string): Dado => {
  const d = dados.find((x) => x.id === id);
  if (!d) throw new Error(`Dado "${id}" não existe em dados.ts`);
  if (d.confirmar) throw new Error(`Dado "${id}" está com confirmar: true. Confirme antes de renderizar.`);
  return d;
};
