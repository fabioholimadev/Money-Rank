// Diário de Bordo Científico, versão 2.0, seção 7.
export const JOURNEY = [
  [
    "2026-05-26",
    "26–27 de maio de 2026",
    "Diagnóstico na ETE JBL",
    "O 3º DS A respondeu a um questionário sobre consumo, publicidade, tributos e serviços públicos. As respostas orientaram os temas discutidos em sala."
  ],
  [
    "2026-05-28",
    "28 de maio a 4 de junho de 2026",
    "Consumo, saúde e cidadania",
    "A roda de conversa O Perigo Doce conectou rótulos e ultraprocessados à saúde pública. Um quiz e o estudo de caso O Custo do Vício retomaram o conteúdo com discussão em grupo."
  ],
  [
    "2026-06",
    "Junho e julho de 2026",
    "Das aulas à plataforma",
    "A equipe começou a transformar as atividades de sala em trilhas digitais e a estruturar a proposta de um jogo híbrido para o Espaço CRIA."
  ],
  [
    "2026-08-07",
    "6 a 14 de agosto de 2026",
    "Primeiras regras do tabuleiro",
    "Após o kickoff do edital FACEPE, a equipe discutiu dois percursos para o jogo e revisou as mecânicas para reduzir a complexidade antes dos testes."
  ],
  [
    "2026-10-03",
    "3 a 14 de outubro de 2026",
    "Regras V3 e prototipagem",
    "A terceira versão das regras detalhou o papel do mestre e o circuito do dinheiro. Na bancada do CRIA, a equipe experimentou ferramentas e componentes eletrônicos."
  ],
  [
    "2026-10-20",
    "20 e 21 de outubro de 2026",
    "Semana de Tecnologia",
    "Na 9ª Semana de Tecnologia da ETE JBL, a equipe expôs o projeto e apresentou a versão em Unity. A oficina Dados Delas usou atividades com correção explicativa e competição por equipes."
  ],
  [
    "2026-11-18",
    "18 e 19 de novembro de 2026",
    "Fabricação do primeiro kit",
    "A equipe registrou a impressão 3D de componentes, 16 peões em quatro cores e a preparação da cortadora a laser para fabricar a estrutura."
  ],
  [
    "2026-11-20",
    "Até 20 de novembro de 2026",
    "Classificação para a Ciência Jovem",
    "O diário registra a classificação para a etapa presencial da 32ª Ciência Jovem e a revisão da documentação e dos materiais de demonstração."
  ]
];

const photos = import.meta.glob('../assets/landing/*.jpg', {
  eager: true, query: '?url', import: 'default',
});

const asset = (name) => photos[`../assets/landing/${name}.jpg`];

export const CRIA_CARDS = [
  ['cria-reuniao-tabuleiro', 'Primeiros esboços do tabuleiro', 'Equipe reunida ao redor de um tabuleiro impresso em papel', 'Discussão de regras e percursos do jogo no Espaço CRIA.'],
  ['cria-oficina-mdf', 'Trabalho na bancada', 'Trabalho de prototipagem com ferramentas e componentes sobre uma bancada', 'Registro de 14 de outubro no Espaço CRIA. Diário de Bordo, figura 4.'],
  ['cria-eletronica', 'Experimentação com eletrônica', 'Componentes eletrônicos sobre a bancada', 'Experimentos de 14 de outubro. Diário de Bordo, figura 3.'],
  ['cria-impressao-3d', 'Impressão 3D', 'Impressora 3D produzindo componentes azuis', 'Impressão de componentes em 18 de novembro. Diário de Bordo, figura 7.'],
  ['cria-peoes', 'Peões e montagem', 'Peões de quatro cores separados para montagem', 'O diário documenta 16 peões em quatro cores. Figura 8.'],
  ['cria-corte-laser', 'Preparação do corte a laser', 'Cortadora a laser usada na preparação do tabuleiro', 'Preparação da fabricação em 19 de novembro. Diário de Bordo, figura 9.'],
].flatMap(([name, title, alt, caption]) => {
  const imgUrl = asset(name);
  return imgUrl ? [{ imgUrl, alt, title, caption, linkUrl: imgUrl }] : [];
});

export const JOURNEY_PHOTOS = {
  '2026-08-07': asset('cria-reuniao-tabuleiro'),
  '2026-10-03': asset('cria-eletronica'),
  '2026-10-20': asset('semana-tecnologia-unity'),
  '2026-11-18': asset('cria-impressao-3d'),
};
