import { useEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import AccountTreeRounded from '@mui/icons-material/AccountTreeRounded';
import ArrowForwardRounded from '@mui/icons-material/ArrowForwardRounded';
import CloseRounded from '@mui/icons-material/CloseRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import Instagram from '@mui/icons-material/Instagram';
import LinkedIn from '@mui/icons-material/LinkedIn';
import MailOutlineRounded from '@mui/icons-material/MailOutlineRounded';
import MenuRounded from '@mui/icons-material/MenuRounded';
import SchoolRounded from '@mui/icons-material/SchoolRounded';
import { BrandMark, BrandWordmark } from '../components/BrandIdentity';
import ThemeToggle from '../components/ThemeToggle';
import { Capybara, Icon, Pawn, PixelGround } from '../components/ui/pixel-sprites';

/*
 * Página pública da Money Rank. Fotos e números vêm do Relatório Técnico
 * Final (Edital FACEPE nº 19/2026, processo ARC-0627-7.08/26) e do Diário de
 * Bordo da 32ª Ciência Jovem. As imagens ficam em public/landing/fotos.
 */

const PHOTO = (name) => `/landing/fotos/${name}.webp`;

const NAV_ITEMS = [
  ['O problema', '#problema'],
  ['O jogo', '#jogo'],
  ['Feito na escola', '#maker'],
  ['Conquistas', '#conquistas'],
  ['Para escolas', '#escolas'],
  ['Equipe', '#equipe'],
];

const CONTACTS = [
  ['Instagram', '@money.rank', 'https://www.instagram.com/money.rank/', Instagram],
  ['E-mail', 'startup.moneyrank@gmail.com', 'mailto:startup.moneyrank@gmail.com', MailOutlineRounded],
];

const HUD = [
  ['trophy', 2, 'º lugar', '32ª Ciência Jovem'],
  ['star', 48, ' partidas', 'testadas com estudantes'],
  ['coin', 360, ' moedas', 'impressas em 3D'],
  ['heart', 36, ' casas', 'no percurso do tabuleiro'],
];

// Moedas do hero: posição em % e atraso da animação. Clicar "coleta" a moeda.
const HERO_COINS = [[90, 14, 0], [6, 12, 0.4], [62, 74, 0.9], [93, 56, 1.3], [74, 8, 1.7]];

const reducedMotion = () => typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;

// Revela os blocos marcados com data-reveal quando entram na tela, como itens
// surgindo numa fase de jogo. Sem IntersectionObserver, tudo fica visível.
function useReveal(rootRef) {
  useEffect(() => {
    const root = rootRef.current;
    if (!root || !('IntersectionObserver' in window) || reducedMotion()) return undefined;
    root.classList.add('lp-anim');
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
    root.querySelectorAll('[data-reveal]').forEach((element) => observer.observe(element));
    return () => observer.disconnect();
  }, [rootRef]);
}

// Placar que conta até o valor quando aparece na tela.
function ScoreCounter({ value, suffix }) {
  const ref = useRef(null);
  const [shown, setShown] = useState(value);
  useEffect(() => {
    const element = ref.current;
    if (!element || !('IntersectionObserver' in window) || reducedMotion()) return undefined;
    let frame = 0;
    const observer = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) return;
      observer.disconnect();
      const start = performance.now();
      const tick = (time) => {
        const progress = Math.min(1, (time - start) / 1100);
        setShown(Math.round(value * (1 - (1 - progress) ** 3)));
        if (progress < 1) frame = requestAnimationFrame(tick);
      };
      setShown(0);
      frame = requestAnimationFrame(tick);
    }, { threshold: 0.6 });
    observer.observe(element);
    return () => { observer.disconnect(); cancelAnimationFrame(frame); };
  }, [value]);
  return <strong ref={ref} className="block text-xl leading-tight text-(--mr-text) sm:text-2xl" style={{ fontFamily: 'var(--font-pixel)' }}>{shown}{suffix}</strong>;
}

function HeroCoins() {
  const [taken, setTaken] = useState([]);
  const collect = (index) => setTaken((list) => (list.includes(index) ? list : [...list, index]));
  return (
    <>
      {HERO_COINS.map(([left, top, delay], index) => (
        <button key={index} type="button" tabIndex={-1} aria-hidden="true" onClick={() => collect(index)}
          className={`lp-coin ${taken.includes(index) ? 'lp-coin-taken' : ''} ${index > 2 ? 'hidden sm:block' : ''}`}
          style={{ left: `${left}%`, top: `${top}%`, animationDelay: `${delay}s` }}>
          <span className="lp-coin-spin" style={{ animationDelay: `${delay}s` }}><Icon name="coin" size={6} /></span>
          <span className="lp-plus">+10</span>
        </button>
      ))}
      {taken.length > 0 && (
        <p className="lp-score" aria-live="polite"><Icon name="coin" size={3} /> {taken.length * 10} CapiCoins</p>
      )}
    </>
  );
}

const BOARD_PARTS = [
  ['Percurso externo', '36 casas de trabalho, consumo, tributos e imprevistos. Cada parada pede uma decisão sobre o dinheiro do seu personagem.'],
  ['Percurso interno', 'Uma corrida até o centro. Você só avança aqui quando faz boas escolhas lá fora.'],
  ['Cofre Público', 'Os impostos da partida caem num cofre com Arduino e display. A mesa decide junta onde aplicar o dinheiro.'],
  ['Profissões e atributos', 'Reserva, Cidadania, Conhecimento, Dívidas, e até Cortisol e Toxina: a saúde também entra na conta.'],
];

const PIECES = [
  ['peoes', '16 peões em quatro cores, modelados e impressos pelos estudantes.'],
  ['porta-moedas', 'Porta-moedas com moedas de 1 a 500, cada valor com sua cor.'],
  ['fichas', 'Fichas de personagem e cartas das casas do tabuleiro.'],
];

const FIGITAL = [
  ['Tabuleiro físico', 'MDF cortado a laser, acrílico e peças em 3D. A conversa acontece em volta da mesa.'],
  ['App da partida', 'Feito em Unity, ajuda o mestre a aplicar as regras e registrar cada rodada.'],
  ['Plataforma web', 'Trilhas, desafios, CapiCoins, ranking por escola e painel para o professor acompanhar a turma.'],
];

const MAKER = [
  ['capivara-3d', 'Personagens modelados em 3D', 'row-span-2'],
  ['impressao-3d', 'Moedas saindo da impressora 3D', ''],
  ['laser', 'Corte a laser da estrutura em MDF', 'row-span-2'],
  ['eletronica', 'Programação do Arduino', 'row-span-2'],
  ['cofre', 'Cofre Público com display OLED', ''],
  ['oficina-1', 'Primeira reunião do jogo no Espaço CRIA', 'col-span-2'],
  ['oficina-2', 'Testando as regras em grupo', 'col-span-2'],
];

const JOURNEY = [
  ['Mai 2026', 'Diagnóstico', 'A turma do 3º ano de Desenvolvimento de Sistemas responde sobre consumo, saúde e impostos.'],
  ['Jun 2026', 'Oficinas', 'O Perigo Doce e O Custo do Vício levam rótulos, álcool e cigarro para a discussão sobre o SUS.'],
  ['Ago 2026', 'Espaço CRIA', 'Com apoio da FACEPE, nasce o tabuleiro híbrido: percurso externo e corrida ao centro.'],
  ['Out 2026', 'Protótipo', 'Regras V3, cofre separado do banco e as primeiras partidas de teste.'],
  ['Dez 2026', '2º lugar', 'Tabuleiro, peças e app na 32ª Ciência Jovem, em Caruaru.'],
  ['2027', 'Próxima fase', 'Plataforma nas turmas da escola e apresentação no LIYSF, em Londres.'],
];

const AUDIENCES = [
  [SchoolRounded, 'Estudantes', 'Trilhas curtas, desafios com explicação e CapiCoins virtuais. Sem dinheiro real.'],
  [GroupsRounded, 'Professores', 'Painel por aluno e por turma, oficinas com equipes e QR Code, e um estúdio para montar atividades.'],
  [AccountTreeRounded, 'Escolas', 'As turmas competem entre si. A escola escolhe o período do ranking e como premiar.'],
];

// As fotos ficam em public/landing/equipe/<arquivo>.webp. Sem o arquivo, o
// cartão mostra as iniciais. Links: preencha linkedin, instagram e lattes com a
// URL completa; enquanto estiverem vazios, o ícone aparece apagado e sem link.
const person = (initials, name, role, file, links = {}) => ({ initials, name, role, src: `/landing/equipe/${file}.webp`, links });

const TEAM_GROUPS = [
  {
    id: 'fundadores',
    title: 'Sócios e fundadores',
    note: 'Quem criou a Money Rank e responde pela empresa.',
    featured: true,
    people: [
      person('S', 'Syllas Nascimento', 'Coordenador geral e CEO', 'syllas'),
      person('FL', 'Fabio de Lima', 'Programador e CTO', 'fabio-de-lima'),
      person('MV', 'Maria Vitória', 'Designer e COO', 'maria-vitoria'),
    ],
  },
  {
    id: 'professores',
    title: 'Professores auxiliares e voluntários',
    note: 'Professores da ETE que acompanham as turmas e as oficinas.',
    people: [
      person('AV', 'Anderson Vieira', 'Coordenador auxiliar', 'anderson-vieira'),
      person('CC', 'Cíntia Cristina', 'Professora voluntária', 'cintia-cristina'),
      person('DB', 'Danilo Barbosa', 'Professor voluntário', 'danilo-barbosa'),
    ],
  },
  {
    id: 'cria',
    title: 'Equipe do Espaço CRIA',
    note: 'Bolsistas que constroem o jogo, as peças e o sistema.',
    people: [
      person('DM', 'Diógenes Melo', 'Bolsista · programador', 'diogenes-melo'),
      person('LN', 'Laura Nislyne', 'Bolsista · designer', 'laura-nislyne'),
      person('GH', 'Gabriel Holanda', 'Bolsista · designer', 'gabriel-holanda'),
      person('VG', 'Vitor Gabriel', 'Bolsista · designer', 'vitor-gabriel'),
    ],
  },
];

const SOCIAL = [
  ['linkedin', 'LinkedIn', LinkedIn],
  ['instagram', 'Instagram', Instagram],
  ['lattes', 'Currículo Lattes', null],
];

const FAQ = [
  ['A Money Rank usa dinheiro real?', 'Não. CapiCoins, moedas do tabuleiro e prêmios dentro da plataforma são fictícios e existem só na experiência educativa.'],
  ['Preciso do tabuleiro para usar a plataforma?', 'Não. A plataforma funciona sozinha no computador ou no celular. O tabuleiro é usado em oficinas e aulas com mediação do professor.'],
  ['Para quem é?', 'Estudantes do ensino médio, professores que querem trabalhar educação financeira e fiscal, e escolas que querem acompanhar as turmas.'],
  ['Como uma escola participa?', 'A escola é cadastrada pela equipe, recebe os professores responsáveis e cria as turmas. O acesso de validação está aberto para participantes autorizados.'],
];

function SectionTitle({ eyebrow, title, children, centered = false }) {
  return (
    <div className={centered ? 'mx-auto max-w-3xl text-center' : 'max-w-2xl'}>
      <p className="mr-eyebrow">{eyebrow}</p>
      <h2 className="mt-3 text-3xl leading-tight text-(--mr-text) sm:text-[2.6rem]">{title}</h2>
      {children && <p className="mt-4 text-base leading-relaxed text-(--mr-text-muted) sm:text-lg">{children}</p>}
    </div>
  );
}

function Section({ id, muted = false, className = '', children }) {
  return (
    <section id={id} className={`relative scroll-mt-20 px-5 py-20 sm:px-8 sm:py-24 ${muted ? 'bg-(--mr-surface-muted)' : ''} ${className}`}>
      <div className="relative mx-auto max-w-6xl" data-reveal>{children}</div>
    </section>
  );
}

function Photo({ name, alt, caption, className = '', imgClassName = '', priority = false }) {
  return (
    <figure className={`lp-photo group ${className}`}>
      <img src={PHOTO(name)} alt={alt} loading={priority ? 'eager' : 'lazy'} decoding="async" className={`h-full w-full object-cover transition-transform duration-500 group-hover:scale-[1.03] ${imgClassName}`} />
      {caption && <figcaption>{caption}</figcaption>}
    </figure>
  );
}

function Portrait({ initials, name, src }) {
  const [imageUnavailable, setImageUnavailable] = useState(false);
  if (src && !imageUnavailable) {
    return <img src={src} alt={`Retrato de ${name}`} className="lp-portrait object-cover" onError={() => setImageUnavailable(true)} />;
  }
  return <div className="lp-portrait flex items-center justify-center bg-(--mr-accent-soft) text-xl text-(--mr-accent-ink)" style={{ fontFamily: 'var(--font-pixel)' }} role="img" aria-label={`Foto de ${name} em breve`}>{initials}</div>;
}

function SocialLinks({ name, links }) {
  return (
    <div className="mt-4 flex justify-center gap-2">
      {SOCIAL.map(([key, label, SvgIcon]) => {
        const href = links[key];
        const content = SvgIcon ? <SvgIcon sx={{ fontSize: 18 }} /> : <span className="text-[11px] font-bold leading-none" style={{ fontFamily: 'var(--font-pixel)' }}>Lattes</span>;
        const className = `lp-social ${SvgIcon ? 'w-9' : 'px-2'}`;
        return href
          ? <a key={key} href={href} target="_blank" rel="noreferrer" className={className} aria-label={`${label} de ${name}`}>{content}</a>
          : <span key={key} className={`${className} is-off`} title={`${label}: em breve`} aria-hidden="true">{content}</span>;
      })}
    </div>
  );
}

function PixelBar({ label, value, tone }) {
  const filled = Math.round(value / 5);
  return (
    <div>
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-sm font-bold text-(--mr-text-soft)">{label}</span>
        <span className="text-3xl text-(--mr-text)" style={{ fontFamily: 'var(--font-pixel)' }}>{value}%</span>
      </div>
      <div className="mt-2 grid grid-cols-20 gap-[3px]" aria-hidden="true">
        {Array.from({ length: 20 }, (_, index) => <i key={index} className={`lp-cell ${index < filled ? `lp-cell-on ${tone}` : ''}`} style={{ '--i': index }} />)}
      </div>
    </div>
  );
}

export default function LandingPage() {
  const [menuOpen, setMenuOpen] = useState(false);
  const pageRef = useRef(null);
  useReveal(pageRef);

  return (
    <div id="inicio" ref={pageRef} className="min-h-screen bg-(--mr-canvas) text-(--mr-text)">
      <style>{LANDING_CSS}</style>
      <header className="sticky top-0 z-50 border-b-[3px] border-(--mr-line) bg-(--mr-canvas)/90 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-5 py-3 sm:px-8">
          <a href="#inicio" className="flex items-center gap-3" aria-label="Money Rank, voltar ao início">
            <BrandMark className="h-11 w-11" alt="" />
            <BrandWordmark className="hidden h-9 sm:block" alt="" />
          </a>
          <nav className="hidden items-center gap-6 lg:flex" aria-label="Seções da página">
            {NAV_ITEMS.map(([label, href]) => <a key={href} href={href} className="text-sm font-extrabold text-(--mr-text-soft) transition-colors hover:text-(--mr-accent-ink)">{label}</a>)}
          </nav>
          <div className="flex items-center gap-2">
            <ThemeToggle />
            <Link to="/login" className="mr-button-primary hidden text-sm sm:inline-flex">Entrar</Link>
            <button type="button" className="inline-flex min-h-11 min-w-11 items-center justify-center border-[3px] border-(--mr-line) bg-(--mr-surface) text-(--mr-text) lg:hidden" onClick={() => setMenuOpen((value) => !value)} aria-expanded={menuOpen} aria-label={menuOpen ? 'Fechar menu' : 'Abrir menu'}>{menuOpen ? <CloseRounded /> : <MenuRounded />}</button>
          </div>
        </div>
        {menuOpen && (
          <nav className="border-t-[3px] border-(--mr-line) bg-(--mr-surface-muted) px-5 py-5 lg:hidden" aria-label="Seções da página">
            <div className="mx-auto flex max-w-7xl flex-col gap-1">
              {NAV_ITEMS.map(([label, href]) => <a key={href} href={href} onClick={() => setMenuOpen(false)} className="px-3 py-3 font-black text-(--mr-text) hover:bg-(--mr-surface)">{label}</a>)}
              <Link to="/login" className="mr-button-primary mt-3">Entrar na plataforma</Link>
            </div>
          </nav>
        )}
      </header>

      <main>
        {/* HERO: o visitante é um peão olhando o tabuleiro. */}
        <section className="lp-hero relative isolate flex min-h-[calc(100svh-4.25rem)] items-start overflow-hidden px-5 pb-44 pt-10 sm:px-8 sm:pb-40 sm:pt-24 lg:items-center lg:pb-28 lg:pt-16">
          <picture className="lp-hero-art" aria-hidden="true">
            <source media="(max-width: 767px)" srcSet={PHOTO('hero-mobile')} />
            <img src={PHOTO('hero')} alt="" className="lp-board" fetchPriority="high" />
          </picture>
          <div className="lp-hero-fade" aria-hidden="true" />
          <HeroCoins />

          <div className="relative z-10 mx-auto w-full max-w-7xl text-center lg:text-left"><div className="lg:max-w-xl">
            <p className="lp-chip">Educação financeira e fiscal para o ensino médio</p>
            <h1 className="mt-6 text-[2.15rem] leading-[1.08] text-[#f4efe4] sm:text-6xl lg:text-[4.2rem]">
              Seu dinheiro.<br className="hidden lg:block" /> Sua cidade.<br /><span className="text-[#ecc35a]">Sua jogada.</span>
            </h1>
            <p className="lp-sub mx-auto mt-5 max-w-xl lg:mx-0 text-lg leading-relaxed text-[#e0d8c8] sm:text-xl">
              O jogo que liga as suas escolhas aos impostos e aos serviços públicos.
            </p>
            <div className="mt-9 flex flex-col justify-center gap-3 sm:flex-row lg:justify-start">
              <Link to="/login" className="mr-button-primary lp-start min-h-14 px-8 text-base"><span className="lp-blink" aria-hidden="true">▶</span> Começar a jogar</Link>
              <a href="#jogo" className="mr-button-secondary min-h-14 px-8 text-base">Conhecer o tabuleiro</a>
            </div>
            <p className="lp-press mt-6 hidden sm:block" aria-hidden="true">Pressione start</p>
          </div></div>

          <div className="lp-pawns" aria-hidden="true">
            <Pawn color="green" size={7} className="lp-pawn" />
            <Pawn color="red" size={9} className="lp-pawn" />
            <span className="flex-1" />
            <Pawn color="yellow" size={9} className="lp-pawn" />
            <Pawn color="blue" size={7} className="lp-pawn" />
          </div>
        </section>

        {/* HUD com os números do projeto. */}
        <div className="relative z-20 -mt-10 px-5 sm:px-8">
          <ul className="lp-hud mx-auto grid max-w-5xl grid-cols-2 lg:grid-cols-4">
            {HUD.map(([icon, value, suffix, label]) => (
              <li key={label} className="flex items-center gap-3 px-4 py-4 sm:px-6">
                <span className="lp-hud-icon"><Icon name={icon} size={5} /></span>
                <div>
                  <ScoreCounter value={value} suffix={suffix} />
                  <span className="text-xs font-bold text-(--mr-text-muted) sm:text-sm">{label}</span>
                </div>
              </li>
            ))}
          </ul>
        </div>

        <Section id="problema">
          <div className="grid items-center gap-12 lg:grid-cols-[1.05fr_0.95fr]">
            <div>
              <SectionTitle eyebrow="O problema" title="O dinheiro do bolso e o dinheiro público parecem mundos separados.">
                Todo estudante compara preços e escolhe o que consumir. Mas quase ninguém enxerga o caminho entre o imposto pago no lanche e o posto de saúde do bairro.
              </SectionTitle>
              <blockquote className="lp-quote mt-8">
                No diagnóstico da turma, os estudantes ligavam os impostos à saúde e à educação, mas desconfiavam do destino do dinheiro. E pediram para aprender isso antes da vida adulta.
              </blockquote>
            </div>
            <div className="mr-surface p-6 sm:p-8">
              <p className="mr-eyebrow">PISA 2022 · Letramento financeiro</p>
              <h3 className="mt-2 text-xl text-(--mr-text)">Estudantes abaixo do nível básico</h3>
              <div className="mt-6 space-y-6">
                <PixelBar label="Brasil" value={45} tone="lp-cell-bad" />
                <PixelBar label="Média da OCDE" value={18} tone="lp-cell-gold" />
              </div>
              <p className="mt-6 text-xs text-(--mr-text-subtle)">Fonte: OCDE, PISA 2022 Results, volume IV (2024).</p>
            </div>
          </div>
        </Section>

        <Section id="jogo" muted className="lp-band">
          <SectionTitle eyebrow="O jogo" title="Um tabuleiro onde cada escolha tem consequência.">
            Você recebe uma profissão e um salário, paga as contas, enfrenta imprevistos e decide com a mesa o que fazer com o dinheiro arrecadado.
          </SectionTitle>
          <div className="mt-12 grid items-start gap-8 lg:grid-cols-[1.1fr_0.9fr]">
            <div className="grid gap-4">
              <Photo name="dados-no-tabuleiro" alt="Tabuleiro da Money Rank no app, com os dados rolando no centro" caption="Lançando os dados no app da partida" className="aspect-[4/3]" />
              <div className="grid grid-cols-2 gap-4">
                <Photo name="detalhe-inicio" alt="Casa de início do tabuleiro, com a bandeira de largada" caption="Casa 01: Início" className="aspect-[4/3]" />
                <Photo name="detalhe-hospital" alt="Casa do hospital no tabuleiro" caption="Casa 10: Hospital" className="aspect-[4/3]" />
              </div>
            </div>
            <ol className="grid gap-4" data-stagger>
              {BOARD_PARTS.map(([title, text], index) => (
                <li key={title} className="mr-surface flex gap-4 p-5">
                  <span className="lp-level">{index + 1}</span>
                  <div>
                    <h3 className="text-lg text-(--mr-text)">{title}</h3>
                    <p className="mt-1 text-sm leading-relaxed text-(--mr-text-muted)">{text}</p>
                  </div>
                </li>
              ))}
            </ol>
          </div>
          <div className="mt-10 grid gap-6 sm:grid-cols-3" data-stagger>
            {PIECES.map(([name, caption]) => <Photo key={name} name={name} alt={caption} caption={caption} className="aspect-square" />)}
          </div>
        </Section>

        <Section id="plataforma">
          <div className="grid items-center gap-12 lg:grid-cols-[0.75fr_1.25fr]">
            <div>
              <SectionTitle eyebrow="Físico + digital" title="A partida continua depois da aula.">
                O tabuleiro puxa a conversa em grupo. A plataforma leva o mesmo assunto para o celular, com explicação a cada resposta.
              </SectionTitle>
              <ul className="mt-8 space-y-4">
                {FIGITAL.map(([title, text]) => (
                  <li key={title} className="flex gap-4">
                    <span className="mt-1 shrink-0"><Icon name="star" size={4} /></span>
                    <p className="leading-relaxed text-(--mr-text-muted)"><strong className="text-(--mr-text)">{title}.</strong> {text}</p>
                  </li>
                ))}
              </ul>
              <Link to="/login" className="mr-button-primary mt-9 min-h-13 px-7">Entrar na plataforma <ArrowForwardRounded /></Link>
            </div>
            <figure className="lp-photo lp-figital">
              <img src={PHOTO('figital')} alt="À esquerda, o tabuleiro físico em MDF e acrílico; à direita, o mesmo tabuleiro no app" loading="lazy" decoding="async" className="h-full w-full object-cover" />
              <span className="lp-tag lp-tag-l">Físico</span>
              <span className="lp-tag lp-tag-r">Digital</span>
            </figure>
          </div>
        </Section>

        <Section id="maker" muted className="lp-band">
          <SectionTitle eyebrow="Feito na escola" title="Cada peça saiu das mãos dos estudantes.">
            No Espaço CRIA da ETE Jurandir Bezerra Lins, a equipe modelou personagens, imprimiu 360 moedas e 16 peões, cortou o tabuleiro a laser e programou o Cofre Público.
          </SectionTitle>
          <div data-stagger className="mt-12 grid auto-rows-[11rem] grid-cols-2 gap-4 sm:auto-rows-[13rem] lg:grid-cols-4">
            {MAKER.map(([name, caption, span]) => <Photo key={name} name={name} alt={caption} caption={caption} className={span} />)}
          </div>
        </Section>

        <Section id="conquistas" className="lp-trophy-band">
          <div className="grid items-center gap-12 lg:grid-cols-[1fr_1fr]">
            <div>
              <div className="flex items-end gap-4"><span className="lp-trophy"><Icon name="trophy" size={9} /></span><span className="lp-twinkle"><Icon name="star" size={6} /></span></div>
              <SectionTitle eyebrow="Conquistas" title="2º lugar na 32ª Ciência Jovem.">
                Categoria Ensino Médio Técnico, em Caruaru, de 1 a 3 de dezembro de 2026. A equipe levou o troféu, três medalhas, três tablets e uma credencial internacional.
              </SectionTitle>
              <div className="lp-ticket mt-8">
                <span className="mr-eyebrow">Próxima parada</span>
                <strong className="mt-1 block text-xl text-(--mr-text)" style={{ fontFamily: 'var(--font-pixel)' }}>London International Youth Science Forum 2027</strong>
                <span className="text-sm text-(--mr-text-muted)">Imperial College London, de 18 a 31 de julho de 2027, conforme o anúncio da premiação.</span>
              </div>
            </div>
            <div className="grid grid-cols-2 gap-4">
              <Photo name="estande" alt="Equipe da Money Rank no estande da Ciência Jovem com o tabuleiro" caption="Estande na Ciência Jovem" className="row-span-2" />
              <Photo name="trofeu" alt="Troféu de 2º lugar do Ensino Médio Técnico" caption="O troféu" className="aspect-square" />
              <Photo name="premiados" alt="Equipe premiada com as medalhas" caption="Equipe premiada" className="aspect-square" imgClassName="object-[50%_30%]" />
            </div>
          </div>
        </Section>

        <Section id="trajetoria" muted>
          <SectionTitle centered eyebrow="Mapa da jornada" title="Do primeiro debate ao pódio." />
          <ol data-stagger className="lp-map mt-14 grid gap-5 sm:grid-cols-2 lg:grid-cols-6">
            {JOURNEY.map(([date, title, text], index) => (
              <li key={title} className={`lp-stop ${index === JOURNEY.length - 1 ? 'lp-stop-next' : ''}`}>
                <span className="lp-level">{index === JOURNEY.length - 1 ? '?' : index + 1}</span>
                <p className="mt-3 text-xs font-black uppercase tracking-widest text-(--mr-accent-ink)">{date}</p>
                <h3 className="mt-1 text-lg text-(--mr-text)">{title}</h3>
                <p className="mt-1 text-sm leading-relaxed text-(--mr-text-muted)">{text}</p>
              </li>
            ))}
          </ol>
        </Section>

        <Section id="escolas">
          <div className="grid items-start gap-12 lg:grid-cols-[0.85fr_1.15fr]">
            <div>
              <SectionTitle eyebrow="Para a escola" title="Uma plataforma para quem aprende e para quem ensina." />
              <Photo name="aula" alt="Professor apresentando a Money Rank em sala de aula" caption="Aula dialogada antes do jogo" className="mt-8 aspect-[4/3]" />
            </div>
            <div className="grid gap-5">
              {AUDIENCES.map(([IconComponent, title, text]) => (
                <article key={title} className="mr-surface flex gap-5 p-6 sm:p-7">
                  <span className="lp-level shrink-0"><IconComponent sx={{ fontSize: 22 }} /></span>
                  <div>
                    <h3 className="text-2xl text-(--mr-text)">{title}</h3>
                    <p className="mt-2 leading-relaxed text-(--mr-text-muted)">{text}</p>
                  </div>
                </article>
              ))}
              <p className="text-sm text-(--mr-text-subtle)">Sem dinheiro real. CapiCoins e moedas do tabuleiro são fictícias.</p>
            </div>
          </div>
        </Section>

        <Section id="equipe" muted>
          <SectionTitle centered eyebrow="Equipe" title="Quem constrói a Money Rank">
            Professores e estudantes da ETE Jurandir Bezerra Lins, em Igarassu, Pernambuco.
          </SectionTitle>
          {TEAM_GROUPS.map((group) => (
            <div key={group.id} className="mt-12">
              <div className="flex flex-wrap items-baseline justify-center gap-x-3 gap-y-1 text-center">
                <h3 className="text-xl text-(--mr-text)" style={{ fontFamily: 'var(--font-pixel)' }}>{group.title}</h3>
                <p className="text-sm text-(--mr-text-muted)">{group.note}</p>
              </div>
              <div className={`mt-6 grid gap-4 ${group.featured ? 'mx-auto max-w-4xl sm:grid-cols-3' : group.people.length > 3 ? 'grid-cols-2 lg:grid-cols-4' : 'mx-auto max-w-4xl grid-cols-2 sm:grid-cols-3'}`} data-stagger>
                {group.people.map(({ initials, name, role, src, links }) => (
                  <article key={name} className={`mr-surface p-5 text-center ${group.featured ? 'lp-founder' : ''}`}>
                    <Portrait initials={initials} name={name} src={src} />
                    <h4 className="mt-4 text-base font-black text-(--mr-text)">{name}</h4>
                    <p className="mt-1 text-xs font-bold uppercase tracking-wider text-(--mr-accent-ink)">{role}</p>
                    <SocialLinks name={name} links={links} />
                  </article>
                ))}
              </div>
            </div>
          ))}
        </Section>

        <Section id="faq">
          <div className="mx-auto max-w-3xl">
            <SectionTitle centered eyebrow="Perguntas frequentes" title="Antes de começar" />
            <div className="mt-10 space-y-3">
              {FAQ.map(([question, answer]) => (
                <details key={question} className="group mr-surface p-5">
                  <summary className="cursor-pointer list-none font-black text-(--mr-text)">
                    <span className="flex items-center justify-between gap-4">{question}<span className="text-xl text-(--mr-accent-ink) transition-transform group-open:rotate-45" aria-hidden="true">+</span></span>
                  </summary>
                  <p className="mt-3 leading-relaxed text-(--mr-text-muted)">{answer}</p>
                </details>
              ))}
            </div>
          </div>
        </Section>

        <section className="relative px-5 pt-16 sm:px-8">
          <div className="lp-final mx-auto max-w-4xl p-9 text-center sm:p-14" style={{ backgroundImage: `linear-gradient(180deg, rgba(20,16,25,.82), rgba(20,16,25,.94)), url(${PHOTO('tabuleiro-3d')})` }}>
            <div className="lp-capy flex justify-center"><span className="lp-spark lp-spark-a"><Icon name="star" size={3} /></span><Capybara size={5} /><span className="lp-spark lp-spark-b"><Icon name="star" size={3} /></span></div>
            <h2 className="mt-6 text-3xl text-[#f4efe4] sm:text-5xl">Pronto para a sua jogada?</h2>
            <p className="mx-auto mt-4 max-w-xl text-lg text-[#e0d8c8]">Entre com a conta Google da escola e comece pela primeira trilha.</p>
            <Link to="/login" className="mr-button-primary lp-start mt-8 min-h-14 px-8 text-base"><span className="lp-blink" aria-hidden="true">▶</span> Começar a jogar</Link>
          </div>
          <PixelGround className="-mx-5 mt-16 sm:-mx-8" height={48} />
        </section>
      </main>

      <footer className="border-t-[3px] border-(--mr-line) bg-[#3f2716] text-[#f4efe4]">
        <div className="mx-auto grid max-w-7xl gap-10 px-5 py-12 sm:px-8 md:grid-cols-[1.4fr_1fr_1fr]">
          <div>
            <img src="/brand/money-rank-wordmark-dark.png" alt="Money Rank" className="h-12 w-auto" />
            <p className="mt-4 max-w-sm text-sm leading-relaxed text-[#e8d9c0]">Educação financeira e fiscal em jogo: tabuleiro físico, cofre eletrônico e plataforma digital, feitos por professores e estudantes da escola pública.</p>
            <p className="mt-4 text-xs text-[#cdb89a]">ETE Jurandir Bezerra Lins · Igarassu, PE<br />Espaço CRIA · apoio FACEPE (Edital nº 19/2026)</p>
          </div>
          <nav aria-label="Rodapé">
            <h2 className="lp-foot-title">Navegação</h2>
            <ul className="mt-4 grid grid-cols-2 gap-x-4 gap-y-2 text-sm md:grid-cols-1">
              {NAV_ITEMS.map(([label, href]) => <li key={href}><a href={href} className="lp-foot-link">{label}</a></li>)}
              <li><a href="#faq" className="lp-foot-link">Perguntas frequentes</a></li>
              <li><Link to="/login" className="lp-foot-link">Entrar na plataforma</Link></li>
            </ul>
          </nav>
          <div>
            <h2 className="lp-foot-title">Contato</h2>
            <ul className="mt-4 space-y-3 text-sm">
              {CONTACTS.map(([label, value, href, SvgIcon]) => (
                <li key={label}>
                  <a href={href} target={href.startsWith('http') ? '_blank' : undefined} rel="noreferrer" className="lp-foot-contact" aria-label={`${label}: ${value}`}>
                    <span className="lp-social w-9" aria-hidden="true"><SvgIcon sx={{ fontSize: 18 }} /></span>
                    <span className="break-all">{value}</span>
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>
        <div className="border-t-2 border-[#5a3a22]">
          <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-3 px-5 py-5 text-xs text-[#cdb89a] sm:flex-row sm:px-8">
            <p>© {new Date().getFullYear()} Money Rank. Todos os direitos reservados.</p>
            <a href="#inicio" className="lp-foot-link" style={{ fontFamily: 'var(--font-pixel)' }}>▲ Voltar ao topo</a>
          </div>
        </div>
      </footer>
    </div>
  );
}

const LANDING_CSS = `
.grid-cols-20{grid-template-columns:repeat(20,minmax(0,1fr))}
.lp-hero{background:#07060a}
.lp-hero-art{position:absolute;inset:0;z-index:-1}
.lp-board{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:right center;transform-origin:100% 60%;animation:lp-zoom 22s ease-in-out infinite alternate}
@keyframes lp-zoom{from{transform:translateX(9%) scale(.94)}to{transform:translateX(7%) scale(.99)}}
@media(max-width:1023px){.lp-board{animation:none;transform:none}}
@media(max-width:767px){.lp-board{object-fit:contain;object-position:center bottom}}
.lp-hero-fade{position:absolute;inset:0;z-index:0;background:linear-gradient(90deg,#07060a 0%,rgba(7,6,10,.9) 34%,rgba(7,6,10,.35) 50%,rgba(7,6,10,0) 64%),linear-gradient(0deg,rgba(7,6,10,.7) 0%,transparent 30%)}
@media(max-width:1023px){.lp-hero-fade{background:linear-gradient(180deg,rgba(7,6,10,.95) 0%,rgba(7,6,10,.82) 50%,rgba(7,6,10,.25) 78%,rgba(7,6,10,.6) 100%)}.lp-board{object-position:center bottom}.lp-hero-art{top:auto;height:62%}}
.lp-chip{display:inline-block;max-width:100%;border:3px solid #0f0e0c;background:#ecc35a;color:#1a1405;padding:4px 12px;font-family:var(--font-pixel);font-size:13px;letter-spacing:.04em;box-shadow:3px 3px 0 #000}
.lp-hero h1{text-shadow:4px 4px 0 #000}.lp-sub{text-shadow:2px 2px 0 #000}
.lp-pawns{position:absolute;left:0;right:0;bottom:3.5rem;z-index:5;display:flex;align-items:flex-end;gap:clamp(8px,2vw,28px);padding:0 clamp(12px,5vw,72px);pointer-events:none}
.lp-pawn{filter:drop-shadow(4px 6px 0 rgba(0,0,0,.55));animation:lp-hop 2.4s steps(2) infinite}
.lp-pawn:nth-child(2){animation-delay:.6s}.lp-pawn:nth-child(4){animation-delay:1.2s}.lp-pawn:nth-child(5){animation-delay:1.8s}
@keyframes lp-hop{50%{transform:translateY(-6px)}}
@media(max-width:639px){.lp-chip{font-size:11px}.lp-pawns{bottom:3.5rem}.lp-pawn{width:42px;height:auto}}
.lp-hud{border:3px solid var(--mr-line);background:var(--mr-surface);box-shadow:inset 0 0 0 2px var(--mr-bevel),6px 6px 0 var(--mr-pixel-shadow)}
.lp-hud li+li{border-left:3px dashed var(--mr-border)}
@media(max-width:1023px){.lp-hud li:nth-child(3){border-left:0}.lp-hud li:nth-child(n+3){border-top:3px dashed var(--mr-border)}}
.lp-quote{border-left:6px solid var(--mr-accent);background:var(--mr-accent-soft);padding:16px 20px;color:var(--mr-text-soft);font-size:1.05rem;line-height:1.6}
.lp-cell{display:block;aspect-ratio:1;background:var(--mr-surface-sunken);border:2px solid var(--mr-line)}
.lp-cell-bad{background:#e8323c}.lp-cell-gold{background:var(--mr-accent)}
.lp-photo{position:relative;overflow:hidden;margin:0;border:3px solid var(--mr-line);background:var(--mr-surface-sunken);box-shadow:inset 0 0 0 2px var(--mr-bevel),6px 6px 0 var(--mr-pixel-shadow)}
.lp-photo figcaption{position:absolute;left:8px;bottom:8px;right:8px;width:fit-content;max-width:calc(100% - 16px);border:2px solid #0f0e0c;background:rgba(15,14,12,.88);color:#f4efe4;padding:4px 8px;font-family:var(--font-pixel);font-size:12.5px;line-height:1.3}
.lp-level{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;flex-shrink:0;border:3px solid var(--mr-line);background:var(--mr-accent);color:#1a1405;font-family:var(--font-pixel);font-size:20px;box-shadow:inset 0 -4px 0 var(--mr-accent-pressed)}
.lp-band::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background:repeating-linear-gradient(90deg,var(--mr-line) 0 12px,transparent 12px 24px);opacity:.5}
.lp-trophy-band{background:radial-gradient(70% 60% at 20% 30%,var(--mr-hero-glow),transparent 70%)}
.lp-ticket{border:3px dashed var(--mr-accent);background:var(--mr-surface);padding:16px 18px}
.lp-map{position:relative}
@media(min-width:1024px){.lp-map::before{content:"";position:absolute;top:22px;left:22px;right:22px;height:6px;background:repeating-linear-gradient(90deg,var(--mr-accent) 0 12px,transparent 12px 20px)}}
.lp-stop{position:relative}
.lp-stop-next .lp-level{background:var(--mr-surface);color:var(--mr-accent-ink);animation:lp-blink 1.2s steps(2) infinite}
@keyframes lp-blink{50%{opacity:.45}}
.lp-portrait{display:block;margin:0 auto;width:88px;aspect-ratio:1;border:3px solid var(--mr-line);box-shadow:3px 3px 0 var(--mr-pixel-shadow)}
.lp-founder .lp-portrait{width:120px;border-color:var(--mr-accent)}
.lp-founder{border-color:var(--mr-accent)}
.lp-social{display:inline-flex;align-items:center;justify-content:center;height:36px;border:2px solid var(--mr-line);background:var(--mr-surface);color:var(--mr-text);box-shadow:2px 2px 0 var(--mr-pixel-shadow);transition:transform .15s,background .15s}
.lp-foot-title{font-family:var(--font-pixel);font-size:1rem;color:#f2c14e;letter-spacing:.04em}
.lp-foot-link{color:#f4efe4;text-decoration:none;transition:color .15s}
.lp-foot-link:hover{color:#f2c14e}
.lp-foot-contact{display:flex;align-items:center;gap:.75rem;color:#f4efe4;text-decoration:none}
.lp-foot-contact .lp-social{background:#2c1a0e;color:#f2c14e;border-color:#6b4527;box-shadow:2px 2px 0 #1d1108}
.lp-foot-contact:hover .lp-social{background:#f2c14e;color:#111;transform:translate(-1px,-1px)}
.lp-foot-contact:hover{color:#f2c14e}
a.lp-social:hover{transform:translate(-1px,-1px);background:var(--mr-accent);color:#111}
.lp-social.is-off{opacity:.35;box-shadow:none}
.lp-final{border:3px solid #0f0e0c;background-color:#141019;background-size:cover;background-position:center;box-shadow:inset 0 0 0 3px #a87c14,8px 8px 0 rgba(0,0,0,.45)}
.lp-figital{aspect-ratio:2767/1000}
.lp-tag{position:absolute;top:10px;border:2px solid #0f0e0c;background:#ecc35a;color:#1a1405;padding:2px 10px;font-family:var(--font-pixel);font-size:13px;box-shadow:2px 2px 0 #000}
.lp-tag-l{left:10px}.lp-tag-r{right:10px}
/* ── animações de jogo ── */
.lp-anim [data-reveal]{opacity:0;transform:translateY(28px)}
.lp-anim [data-reveal].is-in{animation:lp-pop .55s steps(6) forwards}
@keyframes lp-pop{0%{opacity:0;transform:translateY(28px)}60%{opacity:1;transform:translateY(-4px)}100%{opacity:1;transform:none}}
.lp-anim [data-reveal] [data-stagger]>*{opacity:0}
.lp-anim [data-reveal].is-in [data-stagger]>*{animation:lp-spawn .4s steps(4) forwards}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(2){animation-delay:.08s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(3){animation-delay:.16s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(4){animation-delay:.24s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(5){animation-delay:.32s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(6){animation-delay:.4s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(7){animation-delay:.48s}
.lp-anim [data-reveal].is-in [data-stagger]>*:nth-child(n+8){animation-delay:.56s}
@keyframes lp-spawn{0%{opacity:0;transform:scale(.85)}70%{opacity:1;transform:scale(1.04)}100%{opacity:1;transform:none}}
.lp-anim .lp-cell-on{background:var(--mr-surface-sunken)}
.lp-anim .is-in .lp-cell-on{animation:lp-fill .01s steps(1) forwards;animation-delay:calc(.5s + var(--i) * 70ms)}
.lp-anim .is-in .lp-cell-bad{--fill:#e8323c}.lp-anim .is-in .lp-cell-gold{--fill:var(--mr-accent)}
@keyframes lp-fill{to{background:var(--fill)}}
.lp-coin{position:absolute;z-index:6;padding:6px;background:none;border:0;cursor:pointer;animation:lp-float 2.6s ease-in-out infinite}
.lp-coin-spin{display:block;animation:lp-spin 1s steps(4) infinite;filter:drop-shadow(3px 3px 0 rgba(0,0,0,.6))}
@keyframes lp-spin{0%,100%{transform:scaleX(1)}25%{transform:scaleX(.55)}50%{transform:scaleX(.12)}75%{transform:scaleX(.55)}}
@keyframes lp-float{50%{transform:translateY(-12px)}}
.lp-plus{position:absolute;left:50%;top:0;transform:translateX(-50%);opacity:0;font-family:var(--font-pixel);font-size:16px;color:#ecc35a;text-shadow:2px 2px 0 #000;pointer-events:none}
.lp-coin-taken{pointer-events:none}
.lp-coin-taken .lp-coin-spin{animation:lp-grab .35s steps(4) forwards}
.lp-coin-taken .lp-plus{animation:lp-plus .7s steps(6) forwards}
@keyframes lp-grab{0%{transform:translateY(0)}50%{transform:translateY(-22px) scale(1.2)}100%{transform:translateY(-30px) scale(0);opacity:0}}
@keyframes lp-plus{0%{opacity:1;top:0}100%{opacity:0;top:-38px}}
.lp-score{position:absolute;z-index:12;top:16px;left:16px;display:flex;align-items:center;gap:6px;margin:0;border:3px solid #0f0e0c;background:#141019;color:#ecc35a;padding:4px 10px;font-family:var(--font-pixel);font-size:14px;box-shadow:3px 3px 0 #000;animation:lp-spawn .3s steps(3)}
.lp-blink{display:inline-block;animation:lp-blink 1s steps(2) infinite}
.lp-press{font-family:var(--font-pixel);font-size:14px;letter-spacing:.3em;text-transform:uppercase;color:#ecc35a;text-shadow:2px 2px 0 #000;animation:lp-blink 1.1s steps(2) infinite}
.lp-start:hover{animation:lp-jiggle .3s steps(3)}
@keyframes lp-jiggle{33%{transform:translate(-2px,-2px)}66%{transform:translate(2px,-1px)}}
.lp-pawns .lp-pawn{animation:lp-enter .9s steps(6) both,lp-hop 2.4s steps(2) .9s infinite}
.lp-pawns .lp-pawn:nth-child(n+4){animation-name:lp-enter-r,lp-hop}
@keyframes lp-enter{from{transform:translateX(-160px);opacity:0}to{transform:none;opacity:1}}
@keyframes lp-enter-r{from{transform:translateX(160px);opacity:0}to{transform:none;opacity:1}}
.lp-hud-icon{display:inline-flex;animation:lp-float 2.2s steps(3) infinite}
.lp-hud li:nth-child(2) .lp-hud-icon{animation-delay:.3s}.lp-hud li:nth-child(3) .lp-hud-icon{animation-delay:.6s}.lp-hud li:nth-child(4) .lp-hud-icon{animation-delay:.9s}
.lp-photo{transition:transform .15s steps(2),box-shadow .15s steps(2)}
.lp-photo:hover{transform:translate(-3px,-3px);box-shadow:inset 0 0 0 2px var(--mr-accent),9px 9px 0 var(--mr-pixel-shadow)}
.mr-surface:is(li,article):hover{transform:translate(-2px,-2px)}
.lp-trophy{display:inline-flex;animation:lp-float 1.8s steps(3) infinite}
.lp-twinkle{display:inline-flex;animation:lp-blink 1.4s steps(2) infinite}
.lp-capy{position:relative;gap:10px;align-items:flex-start}
.lp-capy>svg{animation:lp-bounce 1.2s steps(3) infinite}
@keyframes lp-bounce{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.lp-spark{display:inline-flex;animation:lp-blink 1s steps(2) infinite}.lp-spark-b{animation-delay:.5s;margin-top:18px}
@media (prefers-reduced-motion: reduce){.lp-board,.lp-coin,.lp-coin-spin,.lp-pawns .lp-pawn,.lp-board,.lp-press,.lp-blink,.lp-hud-icon,.lp-capy>svg{animation:none!important}}
`;
