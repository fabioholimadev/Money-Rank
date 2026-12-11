/* ──────────────────────────────────────────────────────────────────────────
   Painel pixelado da escola (visão do professor).

   Inspirado no componente "Creator Dashboard" (KPIs com o período anterior,
   gráfico com sobreposição tracejada, funil, calendário de atividade, feed e
   tabela ordenável), adaptado aos dados do Money Rank e ao visual pixelado:
   céu, nuvens, HUD de corações e raios, gramado com flores e a capivara.
   Toda a arte é desenhada aqui, em SVG, sem imagens de terceiros.

   Dados: a resposta de GET /api/schools/:id/analytics (prop `data`) e a lista
   de GET /api/schools/:id/students (prop `students`). Sem dados, mostra um
   exemplo gerado (`demo`).
   ────────────────────────────────────────────────────────────────────────── */
import { useEffect, useId, useMemo, useRef, useState } from 'react';
import '@fontsource/pixelify-sans/500.css';
import '@fontsource/pixelify-sans/700.css';
import { ACTIVITY_NAMES, buildDemoData, rng } from './pixel-school-dashboard-demo';

const RANGES = [
  { days: 7, label: '7 DIAS' },
  { days: 30, label: '30 DIAS' },
  { days: 90, label: '90 DIAS' },
];

const METRICS = [
  { id: 'activeStudents', label: 'Alunos ativos', series: 'activeStudents', icon: 'heart' },
  { id: 'points', label: 'Moedas ganhas', series: 'points', icon: 'coin' },
  { id: 'attempts', label: 'Atividades feitas', series: 'attempts', icon: 'bolt' },
  { id: 'passedAttempts', label: 'Aprovações', series: 'passed', icon: 'star' },
];


const SORTS = [
  ['preferredName', 'Aluno'],
  ['className', 'Turma'],
  ['phasesCompleted', 'Fases'],
  ['seasonPoints', 'Pontos'],
  ['correctAnswers', 'Acertos'],
  ['lastActivityAt', 'Última atividade'],
];

/* ── formatação ─────────────────────────────────────────────────────────── */

const numberFormat = new Intl.NumberFormat('pt-BR');
const fmt = (value) => (value >= 10000 ? `${(value / 1000).toLocaleString('pt-BR', { maximumFractionDigits: 1 })} mil` : numberFormat.format(Math.round(value)));
const pct = (current, previous) => (previous === 0 ? (current > 0 ? null : 0) : ((current - previous) / previous) * 100);
const dayLabel = (iso, long = false) => new Date(`${iso}T12:00:00`).toLocaleDateString('pt-BR', long ? { weekday: 'short', day: '2-digit', month: 'short' } : { day: '2-digit', month: 'short' });
const relative = (iso) => {
  if (!iso) return '—';
  const minutes = Math.round((Date.now() - new Date(iso).getTime()) / 60000);
  if (minutes < 1) return 'agora';
  if (minutes < 60) return `há ${minutes} min`;
  const hours = Math.round(minutes / 60);
  if (hours < 24) return `há ${hours} h`;
  const days = Math.round(hours / 24);
  return days === 1 ? 'ontem' : `há ${days} dias`;
};

function useTween(target, ms = 600) {
  const [value, setValue] = useState(target);
  const from = useRef(target);
  useEffect(() => {
    const start = performance.now();
    const origin = from.current;
    let frame = 0;
    const step = (time) => {
      const progress = Math.min(1, (time - start) / ms);
      const eased = 1 - (1 - progress) ** 3;
      const current = origin + (target - origin) * eased;
      setValue(current);
      from.current = current;
      if (progress < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
    return () => cancelAnimationFrame(frame);
  }, [target, ms]);
  return value;
}

/* ── arte em pixel (SVG próprio) ────────────────────────────────────────── */

function PixelGrid({ rows, palette, size = 3, className, title }) {
  const width = rows[0].length;
  return (
    <svg className={className} width={width * size} height={rows.length * size} viewBox={`0 0 ${width} ${rows.length}`}
      shapeRendering="crispEdges" role={title ? 'img' : undefined} aria-label={title} aria-hidden={title ? undefined : true}>
      {rows.flatMap((row, y) => [...row].map((cell, x) => (cell === '.' ? null : (
        <rect key={`${x}-${y}`} x={x} y={y} width="1" height="1" fill={palette[cell]} />
      ))))}
    </svg>
  );
}

const ICONS = {
  heart: { palette: { k: '#2b1a1a', r: '#e8323c', w: '#ffb3b8' }, rows: ['.kk.kk.', 'kwrkrrk', 'krrrrrk', 'krrrrrk', '.krrrk.', '..krk..', '...k...'] },
  bolt: { palette: { k: '#3a2a05', y: '#ffd23f', o: '#f29f05' }, rows: ['...kkk', '..kyyk', '.kyyk.', 'kyyyyk', '.kkyok', '..kyk.', '.kok..', '.kk...'] },
  coin: { palette: { k: '#4a3200', y: '#ffd23f', o: '#e09b00', w: '#fff3b0' }, rows: ['.kkkk.', 'kwyyok', 'kyykok', 'kyykok', 'kyyook', '.kkkk.'] },
  star: { palette: { k: '#4a3200', y: '#ffd23f', o: '#f29f05' }, rows: ['...k...', '..kyk..', 'kkkyykk', 'kyyyyok', '.kyyok.', 'kyokyok', 'kk...kk'] },
  trophy: { palette: { k: '#4a3200', y: '#ffd23f', o: '#e09b00' }, rows: ['kkkkkkk', 'kyyyyok', 'kyyyyok', '.kyyok.', '..kok..', '..kok..', '.kkkkk.'] },
};

function Icon({ name, size = 3 }) {
  const icon = ICONS[name];
  return <PixelGrid rows={icon.rows} palette={icon.palette} size={size} />;
}

// Capivara do Money Rank em pixel art: versão do selo da marca (rosto dourado,
// focinho marrom e olhos sonolentos). Desenho próprio, 20x18, espelhado ao meio.
const CAPYBARA_HALF = [
"..kkkk....",
".kgGgok...",
".kgppokkkk",
".kgppoGGGG",
".kkooGGGGG",
"kooggGGGGG",
"koggggGGGg",
"kogggggggg",
"koggeeeggg",
"kogggggggg",
"kocgggkBBB",
"koggggbbbb",
"koggggbnbb",
"kogggbbnbb",
"kogggbbbbb",
".kogggbbbn",
".kkooBBBBB",
"..kkkkkkkk",
]
const CAPYBARA = {
  palette: {
    k: '#1a1405', g: '#d9a832', G: '#f0cb63', o: '#a87c14', p: '#7a5410',
    b: '#8a5a2b', B: '#6a4220', n: '#24150a', e: '#1a1405', c: '#e88a5a',
  },
  rows: CAPYBARA_HALF.map((half) => half + [...half].reverse().join('')),
};

function Capybara({ size = 3 }) {
  return <PixelGrid rows={CAPYBARA.rows} palette={CAPYBARA.palette} size={size} title="Capivara do Money Rank" />;
}

function Cloud({ className, size = 6 }) {
  return (
    <PixelGrid className={className} size={size} palette={{ w: '#ffffff', s: '#d7f1fb' }} rows={[
      '....wwww.......',
      '..wwwwwwww.ww..',
      '.wwwwwwwwwwwwww',
      'wwwwwwwwwwwwwww',
      'sswwwwwwwwwwwss',
      '..sssssssssss..',
    ]} />
  );
}

function Stars() {
  // Céu noturno do tema escuro: estrelas em pixel e a lua como uma moeda.
  const random = rng(42);
  const stars = Array.from({ length: 46 }, () => ({ x: random() * 100, y: random() * 38, big: random() > 0.8 }));
  return (
    <div className="mrpx-stars" aria-hidden>
      {stars.map((star, index) => (
        <i key={index} className={star.big ? 'big' : ''} style={{ left: `${star.x}%`, top: `${star.y}%`, animationDelay: `${(index % 7) * 0.4}s` }} />
      ))}
      <span className="mrpx-moon"><Icon name="coin" size={7} /></span>
    </div>
  );
}

function Ground() {
  // Faixa de grama, flores e terra que se repete no rodapé.
  const tile = [
    '................',
    '..y........y....',
    '.yoy......yoy...',
    '..y...g....y....',
    '..g..ggg...g....',
    'gGgGgGgGgGgGgGgG',
    'GGGGGGGGGGGGGGGG',
    'ddDddddDddddDddd',
    'dddDdddddDdddddD',
    'dDdddDddddddDddd',
  ];
  const palette = { y: '#ffd23f', o: '#7a4a12', g: '#3fae3a', G: '#2e8b2a', d: '#9a5a2c', D: '#7a4422' };
  const id = useId().replace(/[^a-zA-Z0-9]/g, '');
  return (
    <svg className="mrpx-ground" width="100%" height="60" aria-hidden shapeRendering="crispEdges">
      <defs>
        <pattern id={`g${id}`} width="96" height="60" patternUnits="userSpaceOnUse">
          {tile.flatMap((row, y) => [...row].map((cell, x) => (cell === '.' ? null : (
            <rect key={`${x}-${y}`} x={x * 6} y={y * 6} width="6" height="6" fill={palette[cell]} />
          ))))}
        </pattern>
      </defs>
      <rect width="100%" height="60" fill={`url(#g${id})`} />
    </svg>
  );
}

/* ══════════════════════════════════════════════════════════════════════════ */

export function PixelSchoolDashboard({
  data,
  students,
  loading = false,
  error = '',
  days = 30,
  onDaysChange,
  classId = '',
  onClassChange,
  className = '',
}) {
  const demo = useMemo(() => buildDemoData(days), [days]);
  const view = data || demo;
  const studentRows = useMemo(() => students || (data ? [] : demo.students), [students, data, demo]);
  const [now] = useState(() => Date.now());
  const [metric, setMetric] = useState('attempts');
  const [compare, setCompare] = useState(true);
  const [sort, setSort] = useState({ key: 'seasonPoints', dir: -1 });

  const current = view.kpis.current;
  const previous = view.kpis.previous;
  const metricInfo = METRICS.find((item) => item.id === metric);
  const focusClass = view.classes.find((row) => row.classId === classId);

  const sortedStudents = useMemo(() => {
    const rows = studentRows.filter((row) => !classId || row.classId === classId);
    return rows.slice().sort((left, right) => {
      const a = left[sort.key] ?? '';
      const b = right[sort.key] ?? '';
      if (typeof a === 'number' && typeof b === 'number') return (a - b) * sort.dir;
      return String(a).localeCompare(String(b), 'pt-BR') * sort.dir;
    });
  }, [studentRows, classId, sort]);

  const prizes = view.season?.prizes || [];
  const daysLeft = view.season?.endsAt ? Math.max(0, Math.ceil((new Date(view.season.endsAt).getTime() - now) / 86400000)) : null;

  return (
    <section className={`mrpx ${className}`} aria-busy={loading}>
      <style>{CSS}</style>
      <Stars />
      <Cloud className="mrpx-cloud mrpx-cloud-a" />
      <Cloud className="mrpx-cloud mrpx-cloud-b" size={4} />
      <Cloud className="mrpx-cloud mrpx-cloud-c" size={5} />

      <header className="mrpx-hud">
        <div className="mrpx-hud-side" aria-label={`Sequência: ${current.activeStudents} alunos ativos`}>
          <Icon name="bolt" size={4} /><Icon name="bolt" size={4} /><Icon name="bolt" size={4} />
        </div>
        <div className="mrpx-title">
          <Capybara size={4} />
          <div>
            <p className="mrpx-logo" aria-label="Money Rank"><span>Money</span> <b>RANK</b></p>
            <h2>{view.school?.name || 'Minha escola'}</h2>
            <p>
              {view.season ? `${view.season.name}${daysLeft !== null ? ` · termina em ${daysLeft} dia${daysLeft === 1 ? '' : 's'}` : ''}` : 'Nenhuma temporada de ranking ativa'}
              {view.demo && <span className="mrpx-tag">DADOS DE EXEMPLO</span>}
            </p>
          </div>
        </div>
        <div className="mrpx-hud-side mrpx-hud-right" aria-hidden>
          <Icon name="heart" size={4} /><Icon name="heart" size={4} /><Icon name="heart" size={4} />
        </div>
      </header>

      <div className="mrpx-toolbar">
        <div className="mrpx-segment" role="group" aria-label="Período">
          {RANGES.map((range) => (
            <button key={range.days} type="button" aria-pressed={days === range.days}
              onClick={() => onDaysChange?.(range.days)}>{range.label}</button>
          ))}
        </div>
        {focusClass && (
          <button type="button" className="mrpx-chip" onClick={() => onClassChange?.('')}>
            Turma: {focusClass.className} ✕
          </button>
        )}
        {loading && <span className="mrpx-loading">CARREGANDO…</span>}
      </div>
      {error && <p className="mrpx-error" role="alert">{error}</p>}

      <div className="mrpx-body">
        <div className="mrpx-kpis">
          {METRICS.map((item) => (
            <KpiCard key={item.id} item={item} value={current[item.id]} previous={previous[item.id]}
              active={metric === item.id} onClick={() => setMetric(item.id)}
              spark={view.series.current.map((row) => row[item.series])} />
          ))}
          <div className="mrpx-card mrpx-kpi mrpx-kpi-ring">
            <span className="mrpx-kpi-label">Taxa de acerto</span>
            <div className="mrpx-ring-row">
              <TweenNumber value={current.accuracy} format={(value) => `${value.toFixed(1)}%`} className="mrpx-kpi-value" />
              <PixelRing value={current.accuracy / 100} />
            </div>
            <Delta value={current.accuracy - previous.accuracy} suffix=" p.p." />
          </div>
        </div>

        <div className="mrpx-grid-main">
          <Panel title={`${metricInfo.label} por dia`} sub={focusClass ? focusClass.className : 'Todas as turmas'}
            action={(
              <label className="mrpx-switch">
                <input type="checkbox" checked={compare} onChange={() => setCompare((value) => !value)} />
                <span aria-hidden />
                Período anterior
              </label>
            )}>
            <StepChart current={view.series.current} previous={compare ? view.series.previous : null}
              field={metricInfo.series} label={metricInfo.label} />
          </Panel>
          <Panel title="Atividade recente" sub="Últimas atividades enviadas">
            <ul className="mrpx-feed">
              {view.recent.length === 0 && <li className="mrpx-empty">Nenhuma atividade ainda.</li>}
              {view.recent.map((row, index) => (
                <li key={`${row.createdAt}-${index}`} style={{ animationDelay: `${index * 60}ms` }}>
                  <Icon name={row.passed ? 'star' : 'heart'} size={3} />
                  <div>
                    <strong>{row.preferredName || 'Aluno'}</strong>
                    <span> {row.passed ? 'concluiu' : 'tentou'} {ACTIVITY_NAMES[row.activityId] || `a fase ${row.phaseNumber}`}</span>
                    <small>{row.className || 'Sem turma'} · {row.score} pts · {relative(row.createdAt)}</small>
                  </div>
                </li>
              ))}
            </ul>
          </Panel>
        </div>

        <div className="mrpx-grid-three">
          <Panel title="Ranking das turmas" sub={view.season?.classScoring === 'AVERAGE' ? 'Média de pontos por aluno' : 'Soma dos pontos'}>
            <ClassRanking classes={view.classes} classId={classId} onSelect={onClassChange} />
          </Panel>
          <Panel title="Funil da trilha" sub="Do cadastro ao fim da trilha">
            <Funnel steps={view.funnel} />
          </Panel>
          <Panel title="Calendário de atividades" sub="Últimas 26 semanas">
            <Heatmap cells={view.heatmap} />
          </Panel>
        </div>

        <div className="mrpx-grid-main">
          <Panel title="Alunos" sub="Clique no título da coluna para ordenar">
            <div className="mrpx-table-wrap">
              <table className="mrpx-table">
                <thead>
                  <tr>
                    {SORTS.map(([key, label]) => (
                      <th key={key} aria-sort={sort.key === key ? (sort.dir < 0 ? 'descending' : 'ascending') : 'none'}>
                        <button type="button" onClick={() => setSort((value) => ({ key, dir: value.key === key ? -value.dir : -1 }))}>
                          {label} {sort.key === key ? (sort.dir < 0 ? '▼' : '▲') : ''}
                        </button>
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {sortedStudents.length === 0 && (
                    <tr><td colSpan={SORTS.length} className="mrpx-empty">Nenhum aluno nesta seleção.</td></tr>
                  )}
                  {sortedStudents.map((row) => (
                    <tr key={row.uid}>
                      <td><strong>{row.preferredName}</strong>{row.currentStreak >= 3 && <span className="mrpx-streak" title="Sequência de dias"> 🔥{row.currentStreak}</span>}</td>
                      <td>
                        {row.classId ? (
                          <button type="button" className="mrpx-link" onClick={() => onClassChange?.(row.classId)}>{row.className}</button>
                        ) : '—'}
                      </td>
                      <td><PhaseBlocks done={row.phasesCompleted} /></td>
                      <td className="mrpx-num">{fmt(row.seasonPoints)}</td>
                      <td className="mrpx-num">{fmt(row.correctAnswers)}</td>
                      <td>{relative(row.lastActivityAt)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Panel>
          <Panel title="Prêmios da temporada" sub={view.season ? view.season.name : 'Crie uma temporada para premiar'}>
            <ul className="mrpx-prizes">
              {prizes.length === 0 && <li className="mrpx-empty">A escola ainda não definiu prêmios.</li>}
              {prizes.map((prize) => {
                const holder = prize.target === 'CLASS'
                  ? view.classes.find((row) => row.position === prize.position)?.className
                  : studentRows.slice().sort((a, b) => b.seasonPoints - a.seasonPoints)[prize.position - 1]?.preferredName;
                return (
                  <li key={`${prize.target}-${prize.position}`}>
                    <Icon name="trophy" size={4} />
                    <div>
                      <strong>{prize.position}º {prize.target === 'CLASS' ? 'turma' : 'aluno'}</strong>
                      <span>{prize.description}</span>
                      <small>Hoje: {holder || '—'}</small>
                    </div>
                  </li>
                );
              })}
            </ul>
          </Panel>
        </div>
      </div>
      <Ground />
    </section>
  );
}

/* ── peças ──────────────────────────────────────────────────────────────── */

function Panel({ title, sub, action, children }) {
  return (
    <div className="mrpx-card mrpx-panel">
      <div className="mrpx-panel-head">
        <div>
          <h3>{title}</h3>
          {sub && <p>{sub}</p>}
        </div>
        {action}
      </div>
      {children}
    </div>
  );
}

function TweenNumber({ value, format, className }) {
  const tweened = useTween(value);
  return <span className={className}>{format(tweened)}</span>;
}

function Delta({ value, suffix = '%' }) {
  if (value === null) return <div className="mrpx-delta mrpx-up">novo <span>vs anterior</span></div>;
  const up = value >= 0;
  return (
    <div className={`mrpx-delta ${up ? 'mrpx-up' : 'mrpx-down'}`}>
      {up ? '▲' : '▼'} {Math.abs(value).toLocaleString('pt-BR', { maximumFractionDigits: 1 })}{suffix}
      <span> vs anterior</span>
    </div>
  );
}

function KpiCard({ item, value, previous, active, onClick, spark }) {
  return (
    <button type="button" className={`mrpx-card mrpx-kpi ${active ? 'mrpx-active' : ''}`} aria-pressed={active} onClick={onClick}>
      <span className="mrpx-kpi-label"><Icon name={item.icon} size={2} /> {item.label}</span>
      <TweenNumber value={value} format={fmt} className="mrpx-kpi-value" />
      <Delta value={pct(value, previous)} />
      <Spark data={spark} />
    </button>
  );
}

function Spark({ data }) {
  if (data.length < 2) return null;
  const max = Math.max(1, ...data);
  const step = Math.max(1, Math.floor(data.length / 14));
  const bars = [];
  for (let index = 0; index < data.length; index += step) {
    bars.push(data.slice(index, index + step).reduce((sum, value) => sum + value, 0) / step);
  }
  return (
    <svg className="mrpx-spark" width={bars.length * 5} height="24" shapeRendering="crispEdges" aria-hidden>
      {bars.map((value, index) => {
        const height = Math.max(2, Math.round((value / max) * 22 / 2) * 2);
        return <rect key={index} x={index * 5} y={24 - height} width="4" height={height} />;
      })}
    </svg>
  );
}

function PixelRing({ value }) {
  // Anel em blocos: 12 segmentos acesos conforme a taxa.
  const lit = Math.round(Math.max(0, Math.min(1, value)) * 12);
  const cells = [[2, 0], [3, 0], [4, 1], [5, 2], [5, 3], [4, 4], [3, 5], [2, 5], [1, 4], [0, 3], [0, 2], [1, 1]];
  return (
    <svg width="42" height="42" viewBox="-0.5 -0.5 7 7" shapeRendering="crispEdges" aria-hidden>
      {cells.map(([x, y], index) => (
        <rect key={index} x={x} y={y} width="1" height="1" className={index < lit ? 'mrpx-ring-on' : 'mrpx-ring-off'} />
      ))}
    </svg>
  );
}

function StepChart({ current, previous, field, label }) {
  const wrap = useRef(null);
  const [width, setWidth] = useState(640);
  const [hover, setHover] = useState(-1);
  useEffect(() => {
    const element = wrap.current;
    if (!element) return undefined;
    const observer = new ResizeObserver(() => setWidth(element.getBoundingClientRect().width));
    observer.observe(element);
    return () => observer.disconnect();
  }, []);
  const height = 240;
  const pad = { left: 44, right: 12, top: 14, bottom: 26 };
  const innerWidth = Math.max(10, width - pad.left - pad.right);
  const innerHeight = height - pad.top - pad.bottom;
  const values = current.map((row) => row[field]);
  const before = previous ? previous.map((row) => row[field]) : [];
  const rawMax = Math.max(1, ...values, ...before);
  const magnitude = 10 ** Math.floor(Math.log10(rawMax));
  const max = Math.ceil(rawMax / (magnitude / 2)) * (magnitude / 2);
  const count = values.length;
  const slot = innerWidth / count;
  const X = (index) => pad.left + index * slot;
  const Y = (value) => pad.top + innerHeight - Math.round(((value / max) * innerHeight) / 4) * 4;
  const path = (series) => {
    let d = '';
    series.forEach((value, index) => {
      d += index === 0 ? `M${X(0)} ${Y(value)}` : ` V${Y(value)}`;
      d += ` H${X(index) + slot}`;
    });
    return d;
  };
  const ticks = [0, 0.5, 1].map((fraction) => fraction * max);
  const labelEvery = Math.ceil(count / (width < 520 ? 3 : 6));
  const onMove = (event) => {
    const box = event.currentTarget.getBoundingClientRect();
    const index = Math.floor((event.clientX - box.left - pad.left) / slot);
    setHover(index >= 0 && index < count ? index : -1);
  };
  return (
    <div ref={wrap} className="mrpx-chart">
      <svg width={width} height={height} onPointerMove={onMove} onPointerLeave={() => setHover(-1)}
        shapeRendering="crispEdges" role="img" aria-label={`${label} por dia`}>
        {ticks.map((tick) => (
          <g key={tick}>
            <line x1={pad.left} x2={width - pad.right} y1={Y(tick)} y2={Y(tick)} className="mrpx-gridline" />
            <text x={pad.left - 6} y={Y(tick) + 4} textAnchor="end" className="mrpx-axis">{fmt(tick)}</text>
          </g>
        ))}
        {current.map((row, index) => (index % labelEvery === 0 ? (
          <text key={row.date} x={X(index)} y={height - 8} className="mrpx-axis">{dayLabel(row.date)}</text>
        ) : null))}
        {previous && <path d={path(before)} className="mrpx-line-prev" />}
        <path d={`${path(values)} V${pad.top + innerHeight} H${X(0)} Z`} className="mrpx-area" />
        <path d={path(values)} className="mrpx-line" />
        {hover >= 0 && (
          <rect x={X(hover)} y={pad.top} width={slot} height={innerHeight} className="mrpx-hover" />
        )}
      </svg>
      {hover >= 0 && (
        <div className="mrpx-tooltip" style={{ left: Math.min(Math.max(X(hover) + slot + 8, 8), width - 190) }}>
          <small>{dayLabel(current[hover].date, true)}</small>
          <div><span>Este período</span><strong>{fmt(values[hover])}</strong></div>
          {previous && <div className="mrpx-muted"><span>Anterior ({dayLabel(previous[hover].date)})</span><strong>{fmt(before[hover])}</strong></div>}
        </div>
      )}
    </div>
  );
}

function ClassRanking({ classes, classId, onSelect }) {
  if (classes.length === 0) return <p className="mrpx-empty">Cadastre as turmas da escola para ver a disputa.</p>;
  const max = Math.max(1, ...classes.map((row) => row.score));
  return (
    <ol className="mrpx-classes">
      {classes.map((row) => {
        const blocks = Math.max(1, Math.round((row.score / max) * 20));
        return (
          <li key={row.classId}>
            <button type="button" aria-pressed={classId === row.classId}
              onClick={() => onSelect?.(classId === row.classId ? '' : row.classId)}>
              <span className={`mrpx-pos mrpx-pos-${row.position}`}>{row.position}º</span>
              <span className="mrpx-class-name">{row.className}</span>
              <span className="mrpx-num">{fmt(row.score)}</span>
              <span className="mrpx-blocks" aria-hidden>
                {Array.from({ length: 20 }, (_, index) => <i key={index} className={index < blocks ? 'on' : ''} />)}
              </span>
              <small>{row.participatingStudents} de {row.registeredStudents} alunos pontuaram</small>
            </button>
          </li>
        );
      })}
    </ol>
  );
}

function Funnel({ steps }) {
  const first = Math.max(1, steps[0]?.value || 0);
  return (
    <div className="mrpx-funnel">
      {steps.map((step, index) => {
        const drop = index ? 100 - (step.value / Math.max(1, steps[index - 1].value)) * 100 : 0;
        return (
          <div key={step.key}>
            <div className="mrpx-funnel-row">
              <span>{step.label}</span>
              <strong>{fmt(step.value)}{index > 0 && <small> −{drop.toFixed(0)}%</small>}</strong>
            </div>
            <div className="mrpx-bar"><i style={{ width: `${Math.max(3, (step.value / first) * 100)}%`, animationDelay: `${index * 80}ms` }} /></div>
          </div>
        );
      })}
    </div>
  );
}

function Heatmap({ cells }) {
  const [hover, setHover] = useState(null);
  const max = Math.max(1, ...cells.map((cell) => cell.attempts));
  const firstWeekday = new Date(`${cells[0]?.date}T12:00:00`).getDay();
  const padded = [...Array(firstWeekday).fill(null), ...cells];
  const weeks = [];
  for (let index = 0; index < padded.length; index += 7) weeks.push(padded.slice(index, index + 7));
  const total = cells.reduce((sum, cell) => sum + cell.attempts, 0);
  const best = cells.reduce((top, cell) => (cell.attempts > top.attempts ? cell : top), { attempts: 0, date: cells[0]?.date });
  let streak = 0;
  for (let index = cells.length - 1; index >= 0; index -= 1) {
    const weekday = new Date(`${cells[index].date}T12:00:00`).getDay();
    if (weekday === 0 || weekday === 6) continue;
    if (cells[index].attempts > 0) streak += 1; else break;
  }
  const level = (value) => (value <= 0 ? 0 : Math.min(4, 1 + Math.floor((value / max) * 3.999)));
  return (
    <div className="mrpx-heat">
      <div className="mrpx-heat-grid">
        {weeks.map((week, column) => (
          <div key={column}>
            {week.map((cell, row) => (cell ? (
              <i key={cell.date} className={`l${level(cell.attempts)}`} onPointerEnter={() => setHover(cell)}
                onPointerLeave={() => setHover(null)} title={`${cell.attempts} atividades em ${dayLabel(cell.date)}`} />
            ) : <i key={`empty-${row}`} className="none" />))}
          </div>
        ))}
      </div>
      <p className="mrpx-heat-caption">
        {hover ? <><strong>{hover.attempts}</strong> atividades · {dayLabel(hover.date, true)}</> : <><strong>{fmt(total)}</strong> atividades em 6 meses</>}
      </p>
      <div className="mrpx-heat-stats">
        <div><small>SEQUÊNCIA</small><strong>{streak} dias</strong><span>dias letivos seguidos</span></div>
        <div><small>MELHOR DIA</small><strong>{best.attempts}</strong><span>{best.date ? dayLabel(best.date) : '—'}</span></div>
      </div>
    </div>
  );
}

function PhaseBlocks({ done }) {
  return (
    <span className="mrpx-phases" title={`${done} de 4 fases concluídas`}>
      {[1, 2, 3, 4].map((phase) => <i key={phase} className={phase <= done ? 'on' : ''} />)}
    </span>
  );
}

/* ── estilo ─────────────────────────────────────────────────────────────── */

const CSS = `
.mrpx{--sky:#100e18;--sky2:#2a2416;--ink:#f4efe4;--ink2:#b9ae96;--card:#1c1912;--card2:#14120d;--line:#050403;--bevel:#3d3523;--soft:#3a3324;--soft2:#2a251a;--hl:#2e2715;--accent:#a87c14;--accent2:#d9a832;--gold:#ecc35a;--good:#5fd06a;--bad:#ff6b6b;--pill:#0f0e0c;--pilltext:#ecc35a;--shadow:rgba(0,0,0,.55);--tshadow:#000;--link:#ecc35a;--active:#2e2613;--prize:#262012;--errbg:#3a1416;--h1:#4a3b15;--h2:#7a5f1a;--h3:#b88b22;--h4:#ecc35a;--gridline:#3a3324;--prev:#7d745f;--ringoff:#3a3324;
  position:relative;overflow:hidden;border:4px solid var(--line);background:linear-gradient(180deg,var(--sky) 0%,var(--sky2) 70%);color:var(--ink);
  font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;image-rendering:pixelated}
.mrpx h2,.mrpx h3,.mrpx-kpi-value,.mrpx-segment button,.mrpx-chip,.mrpx-tag,.mrpx-loading,.mrpx-pos,.mrpx-heat-stats small,.mrpx-table th button{font-family:"Pixelify Sans",ui-monospace,monospace}
.mrpx-cloud{position:absolute;pointer-events:none;opacity:.95}
.mrpx-cloud-a{top:6px;right:34%}.mrpx-cloud-b{top:64px;right:16%}.mrpx-cloud-c{top:220px;left:2%;opacity:.7}
.mrpx-hud{position:relative;display:flex;align-items:flex-start;justify-content:space-between;gap:12px;padding:16px 20px 4px}
.mrpx-hud-side{display:flex;gap:6px;padding-top:6px}
.mrpx-title{display:flex;align-items:center;gap:14px;text-align:left;margin-right:auto;margin-left:12px;min-width:0}
.mrpx-title svg{flex-shrink:0}
.mrpx-title h2{margin:0;font-size:clamp(22px,3vw,34px);font-weight:700;letter-spacing:.02em;text-transform:uppercase;text-shadow:3px 3px 0 var(--tshadow)}
.mrpx-title p{margin:2px 0 0;font-size:13px;color:var(--ink2);display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.mrpx-tag{background:var(--gold);color:#0f0e0c;border:2px solid var(--line);padding:0 6px;font-size:11px}
.mrpx-toolbar{position:relative;display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:6px 20px 0}
.mrpx-segment{display:flex;gap:6px}
.mrpx-segment button,.mrpx-chip{border:3px solid var(--line);background:var(--pill);color:var(--pilltext);padding:4px 12px;font-size:14px;cursor:pointer;box-shadow:0 3px 0 var(--line)}
.mrpx-segment button[aria-pressed=true]{background:var(--accent2);color:#0f0e0c}
.mrpx-segment button:active,.mrpx-chip:active{transform:translateY(3px);box-shadow:none}
.mrpx-chip{background:var(--gold);color:#0f0e0c}
.mrpx-loading{font-size:13px;animation:mrpx-blink 1s steps(2) infinite}
.mrpx-error{margin:8px 20px 0;background:var(--errbg);border:3px solid var(--bad);padding:6px 10px;font-size:13px}
.mrpx-body{position:relative;display:grid;gap:14px;padding:14px 20px 18px}
.mrpx-card{background:var(--card);border:3px solid var(--line);box-shadow:inset 0 0 0 2px var(--bevel),4px 4px 0 var(--shadow)}
.mrpx-kpis{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.mrpx-kpi-ring{grid-column:1/-1}
@media(min-width:1024px){.mrpx-kpis{grid-template-columns:repeat(5,minmax(0,1fr))}.mrpx-kpi-ring{grid-column:auto}}
@media(max-width:639px){.mrpx-hud-side{display:none}.mrpx-title{margin-left:0}.mrpx-spark{display:none}.mrpx-kpi{min-height:0}.mrpx-hud,.mrpx-toolbar{padding-left:12px;padding-right:12px}.mrpx-body{padding:12px}}
.mrpx-kpi{position:relative;text-align:left;padding:12px 14px;cursor:pointer;color:inherit;font:inherit;display:flex;flex-direction:column;gap:2px;min-height:112px}
.mrpx-kpi:hover{transform:translate(-1px,-1px);box-shadow:inset 0 0 0 2px var(--bevel),5px 5px 0 var(--shadow)}
.mrpx-kpi.mrpx-active{background:var(--active);outline:3px solid var(--accent2);outline-offset:-7px}
.mrpx-kpi-ring{cursor:default}
.mrpx-kpi-label{display:flex;align-items:center;gap:6px;font-size:12.5px;font-weight:600;color:var(--ink2)}
.mrpx-kpi-value{font-size:28px;font-weight:700;line-height:1.1}
.mrpx-ring-row{display:flex;align-items:center;justify-content:space-between}
.mrpx-ring-on{fill:var(--accent2)}.mrpx-ring-off{fill:var(--ringoff)}
.mrpx-delta{font-size:12px;font-weight:700}.mrpx-delta span{font-weight:400;color:var(--ink2)}
.mrpx-up{color:var(--good)}.mrpx-down{color:var(--bad)}
.mrpx-spark{position:absolute;right:10px;bottom:10px;fill:var(--accent2);opacity:.75}
.mrpx-grid-main{display:grid;gap:14px}
@media(min-width:1180px){.mrpx-grid-main{grid-template-columns:minmax(0,1fr) 330px}}
.mrpx-grid-three{display:grid;gap:14px}
@media(min-width:1024px){.mrpx-grid-three{grid-template-columns:repeat(3,minmax(0,1fr))}}
.mrpx-panel{min-width:0;padding-bottom:12px}
.mrpx-panel-head{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:12px 14px 6px}
.mrpx-panel-head h3{margin:0;font-size:17px;font-weight:700;text-transform:uppercase;letter-spacing:.02em}
.mrpx-panel-head p{margin:2px 0 0;font-size:12px;color:var(--ink2)}
.mrpx-switch{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--ink2);cursor:pointer;white-space:nowrap}
.mrpx-switch input{position:absolute;opacity:0}
.mrpx-switch span{width:30px;height:16px;border:2px solid var(--line);background:var(--soft);position:relative}
.mrpx-switch span::after{content:"";position:absolute;top:1px;left:1px;width:10px;height:10px;background:var(--line)}
.mrpx-switch input:checked+span{background:var(--accent2)}.mrpx-switch input:checked+span::after{left:15px}
.mrpx-switch input:focus-visible+span{outline:3px solid var(--gold)}
.mrpx-chart{position:relative;padding:0 6px}
.mrpx-chart svg{display:block;touch-action:none}
.mrpx-gridline{stroke:var(--gridline);stroke-width:2;stroke-dasharray:4 4}
.mrpx-axis{font-size:11px;fill:var(--ink2)}
.mrpx-line{fill:none;stroke:var(--gold);stroke-width:4}
.mrpx-area{fill:var(--accent2);opacity:.2}
.mrpx-line-prev{fill:none;stroke:var(--prev);stroke-width:3;stroke-dasharray:6 6}
.mrpx-hover{fill:var(--gold);opacity:.18}
.mrpx-tooltip{position:absolute;top:8px;width:180px;background:var(--card);border:3px solid var(--line);box-shadow:3px 3px 0 var(--shadow);padding:6px 8px;font-size:12px;pointer-events:none}
.mrpx-tooltip div{display:flex;justify-content:space-between;gap:8px}.mrpx-tooltip small{color:var(--ink2)}
.mrpx-muted{color:var(--ink2)}
.mrpx-feed{list-style:none;margin:0;padding:0 10px;display:flex;flex-direction:column;gap:4px}
.mrpx-feed li{display:flex;gap:10px;align-items:flex-start;padding:6px 4px;border-bottom:2px dashed var(--soft);animation:mrpx-in .35s steps(4) both;font-size:13px}
.mrpx-feed small{display:block;color:var(--ink2);font-size:11.5px}
.mrpx-empty{color:var(--ink2);font-size:13px;padding:8px 14px}
.mrpx-classes{list-style:none;margin:0;padding:0 10px;display:flex;flex-direction:column;gap:6px}
.mrpx-classes button{width:100%;display:grid;grid-template-columns:34px 1fr auto;gap:2px 8px;align-items:center;text-align:left;background:none;border:2px solid transparent;padding:6px;cursor:pointer;color:inherit;font:inherit}
.mrpx-classes button:hover{border-color:var(--soft)}.mrpx-classes button[aria-pressed=true]{border-color:var(--line);background:var(--hl)}
.mrpx-classes small{grid-column:2/4;color:var(--ink2);font-size:11px}
.mrpx-pos{grid-row:1/4;font-size:18px;font-weight:700;text-align:center}
.mrpx-pos-1{color:var(--gold)}.mrpx-pos-2{color:#a9a9b8}.mrpx-pos-3{color:#c47a45}
.mrpx-class-name{font-weight:700;font-size:14px}
.mrpx-blocks{grid-column:2/4;display:flex;gap:2px}
.mrpx-blocks i{flex:1;height:10px;background:var(--soft)}.mrpx-blocks i.on{background:var(--accent2);box-shadow:inset 0 -3px 0 var(--accent)}
.mrpx-num{font-variant-numeric:tabular-nums;font-weight:700;text-align:right}
.mrpx-funnel{display:flex;flex-direction:column;gap:9px;padding:2px 14px 4px}
.mrpx-funnel-row{display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px}
.mrpx-funnel-row span{color:var(--ink2)}.mrpx-funnel-row small{color:var(--ink2);font-weight:400}
.mrpx-bar{height:16px;border:2px solid var(--line);background:var(--soft2)}
.mrpx-bar i{display:block;height:100%;background:repeating-linear-gradient(90deg,var(--accent2) 0 10px,var(--accent) 10px 12px);transform-origin:0 50%;animation:mrpx-grow .6s steps(8) both}
.mrpx-heat{padding:2px 14px 4px}
.mrpx-heat-grid{display:flex;gap:3px}
.mrpx-heat-grid>div{display:flex;flex-direction:column;gap:3px;flex:1}
.mrpx-heat-grid i{display:block;aspect-ratio:1;width:100%;background:var(--soft)}
.mrpx-heat-grid i.none{background:transparent}
.mrpx-heat-grid i.l1{background:var(--h1)}.mrpx-heat-grid i.l2{background:var(--h2)}.mrpx-heat-grid i.l3{background:var(--h3)}.mrpx-heat-grid i.l4{background:var(--h4)}
.mrpx-heat-caption{font-size:12px;color:var(--ink2);margin:8px 0}
.mrpx-heat-stats{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.mrpx-heat-stats div{border:2px solid var(--line);background:var(--card2);padding:6px 8px;display:flex;flex-direction:column}
.mrpx-heat-stats small{font-size:11px;color:var(--ink2)}.mrpx-heat-stats strong{font-size:16px}.mrpx-heat-stats span{font-size:11px;color:var(--ink2)}
.mrpx-table-wrap{overflow-x:auto;padding:0 6px}
.mrpx-table{width:100%;min-width:640px;border-collapse:collapse;font-size:13px}
.mrpx-table th{text-align:left;border-bottom:3px solid var(--line);padding:6px}
.mrpx-table th button{background:none;border:0;padding:0;font-size:13px;cursor:pointer;color:var(--ink);text-transform:uppercase}
.mrpx-table td{padding:7px 6px;border-bottom:2px dashed var(--soft)}
.mrpx-table tbody tr:hover{background:var(--hl)}
.mrpx-link{background:none;border:0;padding:0;color:var(--link);text-decoration:underline;cursor:pointer;font:inherit}
.mrpx-phases{display:inline-flex;gap:3px}.mrpx-phases i{width:12px;height:12px;border:2px solid var(--line);background:var(--soft2)}.mrpx-phases i.on{background:var(--accent2)}
.mrpx-prizes{list-style:none;margin:0;padding:0 12px;display:flex;flex-direction:column;gap:8px}
.mrpx-prizes li{display:flex;gap:10px;align-items:center;border:2px solid var(--line);background:var(--prize);padding:8px}
.mrpx-prizes div{display:flex;flex-direction:column;font-size:13px}.mrpx-prizes small{color:var(--ink2)}
.mrpx-ground{display:block}
.mrpx button:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@keyframes mrpx-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes mrpx-grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes mrpx-blink{50%{opacity:0}}
@media (prefers-reduced-motion: reduce){.mrpx *{animation-duration:1ms!important;transition-duration:1ms!important}}

:root[data-theme="light"] .mrpx{--sky:#ffd978;--sky2:#fff3d1;--ink:#1a1405;--ink2:#6b5a36;--card:#fffaf0;--card2:#fff;--line:#1a1405;--bevel:#fff;
  --soft:#eadfc4;--soft2:#f3ead4;--hl:#fff0bf;--accent:#9c7716;--accent2:#d9a832;--gold:#d9a832;--good:#1f8a3b;--bad:#c9303a;
  --pill:#0f0e0c;--pilltext:#ecc35a;--shadow:rgba(26,20,5,.35);--tshadow:#fff3d1;--link:#8a5a00;--active:#fff0bf;--prize:#fff3d1;--errbg:#ffe1e3;
  --h1:#f6e2a8;--h2:#ecc35a;--h3:#c3921f;--h4:#7a5410;--gridline:#eadfc4;--prev:#a8977a;--ringoff:#eadfc4}
.mrpx-cloud{display:none}
:root[data-theme="light"] .mrpx-cloud{display:block}
:root[data-theme="light"] .mrpx-stars{display:none}
.mrpx-stars{position:absolute;inset:0 0 auto 0;height:420px;pointer-events:none}
.mrpx-stars i{position:absolute;width:3px;height:3px;background:#f4efe4;opacity:.7;animation:mrpx-twinkle 2.8s steps(3) infinite}
.mrpx-stars i.big{width:6px;height:6px;background:var(--gold);box-shadow:-6px 0 0 -1px transparent;opacity:.9}
.mrpx-moon{position:absolute;top:18px;right:38%;filter:drop-shadow(0 0 10px rgba(236,195,90,.55))}
.mrpx-logo{margin:0 0 2px!important;font-family:"Pixelify Sans",ui-monospace,monospace;font-size:19px!important;font-weight:700;letter-spacing:.04em;display:block!important}
.mrpx-logo span{color:var(--gold);text-shadow:2px 2px 0 var(--tshadow)}
.mrpx-logo b{color:var(--ink);text-shadow:2px 2px 0 var(--accent);letter-spacing:.12em}
:root[data-theme="light"] .mrpx-logo span{color:var(--accent);text-shadow:2px 2px 0 #1a1405}
:root[data-theme="light"] .mrpx-pos-1{color:var(--accent)}
@keyframes mrpx-twinkle{50%{opacity:.2}}
`;

export default PixelSchoolDashboard;
