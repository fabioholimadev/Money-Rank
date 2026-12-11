// Grava como o JavaScript (WHATWG URL) trata URLs, para o teste do porte
// Python (core/tests/test_url_golden.py). Para cada entrada: href ou erro,
// partes usadas pelo Estúdio e o resultado de requireHttpsUrl e
// normalizeVideoEmbedUrl de functions/src/editorialValidation.js.
//
// Uso: node backend/django-api/scripts/generate_url_golden.mjs
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { normalizeVideoEmbedUrl, requireHttpsUrl } from '../../../functions/src/editorialValidation.js';

const here = dirname(fileURLToPath(import.meta.url));
const seed = JSON.parse(readFileSync(join(here, '..', '..', '..', 'functions', 'src', 'generated', 'editorial-seed.json'), 'utf8'));

const inputs = new Set();
(function walk(value) {
  if (typeof value === 'string' && /^\s*https?:/i.test(value)) inputs.add(value);
  else if (value && typeof value === 'object') Object.values(value).forEach(walk);
}(seed));

const hosts = [
  'example.com', 'EXAMPLE.com', 'www.Gov.BR', 'exa%41mple.com', 'xn--nxasmq6b.com', 'bücher.de', 'BÜCHER.de',
  'faß.de', 'ＥＸＡＭＰＬＥ．com', 'a..b', '.example.com', 'example.com.', 'ex ample.com', 'ex<ample.com',
  'ex%20ample.com', '127.0.0.1', '0x7f.1', '0177.0.0.1', '2130706433', '1.2.3.4.5', '256.1.1.1', '1.2.3.09',
  '999999999999', '1.2.3', '[::1]', '[2001:DB8::1]', '[::ffff:192.168.0.1]', '[1:2:3:4:5:6:7:8]', '[::1', '[gg::1]',
  'example.com:443', 'example.com:8443', 'example.com:0443', 'example.com:', 'example.com:99999', 'example.com:12a',
  'user:pa ss@example.com', 'user@example.com', '@example.com', 'a@b@example.com', 'xn--a.com', 'xn--ls8h.la',
  'éxample.com', 'ex­ample.com', 'example。com', 'localhost', 'LOCALHOST', '1.2.3.4.', '0x', 'foo.0x7f',
  'foo.09', 'a.b.c.1e1', '-example-.com', 'ex_ample.com', 'ex|ample.com', '%zz.com', 'ex%2Fample.com',
];
const tails = [
  '', '/', '/a/b/../c', '/a/./b/', '/%2e%2E/x', '/a/%2e/b', '/../../x', '/a b', '/ç', '/a%2fb', '/A?B#C',
  "/p?q=1&r=a b&s='x'", '/p?q=ç&r=%zz', '/p#frag ment`', '/p?x=1#y=2', '\\back\\slash', '/a\tb\nc', '//double',
  '/p?', '/p#', '/~user/[x]', '/a{b}|c^d', '/%', '/a%2',
];
for (const host of hosts) {
  for (const tail of ['', '/', '/a/b/../c?x=1#f']) inputs.add(`https://${host}${tail}`);
}
for (const tail of tails) inputs.add(`https://example.com${tail}`);
for (const raw of [
  '  https://example.com  ', '\thttps://exa\tmple.com/a\nb', 'HTTPS://EXAMPLE.COM/A', 'HtTpS://x.com', 'https:example.com',
  'https:/example.com', 'https:///example.com', 'https://', 'https:', 'https://:443', 'https://user@', 'http://example.com',
  'HTTP://example.com:80/', 'ftp://example.com', 'ws://example.com', 'file:///etc/passwd', 'mailto:a@b.com',
  'javascript:alert(1)', 'data:text/html,hi', 'example.com', '//example.com', '/relative', 'https//example.com',
  'git+ssh://example.com/x', 'foo://bar baz', 'foo://[::1', 'foo://ex ample', 'urn:isbn:123', 'a:', '1http://x.com',
  'https://example.com\\a\\..\\b', 'https://example.com/\u0000', 'https://exa\u0000mple.com', 'https://example.com/?a= ',
  'https://www.youtube.com/watch?v=LKXPRhJjOpQ', 'https://youtube.com/watch?v=LKXPRhJjOpQ&t=10s&start=42',
  'https://m.youtube.com/watch?v=abc_DEF-123&start=7a', 'https://www.youtube.com/shorts/abcdefghijk',
  'https://www.youtube.com/live/abcdefghijk?start=999999', 'https://www.youtube.com/embed/abcdefghijk?start=1234567',
  'https://www.youtube.com/channel/UCabcdefghijk', 'https://www.youtube.com/playlist?list=PL123456',
  'https://youtu.be/', 'https://youtu.be/abc', 'https://youtu.be/abcdefghijk?start=5', 'https://YOUTU.BE/abcdefghijk/extra',
  'https://www.youtube-nocookie.com/embed/abcdefghijk', 'https://youtube.com/watch?v=abc%20def', 'https://youtube.com/watch?v=abc+defghij',
  'https://youtube.com/watch?v=&v=abcdefghijk', 'https://youtube.com/watch?vv=abcdefghijk', 'https://www.youtube.com/watch/?v=abcdefghijk',
  'https://vimeo.com/123456', 'https://www.youtube.com.evil.com/watch?v=abcdefghijk', 'https://notyoutube.com/watch?v=abcdefghijk',
  'https://www.www.youtube.com/watch?v=abcdefghijk', 'https://youtube.com:443/embed/abcdefghijk', 'https://youtube.com/embed/abcdefghijk%3F',
  'https://youtu.be/abcdefghijk?start=00012', 'https://youtube.com/watch?start=3&v=abcdefghijk&start=4',
]) inputs.add(raw);
inputs.add('x'.repeat(5));
inputs.add(`https://example.com/${'a'.repeat(2100)}`);

function capture(fn) {
  try { return { ok: fn() }; } catch (error) { return { error: error.message }; }
}

const cases = [...inputs].map((input) => {
  const parsed = capture(() => {
    const url = new URL(input);
    return {
      href: url.toString(),
      protocol: url.protocol,
      hostname: url.hostname,
      pathname: url.pathname,
      v: url.searchParams.get('v'),
      start: url.searchParams.get('start'),
    };
  });
  return {
    input,
    url: parsed.ok ?? null,
    https: capture(() => requireHttpsUrl(input, 'URL')),
    video: capture(() => normalizeVideoEmbedUrl(input)),
  };
});

const out = join(here, '..', 'core', 'tests', 'fixtures');
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'url_golden.json'), `${JSON.stringify(cases, null, 1)}\n`);
console.log(cases.length, 'casos;', cases.filter((item) => item.url).length, 'URLs válidas');
