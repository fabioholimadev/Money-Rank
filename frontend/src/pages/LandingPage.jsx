import { useState } from 'react';
import { Link } from 'react-router-dom';
import AccountTreeRounded from '@mui/icons-material/AccountTreeRounded';
import ArrowForwardRounded from '@mui/icons-material/ArrowForwardRounded';
import CheckCircleRounded from '@mui/icons-material/CheckCircleRounded';
import CloseRounded from '@mui/icons-material/CloseRounded';
import Diversity3Rounded from '@mui/icons-material/Diversity3Rounded';
import EmojiEventsRounded from '@mui/icons-material/EmojiEventsRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import MenuRounded from '@mui/icons-material/MenuRounded';
import MoneyOffRounded from '@mui/icons-material/MoneyOffRounded';
import SchoolRounded from '@mui/icons-material/SchoolRounded';
import TaskAltRounded from '@mui/icons-material/TaskAltRounded';
import { BrandMark, BrandWordmark } from '../components/BrandIdentity';
import ThemeToggle from '../components/ThemeToggle';
import CardFanCarousel from '../components/ui/card-fan-carousel';
import { CRIA_CARDS, JOURNEY, JOURNEY_PHOTOS } from './landingJourney';

const NAV_ITEMS = [
  ['Como funciona', '#como-funciona'],
  ['Conteúdos', '#conteudos'],
  ['Para escolas', '#escolas'],
  ['Trajetória', '#trajetoria'],
  ['Equipe', '#equipe'],
];

const LEARNING_TOPICS = [
  ['Organização financeira', 'Planejamento, orçamento, prioridades, reserva e decisões de curto e longo prazo.'],
  ['Consumo, crédito e dívida', 'Preço, juros, publicidade, consumo consciente e consequências do endividamento.'],
  ['Tributos no cotidiano', 'Por que existem tributos, como afetam escolhas e qual é sua função socioeconômica.'],
  ['Serviços públicos e cidadania', 'Direitos, deveres, transparência, participação social e a relação com a arrecadação.'],
  ['Riscos e informação', 'Apostas, produtos nocivos, falsas promessas financeiras e verificação de informações.'],
];

const portraits = import.meta.glob('../assets/landing/equipe/*.webp', {
  eager: true,
  import: 'default',
  query: '?url',
});
const TEAM = [
  ['SN', 'Syllas Nascimento de Melo', 'Professor orientador', 'syllas'],
  ['FL', 'Fábio de Lima', 'Desenvolvimento e pesquisa', 'fabio-de-lima'],
  ['MV', 'Maria Vitória', 'Design e pesquisa', 'maria-vitoria'],
  ['DM', 'Diógenes Melo', 'Programador', 'diogenes-melo'],
  ['LN', 'Laura Nislyne', 'Designer', 'laura-nislyne'],
  ['GH', 'Gabriel Holanda', 'Designer', 'gabriel-holanda'],
  ['VG', 'Vitor Gabriel', 'Designer', 'vitor-gabriel'],
  ['D', 'Danilo', 'Colaboração no projeto', 'danilo'],
  ['C', 'Cíntia', 'Colaboração no projeto', 'cintia'],
  ['A', 'Anderson', 'Colaboração no projeto', 'anderson'],
];

const FAQ = [
  ['Para quem é a Money Rank?', 'A plataforma foi pensada principalmente para estudantes do ensino médio e educadores que desejam trabalhar educação financeira e fiscal de forma prática.'],
  ['A Money Rank usa dinheiro real?', 'Não. CapiCoins, pontuações e recompensas são virtuais e existem somente dentro da experiência educativa.'],
  ['O que os estudantes aprendem?', 'Planejamento financeiro, consumo, crédito, dívida, tributos, serviços públicos, transparência, riscos e participação cidadã.'],
  ['Professores podem acompanhar as turmas?', 'Sim. A área do professor apresenta progresso, participação e resultados para apoiar intervenções e conversas em sala.'],
  ['Como funcionam as oficinas?', 'O professor cria uma oficina com período próprio, monta equipes e projeta um QR Code para cada uma. Os participantes entram pelo código e disputam um ranking separado das turmas regulares.'],
  ['A plataforma já está disponível?', 'O acesso de validação está disponível para participantes autorizados do projeto.'],
];

const AUDIENCES = [
  [SchoolRounded, 'Estudantes', 'Aprenda no seu ritmo, pratique com situações próximas da sua realidade e entenda o motivo por trás de cada decisão.'],
  [GroupsRounded, 'Professores', 'Acompanhe participação, notas e dificuldades da turma, organize períodos de competição e crie oficinas com equipes e QR Codes.'],
  [AccountTreeRounded, 'Escolas', 'A administração organiza escolas, professores responsáveis e alunos, mantendo cada oficina ligada à escola que a realizou.'],
];

const STEPS = [
  ['1', SchoolRounded, 'Explore uma trilha', 'Avance por conteúdos organizados em uma sequência clara, do essencial às decisões mais complexas.'],
  ['2', TaskAltRounded, 'Coloque em prática', 'Resolva desafios e analise situações do cotidiano em um ambiente educativo, sem usar dinheiro real.'],
  ['3', EmojiEventsRounded, 'Acompanhe sua evolução', 'Receba retorno, conquiste CapiCoins virtuais, mantenha sua sequência e visualize o progresso.'],
];

const PILLARS = ['Financeiro e fiscal no mesmo caminho', 'Feita para o contexto escolar', 'Aprender fazendo', 'Sem dinheiro real', 'Construída e testada em pesquisa-ação'];

function SectionTitle({ eyebrow, title, description, centered = false }) {
  return (
    <div className={centered ? 'mx-auto max-w-3xl text-center' : 'max-w-3xl'}>
      <p className="mr-eyebrow">{eyebrow}</p>
      <h2 className="mt-3 text-3xl font-black leading-tight text-(--mr-text) sm:text-4xl">{title}</h2>
      {description && <p className="mt-4 text-base leading-relaxed text-(--mr-text-muted) sm:text-lg">{description}</p>}
    </div>
  );
}

function Portrait({ initials, src }) {
  const [imageUnavailable, setImageUnavailable] = useState(false);

  return (
    <div aria-hidden="true" className="mx-auto grid size-20 place-items-center overflow-hidden rounded-full border-2 border-(--mr-accent)/45 bg-(--mr-accent-soft) text-lg font-black text-(--mr-accent-ink) sm:size-24">
      {src && !imageUnavailable ? (
        <img src={src} alt="" width="192" height="192" loading="lazy" decoding="async" className="size-full object-cover" onError={() => setImageUnavailable(true)} />
      ) : (
        initials
      )}
    </div>
  );
}

function Section({ id, muted = false, children }) {
  return (
    <section id={id} className={`scroll-mt-20 px-5 py-20 sm:px-8 ${muted ? 'border-y border-(--mr-border) bg-(--mr-surface-muted)' : ''}`}>
      <div className="mx-auto max-w-6xl">{children}</div>
    </section>
  );
}

export default function LandingPage() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div id="inicio" className="min-h-screen bg-(--mr-canvas) text-(--mr-text)">
      <header className="sticky top-0 z-50 border-b border-(--mr-border) bg-(--mr-canvas)/90 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-5 py-3 sm:px-8">
          <a href="#inicio" className="flex items-center gap-3 rounded-xl" aria-label="Money Rank — início">
            <BrandMark className="h-11 w-11" alt="" />
            <BrandWordmark className="hidden h-9 sm:block" alt="" />
          </a>
          <nav className="hidden items-center gap-6 lg:flex" aria-label="Seções da página">
            {NAV_ITEMS.map(([label, href]) => <a key={href} href={href} className="text-sm font-extrabold text-(--mr-text-soft) transition-colors hover:text-(--mr-accent-ink)">{label}</a>)}
          </nav>
          <div className="flex items-center gap-2">
            <ThemeToggle />
            <Link to="/login" className="mr-button-primary hidden text-sm sm:inline-flex">Entrar</Link>
            <button type="button" className="inline-flex min-h-11 min-w-11 items-center justify-center rounded-xl border-2 border-(--mr-border) text-(--mr-text) lg:hidden" onClick={() => setMenuOpen((value) => !value)} aria-expanded={menuOpen} aria-label={menuOpen ? 'Fechar menu' : 'Abrir menu'}>{menuOpen ? <CloseRounded /> : <MenuRounded />}</button>
          </div>
        </div>
        {menuOpen && (
          <nav className="border-t border-(--mr-border) bg-(--mr-surface-muted) px-5 py-5 lg:hidden" aria-label="Seções da página">
            <div className="mx-auto flex max-w-7xl flex-col gap-1">
              {NAV_ITEMS.map(([label, href]) => <a key={href} href={href} onClick={() => setMenuOpen(false)} className="rounded-xl px-3 py-3 font-black text-(--mr-text) hover:bg-(--mr-surface)">{label}</a>)}
              <Link to="/login" className="mr-button-primary mt-3">Entrar na plataforma</Link>
            </div>
          </nav>
        )}
      </header>

      <main>
        <section className="relative overflow-hidden border-b border-(--mr-border) px-5 py-16 sm:px-8 sm:py-24">
          <div aria-hidden="true" className="pointer-events-none absolute -right-40 -top-40 h-[34rem] w-[34rem] rounded-full blur-3xl" style={{ background: 'radial-gradient(circle, var(--mr-hero-glow), transparent 70%)' }} />
          <div className="relative mx-auto grid max-w-6xl items-center gap-12 lg:grid-cols-[1.15fr_0.85fr]">
            <div className="text-center lg:text-left">
              <p className="mr-eyebrow">Educação financeira e fiscal para o ensino médio</p>
              <h1 className="mt-5 text-4xl font-black leading-[1.05] text-(--mr-text) sm:text-6xl">
                Aprenda finanças. Entenda os tributos. <span className="text-(--mr-accent-ink)">Pratique jogando.</span>
              </h1>
              <p className="mx-auto mt-6 max-w-2xl text-lg leading-relaxed text-(--mr-text-muted) lg:mx-0">
                A Money Rank transforma decisões do cotidiano em trilhas, desafios e simulações para estudantes, com acompanhamento para educadores e oficinas com ranking por equipe.
              </p>
              <div className="mt-9 flex flex-col justify-center gap-3 sm:flex-row lg:justify-start">
                <Link to="/login" className="mr-button-primary min-h-14 px-7">Acessar a plataforma <ArrowForwardRounded /></Link>
                <a href="#como-funciona" className="mr-button-secondary min-h-14 px-7">Ver como funciona</a>
              </div>
              <ul className="mt-8 flex flex-wrap justify-center gap-2 lg:justify-start">
                {[[MoneyOffRounded, 'Sem dinheiro real'], [SchoolRounded, 'Estudantes e professores'], [Diversity3Rounded, 'Oficinas por equipe']].map(([Icon, label]) => (
                  <li key={label} className="inline-flex items-center gap-2 rounded-full border border-(--mr-border) bg-(--mr-surface) px-4 py-2 text-xs font-black text-(--mr-text-soft)">
                    <Icon sx={{ fontSize: 16 }} className="text-(--mr-accent-ink)" /> {label}
                  </li>
                ))}
              </ul>
            </div>
            <div className="mx-auto w-full max-w-sm">
              <img src="/brand/money-rank-seal.png" alt="Selo Money Rank com a capivara dourada" className="w-full drop-shadow-[0_25px_45px_var(--mr-shadow)]" />
            </div>
          </div>
        </section>

        <Section id="como-funciona">
          <SectionTitle centered eyebrow="Como funciona" title="Aprenda em pequenas etapas. Evolua a cada decisão." description="Da organização do dinheiro aos tributos que financiam serviços públicos, a Money Rank aproxima conceitos financeiros e fiscais da realidade dos estudantes." />
          <div className="mt-12 grid gap-5 lg:grid-cols-3">
            {STEPS.map(([number, Icon, title, text]) => (
              <article key={number} className="relative rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-7">
                <span className="absolute right-6 top-5 text-5xl font-black text-(--mr-accent)/25" aria-hidden="true">{number}</span>
                <span className="flex h-12 w-12 items-center justify-center rounded-2xl bg-(--mr-accent-soft) text-(--mr-accent-ink)"><Icon /></span>
                <h3 className="mt-6 text-xl font-black text-(--mr-text)">{title}</h3>
                <p className="mt-3 leading-relaxed text-(--mr-text-muted)">{text}</p>
              </article>
            ))}
          </div>
        </Section>

        <Section id="conteudos" muted>
          <div className="grid gap-10 lg:grid-cols-[0.8fr_1.2fr]">
            <SectionTitle eyebrow="O que você aprende" title="Conhecimento para decidir melhor, individual e coletivamente" description="Temas trabalhados nas trilhas, nos desafios e nas oficinas." />
            <div className="grid gap-3 sm:grid-cols-2">
              {LEARNING_TOPICS.map(([title, text]) => (
                <article key={title} className="flex gap-3 rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-5">
                  <CheckCircleRounded className="mt-0.5 shrink-0 text-(--mr-accent-ink)" />
                  <div><h3 className="font-black text-(--mr-text)">{title}</h3><p className="mt-1.5 text-sm leading-relaxed text-(--mr-text-muted)">{text}</p></div>
                </article>
              ))}
            </div>
          </div>
        </Section>

        <Section id="escolas">
          <SectionTitle centered eyebrow="Para a comunidade escolar" title="Uma experiência para quem aprende, para quem ensina e para a escola" />
          <div className="mt-12 grid gap-5 lg:grid-cols-3">
            {AUDIENCES.map(([Icon, title, text]) => (
              <article key={title} className="rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-8 transition hover:border-(--mr-accent)">
                <Icon className="text-(--mr-accent-ink)" sx={{ fontSize: 36 }} />
                <h3 className="mt-5 text-2xl font-black text-(--mr-text)">{title}</h3>
                <p className="mt-3 leading-relaxed text-(--mr-text-muted)">{text}</p>
              </article>
            ))}
          </div>
          <div className="mt-10 grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
            {PILLARS.map((item) => (
              <div key={item} className="rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted) p-4 text-center text-sm font-black text-(--mr-text-soft)">{item}</div>
            ))}
          </div>
        </Section>

        <Section id="trajetoria" muted>
          <SectionTitle eyebrow="Nossa trajetória" title="Da sala de aula ao jogo Money Rank" description="Na ETE Jurandir Bezerra Lins, em Igarassu, uma ação sobre consumo, saúde e cidadania deu origem a uma trilha digital e a um jogo de tabuleiro." />
          <ol className="mt-10 space-y-5 border-l border-(--mr-accent)/50 pl-5 sm:pl-8">
            {JOURNEY.map(([date, label, title, description]) => (
              <li key={date} className="relative">
                <span aria-hidden="true" className="absolute -left-[1.6rem] top-7 size-3 rounded-full border-2 border-(--mr-accent) bg-(--mr-canvas) sm:-left-[2.35rem]" />
                <article className="grid overflow-hidden rounded-2xl border border-(--mr-border) bg-(--mr-surface)">
                  <div className="p-5 sm:p-6">
                    <time dateTime={date} className="text-xs font-bold tracking-wide text-(--mr-accent-ink)">{label}</time>
                    <h3 className="mt-2 text-lg font-black text-(--mr-text)">{title}</h3>
                    <p className="mt-2 max-w-3xl text-sm leading-relaxed text-(--mr-text-muted)">{description}</p>
                  </div>
                  {JOURNEY_PHOTOS[date] && <img src={JOURNEY_PHOTOS[date]} alt={`Registro da etapa: ${title}`} loading="lazy" className="max-h-64 w-full object-cover" />}
                </article>
              </li>
            ))}
          </ol>
          <p className="mt-4 text-xs text-(--mr-text-muted)">Fonte: Diário de Bordo Científico da Money Rank, versão 2.0, consolidado em 21 de novembro de 2026.</p>
          {CRIA_CARDS.length > 0 && (
            <div className="mt-12">
              <h3 className="text-2xl font-black text-(--mr-text)">Registros do Espaço CRIA</h3>
              <p className="mb-5 mt-2 text-sm text-(--mr-text-muted)">Da discussão do tabuleiro à fabricação das peças.</p>
              <CardFanCarousel cards={CRIA_CARDS} />
            </div>
          )}
          <div className="mt-12 rounded-3xl border border-(--mr-accent)/40 bg-gradient-to-br from-(--mr-surface) to-(--mr-accent-soft) p-8">
            <p className="mr-eyebrow">Pesquisa e fundamento</p>
            <h3 className="mt-2 text-2xl font-black text-(--mr-text)">Educação financeira e fiscal conectada à vida cidadã</h3>
            <p className="mt-3 max-w-3xl leading-relaxed text-(--mr-text-muted)">Educação financeira ajuda o estudante a analisar recursos, necessidades, riscos e escolhas. Educação fiscal amplia essa visão ao relacionar tributos, direitos, deveres, serviços públicos, transparência e participação social.</p>
          </div>
        </Section>

        <Section id="equipe">
          <SectionTitle centered eyebrow="Equipe" title="Quem constrói a Money Rank" description="Estudantes e educadores reunindo programação, design e pesquisa para aproximar finanças e cidadania da realidade escolar." />
          <div className="mt-10 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-5">
            {TEAM.map(([initials, name, role, slug]) => (
              <article key={slug} className="min-w-0 rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-3 py-5 text-center sm:px-4 sm:py-6">
                <Portrait initials={initials} src={portraits[`../assets/landing/equipe/${slug}.webp`]} />
                <h3 className="mt-3 text-sm font-black leading-snug text-(--mr-text) sm:text-base">{name}</h3>
                <p className="mt-1 text-xs font-semibold leading-snug text-(--mr-text-muted)">{role}</p>
              </article>
            ))}
          </div>
        </Section>

        <Section id="faq" muted>
          <div className="mx-auto max-w-3xl">
            <SectionTitle centered eyebrow="Perguntas frequentes" title="Antes de começar" />
            <div className="mt-10 space-y-3">
              {FAQ.map(([question, answer]) => (
                <details key={question} className="group rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-5 open:border-(--mr-accent)/60">
                  <summary className="cursor-pointer list-none font-black text-(--mr-text)">
                    <span className="flex items-center justify-between gap-4">{question}<span className="text-xl text-(--mr-accent-ink) transition-transform group-open:rotate-45" aria-hidden="true">+</span></span>
                  </summary>
                  <p className="mt-3 leading-relaxed text-(--mr-text-muted)">{answer}</p>
                </details>
              ))}
            </div>
          </div>
        </Section>

        <section className="px-5 py-20 sm:px-8">
          <div className="mx-auto max-w-5xl rounded-[2rem] border-2 border-(--mr-accent)/60 bg-(--mr-surface) p-9 text-center sm:p-14" style={{ backgroundImage: 'radial-gradient(circle at 50% 0%, var(--mr-hero-glow), transparent 65%)' }}>
            <BrandMark className="mx-auto h-16 w-16" alt="" />
            <h2 className="mt-6 text-3xl font-black text-(--mr-text) sm:text-4xl">Pronto para aprender finanças e cidadania fiscal de um jeito mais prático?</h2>
            <p className="mx-auto mt-4 max-w-2xl text-lg text-(--mr-text-muted)">Explore as trilhas, enfrente desafios e acompanhe sua evolução na Money Rank.</p>
            <Link to="/login" className="mr-button-primary mt-8 min-h-14 px-7">Acessar a plataforma <ArrowForwardRounded /></Link>
          </div>
        </section>
      </main>

      <footer className="border-t border-(--mr-border) bg-(--mr-surface-muted) px-5 py-10 sm:px-8">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-5 text-center text-sm text-(--mr-text-muted) sm:flex-row sm:text-left">
          <BrandWordmark className="h-10" />
          <p>Projeto educacional em desenvolvimento para o ensino médio.</p>
        </div>
      </footer>
    </div>
  );
}
