// Grava saídas do motor de atividades JS para o teste de equivalência do porte
// Python (core/tests/test_engine_golden.py).
//
// Os sorteios usam um LCG de 32 bits cujos valores são exatos em double, então
// JS e Python recebem a mesma sequência. Cada caso guarda a semente, as
// entradas e a saída (ou a mensagem do erro).
//
// Uso: node backend/django-api/scripts/generate_engine_golden.mjs
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  ACTIVITY_IDS_BY_PHASE,
  advanceIlusaoDinheiroSession,
  buildStaticSession,
  scoreActivitySession,
} from '../../../functions/src/activityEngine.js';
import {
  buildWorkshopActivitySession,
  scoreWorkshopActivitySession,
} from '../../../functions/src/workshopActivityEngine.js';

const here = dirname(fileURLToPath(import.meta.url));
const bank = JSON.parse(readFileSync(join(here, '..', '..', '..', 'functions', 'src', 'generated', 'pedagogical-bank.json'), 'utf8'));
const DIFFICULTY_ORDER = { EASY: 0, MEDIUM: 1, HARD: 2 };

// Mesma ordem da consulta ListActivePedagogicalItemsForActivity.
const banks = Object.fromEntries(Object.entries(ACTIVITY_IDS_BY_PHASE).map(([phase, activityId]) => [
  phase,
  bank.items
    .filter((item) => item.active && item.activityId === activityId)
    .sort((a, b) => (DIFFICULTY_ORDER[a.difficulty] - DIFFICULTY_ORDER[b.difficulty])
      || (a.itemId < b.itemId ? -1 : a.itemId > b.itemId ? 1 : 0)),
]));

export function lcg(seed) {
  let state = seed >>> 0;
  return () => {
    state = (1664525 * state + 1013904223) % 4294967296;
    return state / 4294967296;
  };
}

function capture(fn) {
  try {
    return { ok: JSON.parse(JSON.stringify(fn())) };
  } catch (error) {
    return { error: error.message, errorType: error.constructor.name };
  }
}

const clone = (value) => JSON.parse(JSON.stringify(value));
// A lista completa de itens da fase 3 não muda entre etapas; fica só no
// primeiro caso para o arquivo não crescer.
function withoutItems(captured) {
  if (!captured.ok?.answerKey) return captured;
  const { items, ...answerKey } = captured.ok.answerKey;
  return { ok: { ...captured.ok, answerKey } };
}
const cases = { build: [], score: [], ilusao: [], workshopBuild: [], workshopScore: [] };

// ── Fases 1, 2 e 4: montar e corrigir ───────────────────────────────────
for (const phase of [1, 2, 4]) {
  const items = banks[phase];
  const seenOptions = [[], items.slice(0, 7).map((item) => item.itemId), items.map((item) => item.itemId)];
  const variants = phase === 2 ? [null, 'miguel-apostas', 'personagem-inexistente', 7] : [null];
  for (let seed = 1; seed <= 5; seed += 1) {
    for (const [seenIndex, seen] of seenOptions.entries()) {
      for (const variantId of variants) {
        if (variantId !== null && (seed > 2 || seenIndex > 0)) continue;
        const args = { phase, seed, variantId, seenItemIds: seen };
        const result = capture(() => buildStaticSession(phase, {
          variantId, random: lcg(seed), seenItemIds: seen, definition: { items },
        }));
        cases.build.push({ args, result });
        const buildRef = cases.build.length - 1;
        if (!result.ok || seenIndex > 0 || variantId !== null) continue;

        const key = result.ok.answerKey;
        const ids = key.selectedItemIds;
        const field = phase === 1 ? 'questionId' : phase === 2 ? 'decisionId' : 'cardId';
        const right = (item) => (phase === 2
          ? Object.entries(item.scores).sort((a, b) => b[1] - a[1])[0][0]
          : item.correctOptionId);
        const wrong = (item) => (phase === 2
          ? Object.entries(item.scores).sort((a, b) => a[1] - b[1])[0][0]
          : (item.correctOptionId === 'A' ? 'B' : 'A'));
        const byId = new Map(key.items.map((item) => [item.itemId, item]));
        const answerSets = {
          correct: ids.map((id) => ({ [field]: id, optionId: right(byId.get(id)) })),
          wrong: ids.map((id) => ({ [field]: id, optionId: wrong(byId.get(id)) })),
          mixed: ids.map((id, index) => ({ [field]: id, optionId: (index + seed) % 2 ? right(byId.get(id)) : wrong(byId.get(id)).toLowerCase() })),
          missingOne: ids.slice(1).map((id) => ({ [field]: id, optionId: 'A' })),
          duplicate: [...ids.slice(0, -1), ids[0]].map((id) => ({ [field]: id, optionId: 'A' })),
          emptyChoice: ids.map((id, index) => ({ [field]: id, optionId: index === 0 ? '  ' : 'A' })),
          unknownItem: [...ids.slice(1), 'item-inexistente'].map((id) => ({ [field]: id, optionId: 'A' })),
          invalidChoice: ids.map((id) => ({ [field]: id, optionId: 'Z' })),
          numberIds: ids.map((id) => ({ [field]: id, optionId: 1 })),
          notArray: { answers: 'x' },
          nullEntry: [null, ...ids.slice(1).map((id) => ({ [field]: id, optionId: 'A' }))],
        };
        if (phase === 2) {
          // Escolhas intermediárias (1 e 2 pontos) para cobrir notas fracionárias.
          answerSets.middle = ids.map((id, index) => ({
            decisionId: id,
            optionId: Object.entries(byId.get(id).scores).sort((a, b) => a[1] - b[1])[(index * seed + index + 1) % 4][0],
          }));
        }
        if (phase === 4) {
          answerSets.classification = ids.map((id) => ({
            cardId: id, selectedClassification: byId.get(id).correctOptionId === 'A' ? 'REAL' : 'INVENTED',
          }));
          answerSets.badClassification = ids.map((id) => ({ cardId: id, selectedClassification: 'TALVEZ' }));
        }
        for (const [label, answers] of Object.entries(answerSets)) {
          cases.score.push({
            args: { phase, seed, label, buildRef, answers },
            result: capture(() => scoreActivitySession({ phaseNumber: phase, answerKey: clone(key) }, clone(answers))),
          });
        }
      }
    }
  }
}
cases.score.push({
  args: { phase: 9, seed: 0, label: 'phase', buildRef: null, answerKey: {}, answers: [] },
  result: capture(() => scoreActivitySession({ phaseNumber: 9, answerKey: {} }, [])),
});
cases.score.push({
  args: { phase: '1', seed: 0, label: 'noItems', buildRef: null, answerKey: {}, answers: [] },
  result: capture(() => scoreActivitySession({ phaseNumber: '1', answerKey: {} }, [])),
});

// ── Fase 3: missão em seis etapas ────────────────────────────────────────
const ilusaoItems = banks[3];
for (let seed = 1; seed <= 8; seed += 1) {
  const random = lcg(seed);
  const seen = seed % 3 === 0 ? ilusaoItems.filter((item) => item.stage === 1).slice(0, 2).map((item) => item.itemId) : [];
  const built = capture(() => buildStaticSession(3, { random, seenItemIds: seen, definition: { items: ilusaoItems } }));
  const steps = [];
  let key = built.ok?.answerKey;
  let current = built.ok?.publicPayload.mission.currentItem;
  for (let step = 0; key && step < 8; step += 1) {
    const choice = 'ABCD'[(seed * 7 + step * 3) % 4];
    const input = step === 7
      ? { itemId: current?.itemId ?? 'fim', choiceId: 'A' }
      : step === 2 && seed % 4 === 0
        ? { decisionId: current.itemId, choiceId: ` ${choice.toLowerCase()} ` }
        : { itemId: current?.itemId ?? 'fim', choiceId: choice };
    const output = capture(() => advanceIlusaoDinheiroSession(clone(key), clone(input), random));
    if (output.ok) {
      key = output.ok.answerKey;
      current = output.ok.nextItem;
    }
    steps.push({ input, output: withoutItems(output) });
  }
  const finalAnswers = key?.progress?.answers ?? [];
  const extra = {
    wrongStage: capture(() => advanceIlusaoDinheiroSession(clone(built.ok.answerKey), { itemId: ilusaoItems.find((item) => item.stage === 2).itemId, choiceId: 'A' }, lcg(seed))),
    invalidChoice: capture(() => advanceIlusaoDinheiroSession(clone(built.ok.answerKey), { itemId: built.ok.publicPayload.mission.currentItem.itemId, choiceId: 'Z' }, lcg(seed))),
  };
  cases.ilusao.push({
    seed,
    seenItemIds: seen,
    build: seed === 1 ? built : withoutItems(built),
    steps,
    extra: { wrongStage: withoutItems(extra.wrongStage), invalidChoice: withoutItems(extra.invalidChoice) },
    score: capture(() => scoreActivitySession({ phaseNumber: 3, answerKey: clone(key) }, clone(finalAnswers))),
    scoreShort: capture(() => scoreActivitySession({ phaseNumber: 3, answerKey: clone(key) }, clone(finalAnswers.slice(1)))),
    scoreOffPath: capture(() => scoreActivitySession({ phaseNumber: 3, answerKey: clone(key) }, clone(finalAnswers.map((answer, index) => (index === 3 ? { ...answer, decisionId: ilusaoItems.find((item) => item.stage === 4 && !finalAnswers.some((a) => a.decisionId === item.itemId)).itemId } : answer))))),
  });
}

// ── Oficina ─────────────────────────────────────────────────────────────
for (const activityKey of ['verdadeiro-falso', 'ligar-colunas', 'completar-frases', 'quiz', 'inexistente']) {
  for (let seed = 1; seed <= 6; seed += 1) {
    const seen = seed > 4 ? Array.from({ length: seed === 5 ? 20 : 3 }, (_, index) => `wf-${activityKey === 'ligar-colunas' ? 'match' : activityKey === 'verdadeiro-falso' ? 'tf' : activityKey === 'quiz' ? 'quiz' : 'fill'}-${String(index + 1).padStart(2, '0')}`) : [];
    const result = capture(() => buildWorkshopActivitySession(activityKey, { random: lcg(seed), seenItemIds: seen }));
    cases.workshopBuild.push({ args: { activityKey, seed, seenItemIds: seen }, result });
    if (!result.ok || seed > 2) continue;
    const answers = result.ok.answerKey.answers;
    const sets = {
      correct: answers.map((answer) => ({ itemId: answer.itemId, answerIndex: answer.correctIndex })),
      asText: answers.map((answer, index) => ({ itemId: answer.itemId, answerIndex: index % 2 ? String(answer.correctIndex) : ` ${answer.correctIndex} ` })),
      mixed: answers.map((answer, index) => ({ itemId: answer.itemId, answerIndex: index % 2 ? answer.correctIndex : answer.correctIndex + 1 })),
      odd: [{ itemId: answers[0].itemId, answerIndex: null }, { itemId: answers[1].itemId, answerIndex: true }, { itemId: answers[2].itemId, answerIndex: '' }, { itemId: answers[3].itemId, answerIndex: 1.5 }, null, { answerIndex: 0 }],
      duplicateLast: [...answers.map((answer) => ({ itemId: answer.itemId, answerIndex: answer.correctIndex })), { itemId: answers[0].itemId, answerIndex: 99 }],
      empty: [],
      notArray: 'x',
    };
    for (const [label, submitted] of Object.entries(sets)) {
      cases.workshopScore.push({
        args: { activityKey, seed, label, buildRef: cases.workshopBuild.length - 1, answers: submitted },
        result: capture(() => scoreWorkshopActivitySession(clone(result.ok.answerKey), clone(submitted))),
      });
    }
  }
}
cases.workshopScore.push({
  args: { activityKey: 'x', seed: 0, label: 'noKey', buildRef: null, answerKey: null, answers: [] },
  result: capture(() => scoreWorkshopActivitySession(null, [])),
});

const out = join(here, '..', 'core', 'tests', 'fixtures');
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'engine_golden.json'), JSON.stringify({ banks, cases }));
console.log(Object.fromEntries(Object.entries(cases).map(([name, list]) => [name, list.length])));
