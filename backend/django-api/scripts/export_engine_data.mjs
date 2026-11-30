// Gera os dados do motor de atividades usados pela API Django a partir dos
// módulos JS (fonte oficial enquanto a API Node existir):
//   core/engine/data/workshop_bank.json  ← functions/src/workshopQuestionBank.js
//   core/engine/data/bank_meta.json      ← loadVersion e sourceHash do banco pedagógico
//   core/engine/data/editorial_seed.json ← functions/src/generated/editorial-seed.json
//
// Uso: node backend/django-api/scripts/export_engine_data.mjs
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  validateWorkshopQuestionBank,
  WORKSHOP_ACTIVITY_KEYS,
  WORKSHOP_QUESTION_BANK,
} from '../../../functions/src/workshopQuestionBank.js';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, '..', 'core', 'engine', 'data');
mkdirSync(out, { recursive: true });

validateWorkshopQuestionBank();
writeFileSync(join(out, 'workshop_bank.json'), `${JSON.stringify({
  activityKeys: WORKSHOP_ACTIVITY_KEYS,
  questionBank: WORKSHOP_QUESTION_BANK,
}, null, 1)}\n`);

const bank = JSON.parse(readFileSync(join(here, '..', '..', '..', 'functions', 'src', 'generated', 'pedagogical-bank.json'), 'utf8'));
writeFileSync(join(out, 'bank_meta.json'), `${JSON.stringify({
  loadVersion: bank.loadVersion,
  sourceHash: bank.sourceHash,
}, null, 1)}\n`);
const editorialSeed = readFileSync(join(here, '..', '..', '..', 'functions', 'src', 'generated', 'editorial-seed.json'), 'utf8');
writeFileSync(join(out, 'editorial_seed.json'), `${JSON.stringify(JSON.parse(editorialSeed), null, 1)}\n`);
console.log('ok');
