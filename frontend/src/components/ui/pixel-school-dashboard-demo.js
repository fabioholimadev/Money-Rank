/* Dados de exemplo do painel pixelado da escola (usados quando ainda não há dados reais). */

export const ACTIVITY_NAMES = {
  'perigo-doce-quiz': 'Perigo Doce',
  'custo-vicio': 'Custo do Vício',
  'ilusao-dinheiro-caminhos-v1': 'Ilusão do Dinheiro',
  'engenharia-desejo-fato-fake-v1': 'Engenharia do Desejo',
};

export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const isoDay = (date) => date.toISOString().slice(0, 10);

export function buildDemoData(days = 30) {
  const random = rng(days * 7919);
  const today = new Date();
  const day = (offset) => {
    const date = new Date(today);
    date.setDate(date.getDate() - offset);
    return date;
  };
  const point = (offset, boost) => {
    const weekday = day(offset).getDay();
    const school = weekday === 0 || weekday === 6 ? 0.15 : 1;
    const attempts = Math.round((14 + random() * 18) * school * boost);
    return {
      date: isoDay(day(offset)),
      attempts,
      passed: Math.round(attempts * (0.55 + random() * 0.3)),
      points: Math.round(attempts * (60 + random() * 40)),
      activeStudents: Math.min(96, Math.round(attempts * (0.7 + random() * 0.3))),
    };
  };
  const current = Array.from({ length: days }, (_, index) => point(days - 1 - index, 1 + index / days / 2));
  const previous = Array.from({ length: days }, (_, index) => point(2 * days - 1 - index, 0.85));
  const totals = (series) => {
    const attempts = series.reduce((sum, row) => sum + row.attempts, 0);
    return {
      activeStudents: Math.min(96, Math.round(series.reduce((max, row) => Math.max(max, row.activeStudents), 0) * 1.9)),
      points: series.reduce((sum, row) => sum + row.points, 0),
      attempts,
      passedAttempts: series.reduce((sum, row) => sum + row.passed, 0),
      accuracy: Math.round((62 + random() * 14) * 10) / 10,
    };
  };
  const classes = ['1º DS A', '1º DS B', '2º DS A', '3º DS A'].map((className, index) => {
    const totalPoints = Math.round(9000 - index * 1700 + random() * 1500);
    return {
      classId: `demo-${index}`, className, registeredStudents: 24 + index, participatingStudents: 20 - index,
      totalPoints, averagePoints: Math.round((totalPoints / (24 + index)) * 10) / 10, score: totalPoints,
    };
  }).sort((left, right) => right.score - left.score).map((row, index) => ({ ...row, position: index + 1 }));
  const names = ['Ana', 'Bruno', 'Carla', 'Davi', 'Elis', 'Fábio', 'Gabi', 'Heitor', 'Iara', 'João', 'Kauã', 'Lara'];
  const activities = Object.keys(ACTIVITY_NAMES);
  return {
    demo: true,
    school: { id: 'demo', name: 'ETE de exemplo' },
    range: { days, from: current[0].date, to: current[days - 1].date },
    season: {
      id: 'demo-season', name: 'Ranking de fevereiro', cadence: 'MONTHLY', classScoring: 'TOTAL', isOpen: true,
      endsAt: day(-9).toISOString(),
      prizes: [
        { target: 'CLASS', position: 1, description: 'Passeio da turma' },
        { target: 'STUDENT', position: 1, description: 'Vale-livro' },
        { target: 'STUDENT', position: 2, description: 'Kit Money Rank' },
      ],
    },
    kpis: { current: totals(current), previous: totals(previous) },
    series: { current, previous },
    funnel: [
      { key: 'registered', label: 'Cadastrados', value: 102 },
      { key: 'profile', label: 'Perfil completo', value: 96 },
      { key: 'started', label: 'Começaram a trilha', value: 88 },
      { key: 'phase1', label: 'Concluíram a fase 1', value: 71 },
      { key: 'finished', label: 'Concluíram a trilha', value: 23 },
    ],
    heatmap: Array.from({ length: 182 }, (_, index) => {
      const date = day(181 - index);
      const weekday = date.getDay();
      return { date: isoDay(date), attempts: weekday === 0 || weekday === 6 ? 0 : Math.round(random() * 30 * (index / 182)) };
    }),
    classes,
    recent: Array.from({ length: 6 }, (_, index) => ({
      preferredName: names[index * 2 % names.length], className: classes[index % classes.length].className,
      activityId: activities[index % activities.length], phaseNumber: (index % 4) + 1,
      score: 60 + (index * 7) % 40, passed: index % 3 !== 2,
      createdAt: new Date(Date.now() - (index + 1) * 11 * 60000).toISOString(),
    })),
    students: names.map((preferredName, index) => ({
      uid: `demo-${index}`, preferredName, classId: classes[index % 4].classId, className: classes[index % 4].className,
      currentPhase: (index % 5), phasesCompleted: index % 5, attempts: 3 + index, correctAnswers: 10 + index * 3,
      capiCoins: 400 + index * 90, seasonPoints: 900 - index * 55, currentStreak: index % 6,
      lastActivityAt: new Date(Date.now() - index * 5 * 3600000).toISOString(),
    })),
  };
}

