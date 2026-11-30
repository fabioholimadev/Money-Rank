// Grava saídas da validação editorial JS (functions/src/editorialValidation.js)
// para o teste de equivalência do porte Python (core/tests/test_editorial_golden.py).
//
// Parte dos 9 conteúdos do seed editorial e aplica mutações sistemáticas em
// cada campo (nulo, vazio, tipo errado, texto longo, espaços, chave removida,
// URLs e identificadores alterados). Saídas aprovadas guardam um hash do JSON
// com chaves ordenadas; as reprovadas guardam a mensagem.
//
// Uso: node backend/django-api/scripts/generate_editorial_golden.mjs
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  normalizeEditorialText,
  validateEditorialPayload,
  validatePedagogicalApproval,
} from '../../../functions/src/editorialValidation.js';

const here = dirname(fileURLToPath(import.meta.url));
const seed = JSON.parse(readFileSync(join(here, '..', '..', '..', 'functions', 'src', 'generated', 'editorial-seed.json'), 'utf8'));

export function stable(value) {
  if (Array.isArray(value)) return `[${value.map(stable).join(',')}]`;
  if (value && typeof value === 'object') {
    return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${stable(value[key])}`).join(',')}}`;
  }
  return JSON.stringify(value);
}
const digest = (value) => createHash('sha256').update(stable(value)).digest('hex');
const clone = (value) => JSON.parse(JSON.stringify(value));

function capture(fn) {
  try {
    return { ok: digest(fn()) };
  } catch (error) {
    return { error: error.message, errorType: error.constructor.name };
  }
}

function paths(value, prefix = [], out = []) {
  if (value && typeof value === 'object') {
    for (const [key, child] of Object.entries(value)) {
      const path = [...prefix, Array.isArray(value) ? Number(key) : key];
      out.push(path);
      paths(child, path, out);
    }
  }
  return out;
}

function setAt(target, path, mutate) {
  const parent = path.slice(0, -1).reduce((node, key) => node[key], target);
  const key = path[path.length - 1];
  mutate(parent, key);
  return target;
}

const LONG = 'x'.repeat(2500);
const MUTATIONS = {
  null: (parent, key) => { parent[key] = null; },
  empty: (parent, key) => { parent[key] = ''; },
  number: (parent, key) => { parent[key] = 7; },
  long: (parent, key) => { parent[key] = LONG; },
  spaced: (parent, key) => { if (typeof parent[key] === 'string') parent[key] = `  ${parent[key].replace(/ /g, ' \t ')} `; else parent[key] = '  x  '; },
  remove: (parent, key) => { if (Array.isArray(parent)) parent.splice(key, 1); else delete parent[key]; },
  object: (parent, key) => { parent[key] = {}; },
  list: (parent, key) => { parent[key] = []; },
  http: (parent, key) => { if (typeof parent[key] === 'string') parent[key] = parent[key].replace(/^https:/i, 'http:'); },
  upperHost: (parent, key) => { if (typeof parent[key] === 'string') parent[key] = parent[key].replace(/^https:\/\/([^/]+)/i, (m, h) => `HTTPS://${h.toUpperCase()}:443`); },
  dotted: (parent, key) => { if (typeof parent[key] === 'string') parent[key] = `${parent[key]}/./a/../b c`; },
  upperId: (parent, key) => { if (typeof parent[key] === 'string') parent[key] = parent[key].toUpperCase(); },
  stringNumber: (parent, key) => { if (typeof parent[key] === 'number') parent[key] = ` ${parent[key]} `; },
};

const items = [
  ...seed.learningModules.map((item) => ({ type: 'LEARNING_MODULE', key: item.moduleKey, phase: item.phaseNumber, payload: item.payload })),
  ...seed.activityDefinitions.map((item) => ({ type: 'ACTIVITY_DEFINITION', key: item.activityKey, phase: item.phaseNumber, payload: item.payload })),
];

const cases = [];
for (const item of items) {
  cases.push({ type: item.type, key: item.key, phase: item.phase, path: null, mutation: null, result: capture(() => validateEditorialPayload(item.type, clone(item.payload), item.key, item.phase)) });
  for (const [label, phase, key] of [['wrongPhase', item.phase + 1, item.key], ['textPhase', String(item.phase), item.key], ['wrongKey', item.phase, `${item.key}-x`]]) {
    cases.push({ type: item.type, key, phase, path: null, mutation: label, result: capture(() => validateEditorialPayload(item.type, clone(item.payload), key, phase)) });
  }
  const allPaths = paths(item.payload);
  // Campos de texto e URL em todas as profundidades, com amostragem nos arrays longos.
  const sampled = allPaths.filter((path) => !path.some((part, index) => typeof part === 'number' && part > (index < 3 ? 2 : 1)));
  for (const path of sampled) {
    const original = path.reduce((node, key) => node[key], item.payload);
    const names = typeof original === 'string'
      ? (/^https?:/i.test(original) ? ['null', 'empty', 'http', 'upperHost', 'dotted', 'spaced', 'remove'] : ['null', 'empty', 'number', 'long', 'spaced', 'upperId', 'remove'])
      : typeof original === 'number' ? ['null', 'stringNumber', 'empty', 'remove']
        : Array.isArray(original) ? ['object', 'list', 'remove'] : ['null', 'list', 'remove'];
    for (const name of names) {
      const payload = setAt(clone(item.payload), path, MUTATIONS[name]);
      cases.push({ type: item.type, key: item.key, phase: item.phase, path, mutation: name, result: capture(() => validateEditorialPayload(item.type, payload, item.key, item.phase)) });
    }
  }
}

// Aprovação pedagógica: itens com review e pesquisas aprovadas.
const approvals = [];
for (const item of items.filter((entry) => entry.type === 'ACTIVITY_DEFINITION')) {
  const reviewed = [];
  (function walk(value) {
    if (value && typeof value === 'object') {
      if (!Array.isArray(value) && value.review) reviewed.push(value);
      Object.values(value).forEach(walk);
    }
  }(item.payload));
  const approve = (payload) => {
    (function walk(value) {
      if (value && typeof value === 'object') {
        if (!Array.isArray(value) && value.review) value.review.pedagogical = 'teacher_approved';
        Object.values(value).forEach(walk);
      }
    }(payload));
    return payload;
  };
  const research = reviewed.filter((entry) => entry.review.technical === 'source_verified').map((entry) => ({
    activityKey: item.key,
    factKey: entry.id,
    status: 'TEACHER_APPROVED',
    reviewedByUid: 'prof',
    reviewedAt: '2026-11-30T00:00:00Z',
    sourceUrl: (entry.source?.url ?? entry.evidence?.url ?? '').replace(/^https:\/\/([^/]+)/, (m, h) => `https://${h.toUpperCase()}`),
    claim: entry.claim ? `  ${entry.claim}  ` : undefined,
  }));
  const variants = {
    pending: [clone(item.payload), research],
    approvedNoResearch: [approve(clone(item.payload)), []],
    approvedWithResearch: [approve(clone(item.payload)), research],
    researchRejected: [approve(clone(item.payload)), research.map((entry) => ({ ...entry, status: 'REJECTED' }))],
    researchUnreviewed: [approve(clone(item.payload)), research.map((entry) => ({ ...entry, reviewedAt: null }))],
    researchOtherUrl: [approve(clone(item.payload)), research.map((entry) => ({ ...entry, sourceUrl: 'https://example.com/outra' }))],
    researchBadUrl: [approve(clone(item.payload)), research.map((entry) => ({ ...entry, sourceUrl: 'http://example.com/x' }))],
    researchOtherClaim: [approve(clone(item.payload)), research.map((entry) => ({ ...entry, claim: 'Outra afirmação qualquer.' }))],
    badTechnical: [approve(setAt(clone(item.payload), [Object.keys(item.payload).find((k) => Array.isArray(item.payload[k]))], (p, k) => { if (p[k][0]?.review) p[k][0].review.technical = 'x'; })), research],
  };
  for (const [label, [payload, reviews]] of Object.entries(variants)) {
    for (const type of ['ACTIVITY_DEFINITION', 'LEARNING_MODULE']) {
      approvals.push({
        key: item.key, label, type, payload, research: reviews,
        result: capture(() => validatePedagogicalApproval(clone(payload), { type, key: item.key, approvedResearchReviews: clone(reviews) })),
      });
    }
  }
}

const texts = [
  ['  a  b\t\tc  ', 1, 10], [' ﻿abc ', 1, 10], ['\u001cabc', 1, 10], ['😀😀', 1, 3], ['😀', 2, 2], [' ', 1, 5], [7, 1, 5], [null, 0, 5], ['a\n\nb', 1, 5],
].map(([value, min, max]) => ({ value, min, max, result: (() => { try { return { ok: normalizeEditorialText(value, 'Campo', min, max) }; } catch (error) { return { error: error.message }; } })() }));

const out = join(here, '..', 'core', 'tests', 'fixtures');
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'editorial_golden.json'), JSON.stringify({ seed, cases, approvals, texts }));
console.log(cases.length, 'validações;', approvals.length, 'aprovações;', texts.length, 'textos;',
  cases.filter((entry) => entry.result.ok).length, 'aprovadas');
