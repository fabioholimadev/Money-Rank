// Grava saídas da validação de arquivos do Estúdio (functions/src/teacherStudioStorage.js)
// para core/tests/test_studio_files_golden.py. O envio usa um bucket falso que
// registra caminho, conteúdo e metadados.
//
// Uso: node backend/django-api/scripts/generate_studio_files_golden.mjs
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import {
  buildTeacherStudioStoragePath,
  normalizeTeacherStudioFile,
  uploadTeacherStudioFile,
} from '../../../functions/src/teacherStudioStorage.js';

const here = dirname(fileURLToPath(import.meta.url));
const b64 = (bytes) => Buffer.from(bytes).toString('base64');
const PDF = b64(Buffer.concat([Buffer.from('%PDF-1.4\n'), Buffer.alloc(40, 7)]));
const OLE = b64(Buffer.concat([Buffer.from([0xd0, 0xcf, 0x11, 0xe0, 0xa1, 0xb1, 0x1a, 0xe1]), Buffer.alloc(30, 1)]));
const DOCX = b64(Buffer.concat([Buffer.from([0x50, 0x4b, 0x03, 0x04]), Buffer.from('....word/document.xml')]));
const PPTX = b64(Buffer.concat([Buffer.from([0x50, 0x4b, 0x05, 0x06]), Buffer.from('ppt/slides/slide1.xml')]));
const ZIP_NO_DIR = b64(Buffer.concat([Buffer.from([0x50, 0x4b, 0x03, 0x04]), Buffer.from('xl/workbook.xml')]));
const ENTITY = '3f2a9c1e-5b7d-4e8f-9a0b-1c2d3e4f5a6b';
const UPLOAD = '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d';
const TOKEN = '1b9d6bcd-bbfd-4b2d-9b5d-ab8dfbbd4bed';

const base = { actorUid: 'prof-1', entityType: 'learning_module', entityId: ENTITY.toUpperCase(), fileName: 'Aula 1 - Introdução.pdf', mimeType: 'application/pdf', base64: PDF };
const variants = {
  ok: {},
  dataUrl: { base64: `data:application/pdf;base64,${PDF}` },
  dataUrlUpper: { base64: `DATA:APPLICATION/PDF;BASE64,${PDF}` },
  dataUrlOtherMime: { base64: `data:application/msword;base64,${PDF}` },
  dataUrlBroken: { base64: `data:application/pdf,${PDF}` },
  spacedBase64: { base64: ` ${PDF} ` },
  innerSpace: { base64: `${PDF.slice(0, 8)} ${PDF.slice(8)}` },
  badPadding: { base64: `${PDF.slice(0, -2)}A=` },
  nonCanonical: { base64: 'QR==' },
  emptyBase64: { base64: '' },
  notPdf: { base64: OLE },
  mimeUpper: { mimeType: ' APPLICATION/PDF ' },
  mimeWrong: { mimeType: 'application/msword' },
  doc: { fileName: 'Plano.DOC', mimeType: 'application/msword', base64: OLE },
  ppt: { fileName: 'slides.ppt', mimeType: 'application/vnd.ms-powerpoint', base64: OLE },
  docx: { fileName: 'Relatório Final (v2).docx', mimeType: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', base64: DOCX },
  pptx: { fileName: 'Apresentação.pptx', mimeType: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', base64: PPTX },
  docxAsPptx: { fileName: 'a.pptx', mimeType: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', base64: DOCX },
  zipWithoutDir: { fileName: 'a.docx', mimeType: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', base64: ZIP_NO_DIR },
  noExtension: { fileName: 'arquivo' },
  xlsx: { fileName: 'tabela.xlsx' },
  constructorExt: { fileName: 'arquivo.constructor' },
  shortName: { fileName: 'a.' },
  slash: { fileName: 'pasta/a.pdf' },
  backslash: { fileName: 'pasta\\a.pdf' },
  control: { fileName: 'a\u0007b.pdf' },
  delChar: { fileName: 'ab\u007f.pdf' },
  longName: { fileName: `${'a'.repeat(157)}.pdf` },
  tooLong: { fileName: `${'a'.repeat(158)}.pdf` },
  symbols: { fileName: '---Ç@#$%---.pdf' },
  onlySymbols: { fileName: '@@@.pdf' },
  ligature: { fileName: 'ﬁnal ŒUVRE İstanbul.pdf' },
  longStem: { fileName: `${'ab-'.repeat(40)}.pdf` },
  emoji: { fileName: '😀 aula.pdf' },
  spacedName: { fileName: '  nome.pdf ﻿' },
  badActor: { actorUid: 'prof 1' },
  emptyActor: { actorUid: undefined },
  numberActor: { actorUid: 12345 },
  badType: { entityType: 'other' },
  badEntity: { entityId: '3f2a9c1e-5b7d-0e8f-9a0b-1c2d3e4f5a6b' },
  badVariant: { entityId: '3f2a9c1e-5b7d-4e8f-7a0b-1c2d3e4f5a6b' },
  activity: { entityType: 'ACTIVITY_DEFINITION' },
};

function capture(fn) {
  try {
    return { ok: fn() };
  } catch (error) {
    return { error: error.message };
  }
}

const cases = [];
for (const [label, change] of Object.entries(variants)) {
  const input = { ...base, ...change };
  if ('actorUid' in change && change.actorUid === undefined) delete input.actorUid;
  const normalized = capture(() => {
    const { content, ...rest } = normalizeTeacherStudioFile(input);
    return { ...rest, contentSha: createHash('sha256').update(content).digest('hex') };
  });
  const path = normalized.ok ? capture(() => buildTeacherStudioStoragePath(normalized.ok, UPLOAD.toUpperCase())) : null;
  let saved = null;
  const upload = normalized.ok ? await (async () => {
    const bucket = { name: 'money-rank.firebasestorage.app', file: (storagePath) => ({ save: async (content, options) => { saved = { storagePath, size: content.length, options }; } }) };
    try {
      return { ok: await uploadTeacherStudioFile(input, { bucket, uploadId: UPLOAD, downloadToken: TOKEN }) };
    } catch (error) {
      return { error: error.message };
    }
  })() : null;
  cases.push({ label, input, normalized, path, upload, saved });
}
cases.push({ label: 'notObject', input: null, normalized: capture(() => normalizeTeacherStudioFile(null)), path: null, upload: null, saved: null });
cases.push({ label: 'badUpload', input: base, normalized: null, path: capture(() => buildTeacherStudioStoragePath({ entityType: 'X', entityId: 'y', sha256: 'z', safeFileName: 'a' }, 'nope')), upload: null, saved: null });

const out = join(here, '..', 'core', 'tests', 'fixtures');
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'studio_files_golden.json'), `${JSON.stringify({ upload: UPLOAD, token: TOKEN, cases }, null, 1)}\n`);
console.log(cases.length, 'casos;', cases.filter((item) => item.normalized?.ok).length, 'aceitos');
