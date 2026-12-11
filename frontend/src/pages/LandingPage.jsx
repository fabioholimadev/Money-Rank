import { useState } from 'react';
import { Link } from 'react-router-dom';
import AccountTreeRounded from '@mui/icons-material/AccountTreeRounded';
import ArrowForwardRounded from '@mui/icons-material/ArrowForwardRounded';
import CloseRounded from '@mui/icons-material/CloseRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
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

const HUD = [
  ['trophy', '2º lugar', '32ª Ciência Jovem'],
  ['star', '48 partidas', 'testadas com estudantes'],
  ['coin', '360 moedas', 'impressas em 3D'],
  ['heart', '36 casas', 'no percurso do tabuleiro'],
];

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
// cartão mostra as iniciais.
const TEAM = [
  ['S', 'Syllas Nascimento', 'Professor coordenador', '/landing/equipe/syllas.webp'],
  ['AV', 'Anderson Vieira', 'Coordenador auxiliar', '/landing/equipe/anderson-vieira.webp'],
  ['CC', 'Cíntia Cristina', 'Professora voluntária', '/landing/equipe/cintia-cristina.webp'],
  ['DB', 'Danilo Barbosa', 'Professor voluntário', '/landing/equipe/danilo-barbosa.webp'],
  ['FL', 'Fabio de Lima', 'Programador', '/landing/equipe/fabio-de-lima.webp'],
  ['MV', 'Maria Vitória', 'Designer e pesquisa', '/landing/equipe/maria-vitoria.webp'],
  ['DM', 'Diógenes Melo', 'Programador', '/landing/equipe/diogenes-melo.webp'],
  ['LN', 'Laura Nislyne', 'Designer', '/landing/equipe/laura-nislyne.webp'],
  ['GH', 'Gabriel Holanda', 'Designer', '/landing/equipe/gabriel-holanda.webp'],
  ['VG', 'Vitor Gabriel', 'Designer', '/landing/equipe/vitor-gabriel.webp'],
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
      <div className="relative mx-auto max-w-6xl">{children}</div>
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

function PixelBar({ label, value, tone }) {
  const filled = Math.round(value / 5);
  return (
    <div>
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-sm font-bold text-(--mr-text-soft)">{label}</span>
        <span className="text-3xl text-(--mr-text)" style={{ fontFamily: 'var(--font-pixel)' }}>{value}%</span>
      </div>
      <div className="mt-2 grid grid-cols-20 gap-[3px]" aria-hidden="true">
        {Array.from({ length: 20 }, (_, index) => <i key={index} className={`lp-cell ${index < filled ? tone : ''}`} />)}
      </div>
    </div>
  );
}

export default function LandingPage() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div id="inicio" className="min-h-screen bg-(--mr-canvas) text-(--mr-text)">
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
        <section className="lp-hero relative isolate flex min-h-[calc(100svh-4.25rem)] items-start justify-center overflow-hidden px-5 pb-44 pt-10 sm:pb-40 sm:pt-24">
          <div className="lp-board-stage" aria-hidden="true">
            <img src={PHOTO('tabuleiro-digital')} alt="" className="lp-board" fetchPriority="high" />
          </div>
          <div className="lp-hero-fade" aria-hidden="true" />

          <div className="relative z-10 mx-auto max-w-5xl text-center">
            <p className="lp-chip">Educação financeira e fiscal para o ensino médio</p>
            <h1 className="mt-6 text-[2.15rem] leading-[1.08] text-[#f4efe4] sm:text-6xl lg:text-7xl">
              Seu dinheiro. Sua cidade.<br /><span className="text-[#ecc35a]">Sua jogada.</span>
            </h1>
            <p className="lp-sub mx-auto mt-5 max-w-xl text-lg leading-relaxed text-[#e0d8c8] sm:text-xl">
              O jogo que liga as suas escolhas aos impostos e aos serviços públicos.
            </p>
            <div className="mt-9 flex flex-col justify-center gap-3 sm:flex-row">
              <Link to="/login" className="mr-button-primary min-h-14 px-8 text-base">▶ Começar a jogar</Link>
              <a href="#jogo" className="mr-button-secondary min-h-14 px-8 text-base">Conhecer o tabuleiro</a>
            </div>
          </div>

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
            {HUD.map(([icon, value, label]) => (
              <li key={value} className="flex items-center gap-3 px-4 py-4 sm:px-6">
                <Icon name={icon} size={5} />
                <div>
                  <strong className="block text-xl leading-tight text-(--mr-text) sm:text-2xl" style={{ fontFamily: 'var(--font-pixel)' }}>{value}</strong>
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
            <Photo name="tabuleiro-fisico" alt="Tabuleiro da Money Rank montado em MDF e acrílico, com o porta-moedas ao lado" caption="Protótipo em MDF e acrílico, com o porta-moedas impresso em 3D" className="aspect-[4/3]" />
            <ol className="grid gap-4">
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
          <div className="mt-10 grid gap-6 sm:grid-cols-3">
            {PIECES.map(([name, caption]) => <Photo key={name} name={name} alt={caption} caption={caption} className="aspect-square" />)}
          </div>
        </Section>

        <Section id="plataforma">
          <div className="grid items-center gap-12 lg:grid-cols-[0.9fr_1.1fr]">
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
            <Photo name="partida" alt="Estudante jogando a Money Rank com o tabuleiro, as fichas e o app no notebook" caption="Partida de teste: tabuleiro, fichas e o app no notebook" className="aspect-[4/3] lg:rotate-[1.2deg]" />
          </div>
        </Section>

        <Section id="maker" muted className="lp-band">
          <SectionTitle eyebrow="Feito na escola" title="Cada peça saiu das mãos dos estudantes.">
            No Espaço CRIA da ETE Jurandir Bezerra Lins, a equipe modelou personagens, imprimiu 360 moedas e 16 peões, cortou o tabuleiro a laser e programou o Cofre Público.
          </SectionTitle>
          <div className="mt-12 grid auto-rows-[11rem] grid-cols-2 gap-4 sm:auto-rows-[13rem] lg:grid-cols-4">
            {MAKER.map(([name, caption, span]) => <Photo key={name} name={name} alt={caption} caption={caption} className={span} />)}
          </div>
        </Section>

        <Section id="conquistas" className="lp-trophy-band">
          <div className="grid items-center gap-12 lg:grid-cols-[1fr_1fr]">
            <div>
              <div className="flex items-center gap-4"><Icon name="trophy" size={9} /><Icon name="star" size={6} /></div>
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
          <ol className="lp-map mt-14 grid gap-5 sm:grid-cols-2 lg:grid-cols-6">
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
          <div className="mt-12 grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-5">
            {TEAM.map(([initials, name, role, src]) => (
              <article key={name} className="mr-surface p-5 text-center">
                <Portrait initials={initials} name={name} src={src} />
                <h3 className="mt-4 text-base text-(--mr-text)">{name}</h3>
                <p className="mt-1 text-xs font-bold uppercase tracking-wider text-(--mr-accent-ink)">{role}</p>
              </article>
            ))}
          </div>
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
          <div className="lp-final mx-auto max-w-4xl p-9 text-center sm:p-14">
            <div className="flex justify-center"><Capybara size={5} /></div>
            <h2 className="mt-6 text-3xl text-[#f4efe4] sm:text-5xl">Pronto para a sua jogada?</h2>
            <p className="mx-auto mt-4 max-w-xl text-lg text-[#e0d8c8]">Entre com a conta Google da escola e comece pela primeira trilha.</p>
            <Link to="/login" className="mr-button-primary mt-8 min-h-14 px-8 text-base">▶ Começar a jogar</Link>
          </div>
          <PixelGround className="mt-16" height={48} />
        </section>
      </main>

      <footer className="border-t-[3px] border-(--mr-line) bg-[#3f2716] px-5 py-10 text-[#f4efe4] sm:px-8">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-5 text-center text-sm sm:flex-row sm:text-left">
          <BrandWordmark className="h-10" />
          <p className="max-w-xl text-[#e8d9c0]">ETE Jurandir Bezerra Lins · Igarassu, PE. Projeto do Espaço CRIA, com apoio da FACEPE (Edital nº 19/2026).</p>
        </div>
      </footer>
    </div>
  );
}

const LANDING_CSS = `
.grid-cols-20{grid-template-columns:repeat(20,minmax(0,1fr))}
.lp-hero{background:radial-gradient(120% 80% at 50% 100%,#2a2010 0%,#0d0b12 60%,#07060a 100%)}
.lp-board-stage{position:absolute;inset:0;perspective:1100px;perspective-origin:50% 0%;display:flex;justify-content:center;pointer-events:none}
.lp-board{position:absolute;top:50%;width:min(1180px,135vw);max-width:none;transform:rotateX(58deg) rotateZ(-6deg);transform-origin:50% 0;
  border:10px solid #0f0e0c;outline:6px solid #a87c14;box-shadow:0 0 0 14px #2b2214,0 60px 120px rgba(0,0,0,.6);image-rendering:pixelated;
  animation:lp-drift 18s ease-in-out infinite alternate}
@keyframes lp-drift{from{transform:rotateX(58deg) rotateZ(-6deg) translateY(0)}to{transform:rotateX(58deg) rotateZ(-3deg) translateY(-14px)}}
.lp-hero-fade{position:absolute;inset:0;background:radial-gradient(60% 45% at 50% 30%,rgba(7,6,10,.85),transparent 75%),linear-gradient(180deg,rgba(7,6,10,.95) 0%,rgba(7,6,10,.8) 42%,rgba(7,6,10,.1) 72%,rgba(7,6,10,.5) 100%)}
.lp-chip{display:inline-block;max-width:100%;border:3px solid #0f0e0c;background:#ecc35a;color:#1a1405;padding:4px 12px;font-family:var(--font-pixel);font-size:13px;letter-spacing:.04em;box-shadow:3px 3px 0 #000}
.lp-hero h1{text-shadow:4px 4px 0 #000}.lp-sub{text-shadow:2px 2px 0 #000}
.lp-pawns{position:absolute;left:0;right:0;bottom:3.5rem;z-index:5;display:flex;align-items:flex-end;gap:clamp(8px,2vw,28px);padding:0 clamp(12px,5vw,72px);pointer-events:none}
.lp-pawn{filter:drop-shadow(4px 6px 0 rgba(0,0,0,.55));animation:lp-hop 2.4s steps(2) infinite}
.lp-pawn:nth-child(2){animation-delay:.6s}.lp-pawn:nth-child(4){animation-delay:1.2s}.lp-pawn:nth-child(5){animation-delay:1.8s}
@keyframes lp-hop{50%{transform:translateY(-6px)}}
@media(max-width:639px){.lp-chip{font-size:11px}.lp-pawns{bottom:3.5rem}.lp-pawn{width:42px;height:auto}.lp-board{top:62%;width:170vw}}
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
.lp-final{border:3px solid #0f0e0c;background:radial-gradient(90% 90% at 50% 0%,#3a2c10,#141019 70%);box-shadow:inset 0 0 0 3px #a87c14,8px 8px 0 rgba(0,0,0,.45)}
`;
