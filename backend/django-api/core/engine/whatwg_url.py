"""Parser de URL da especificação WHATWG (o `new URL()` do JavaScript).

O Estúdio editorial grava no conteúdo publicado o resultado de
`new URL(texto).toString()`. Para o Django gravar exatamente o mesmo texto, este
módulo segue a máquina de estados do "basic URL parser" da especificação
(https://url.spec.whatwg.org), sem URL base. A equivalência com o Node é
conferida por core/tests/test_url_golden.py.
"""
import re
import unicodedata

import idna

SPECIAL_PORTS = {'ftp': 21, 'file': None, 'http': 80, 'https': 443, 'ws': 80, 'wss': 443}
FORBIDDEN_HOST = set('\x00\t\n\r #/:<>?@[\\]^|')
FORBIDDEN_DOMAIN = FORBIDDEN_HOST | {chr(c) for c in range(0x20)} | {'%', '\x7f'}
ASCII_ALPHA = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
ASCII_ALNUM = ASCII_ALPHA | set('0123456789')
HEX = set('0123456789abcdefABCDEF')
EOF = None


class URLError(ValueError):
    """Equivale ao TypeError "Invalid URL" do JavaScript."""


# ── Conjuntos de codificação percentual ──────────────────────────────────

def _c0(c):
    return ord(c) < 0x20 or ord(c) > 0x7E


def _fragment(c):
    return _c0(c) or c in ' "<>`'


def _query(c):
    return _c0(c) or c in ' "#<>'


def _special_query(c):
    return _query(c) or c == "'"


def _path(c):
    return _query(c) or c in '?^`{}'


def _userinfo(c):
    return _path(c) or c in '/:;=@[\\]|'


def _encode(c, in_set):
    if not in_set(c):
        return c
    return ''.join(f'%{byte:02X}' for byte in c.encode('utf-8', 'surrogatepass'))


def percent_decode(text):
    data = text.encode('utf-8', 'surrogatepass')
    out = bytearray()
    index = 0
    while index < len(data):
        byte = data[index]
        if byte == 0x25 and index + 2 < len(data) + 0 and index + 2 <= len(data) - 1 + 0 and \
                chr(data[index + 1]) in HEX and chr(data[index + 2]) in HEX:
            out.append(int(data[index + 1:index + 3], 16))
            index += 3
        else:
            out.append(byte)
            index += 1
    return bytes(out)


# ── Host ─────────────────────────────────────────────────────────────────

def _ipv4_number(text):
    """Devolve (número, validação) ou None quando falha."""
    if text == '':
        return None
    radix = 10
    if len(text) >= 2 and text[:2] in ('0x', '0X'):
        text, radix = text[2:], 16
    elif len(text) >= 2 and text[0] == '0':
        text, radix = text[1:], 8
    if text == '':
        return 0
    digits = {10: '0123456789', 8: '01234567', 16: '0123456789abcdefABCDEF'}[radix]
    if any(c not in digits for c in text):
        return None
    return int(text, radix)


def _ends_in_number(domain):
    parts = domain.split('.')
    if parts[-1] == '':
        if len(parts) == 1:
            return False
        parts.pop()
    last = parts[-1]
    if last != '' and all(c in '0123456789' for c in last):
        return True
    return _ipv4_number(last) is not None


def _parse_ipv4(text):
    parts = text.split('.')
    if parts[-1] == '' and len(parts) > 1:
        parts.pop()
    if len(parts) > 4:
        raise URLError(text)
    numbers = []
    for part in parts:
        number = _ipv4_number(part)
        if number is None:
            raise URLError(text)
        numbers.append(number)
    if any(number > 255 for number in numbers[:-1]):
        raise URLError(text)
    if numbers[-1] >= 256 ** (5 - len(numbers)):
        raise URLError(text)
    ipv4 = numbers[-1]
    for index, number in enumerate(numbers[:-1]):
        ipv4 += number * 256 ** (3 - index)
    return '.'.join(str((ipv4 >> shift) & 0xFF) for shift in (24, 16, 8, 0))


def _parse_ipv6(text):
    address = [0] * 8
    piece_index = 0
    compress = None
    pointer = 0
    length = len(text)

    def at(position):
        return text[position] if position < length else EOF

    if at(pointer) == ':':
        if at(pointer + 1) != ':':
            raise URLError(text)
        pointer += 2
        piece_index += 1
        compress = piece_index
    while at(pointer) is not EOF:
        if piece_index == 8:
            raise URLError(text)
        if at(pointer) == ':':
            if compress is not None:
                raise URLError(text)
            pointer += 1
            piece_index += 1
            compress = piece_index
            continue
        value = 0
        size = 0
        while size < 4 and at(pointer) is not EOF and at(pointer) in HEX:
            value = value * 0x10 + int(at(pointer), 16)
            pointer += 1
            size += 1
        if at(pointer) == '.':
            if size == 0:
                raise URLError(text)
            pointer -= size
            if piece_index > 6:
                raise URLError(text)
            numbers_seen = 0
            while at(pointer) is not EOF:
                ipv4_piece = None
                if numbers_seen > 0:
                    if at(pointer) == '.' and numbers_seen < 4:
                        pointer += 1
                    else:
                        raise URLError(text)
                if at(pointer) is EOF or at(pointer) not in '0123456789':
                    raise URLError(text)
                while at(pointer) is not EOF and at(pointer) in '0123456789':
                    number = int(at(pointer))
                    if ipv4_piece is None:
                        ipv4_piece = number
                    elif ipv4_piece == 0:
                        raise URLError(text)
                    else:
                        ipv4_piece = ipv4_piece * 10 + number
                    if ipv4_piece > 255:
                        raise URLError(text)
                    pointer += 1
                address[piece_index] = address[piece_index] * 0x100 + ipv4_piece
                numbers_seen += 1
                if numbers_seen in (2, 4):
                    piece_index += 1
            if numbers_seen != 4:
                raise URLError(text)
            break
        if at(pointer) == ':':
            pointer += 1
            if at(pointer) is EOF:
                raise URLError(text)
        elif at(pointer) is not EOF:
            raise URLError(text)
        address[piece_index] = value
        piece_index += 1
    if compress is not None:
        swaps = piece_index - compress
        piece_index = 7
        while piece_index != 0 and swaps > 0:
            address[piece_index], address[compress + swaps - 1] = address[compress + swaps - 1], address[piece_index]
            piece_index -= 1
            swaps -= 1
    elif piece_index != 8:
        raise URLError(text)
    return address


def _serialize_ipv6(address):
    best_start, best_len = None, 1
    index = 0
    while index < 8:
        if address[index] == 0:
            start = index
            while index < 8 and address[index] == 0:
                index += 1
            if index - start > best_len:
                best_start, best_len = start, index - start
        else:
            index += 1
    out = ''
    ignore_zero = False
    for index in range(8):
        if ignore_zero and address[index] == 0:
            continue
        ignore_zero = False
        if best_start == index:
            out += '::' if index == 0 else ':'
            ignore_zero = True
            continue
        out += format(address[index], 'x')
        if index != 7:
            out += ':'
    return f'[{out}]'


def _domain_to_ascii(domain):
    """UTS #46 ToASCII com as opções do WHATWG (CheckHyphens=false,
    UseSTD3ASCIIRules=false, Transitional=false, VerifyDnsLength=false)."""
    try:
        mapped = idna.uts46_remap(domain, std3_rules=False, transitional=False)
    except idna.IDNAError as error:
        raise URLError(domain) from error
    mapped = unicodedata.normalize('NFC', mapped)
    labels = []
    for label in mapped.split('.'):
        if label.startswith('xn--'):
            try:
                decoded = label[4:].encode('ascii').decode('punycode')
            except (UnicodeError, ValueError) as error:
                raise URLError(domain) from error
            if decoded == '' or decoded.isascii() or _invalid_label(decoded):
                raise URLError(domain)
            labels.append(label)
        elif label.isascii():
            labels.append(label)
        else:
            if _invalid_label(label):
                raise URLError(domain)
            labels.append('xn--' + label.encode('punycode').decode('ascii'))
    return '.'.join(labels)


def _invalid_label(label):
    if unicodedata.normalize('NFC', label) != label:
        return True
    if unicodedata.category(label[0]).startswith('M'):
        return True
    try:
        remapped = idna.uts46_remap(label, std3_rules=False, transitional=False)
    except idna.IDNAError:
        return True
    return remapped != label


def parse_host(text, special):
    if text.startswith('['):
        if not text.endswith(']'):
            raise URLError(text)
        return _serialize_ipv6(_parse_ipv6(text[1:-1]))
    if not special:
        if any(c in FORBIDDEN_HOST for c in text):
            raise URLError(text)
        return ''.join(_encode(c, _c0) for c in text)
    domain = percent_decode(text).decode('utf-8', 'replace')
    ascii_domain = _domain_to_ascii(domain)
    if ascii_domain == '' or any(c in FORBIDDEN_DOMAIN for c in ascii_domain):
        raise URLError(text)
    if _ends_in_number(ascii_domain):
        return _parse_ipv4(ascii_domain)
    return ascii_domain


# ── URL ──────────────────────────────────────────────────────────────────

SINGLE_DOT = {'.', '%2e'}
DOUBLE_DOT = {'..', '.%2e', '%2e.', '%2e%2e'}
WINDOWS_DRIVE = re.compile(r'^[A-Za-z][:|]$')
NORMALIZED_DRIVE = re.compile(r'^[A-Za-z]:$')


class URL:
    def __init__(self):
        self.scheme = ''
        self.username = ''
        self.password = ''
        self.host = None
        self.port = None
        self.path = []
        self.opaque_path = None
        self.query = None
        self.fragment = None

    @property
    def special(self):
        return self.scheme in SPECIAL_PORTS

    @property
    def protocol(self):
        return f'{self.scheme}:'

    @property
    def hostname(self):
        return self.host or ''

    @property
    def pathname(self):
        if self.opaque_path is not None:
            return self.opaque_path
        return ''.join(f'/{segment}' for segment in self.path)

    @property
    def search(self):
        return f'?{self.query}' if self.query else ''

    def href(self):
        out = self.protocol
        if self.host is not None:
            out += '//'
            if self.username or self.password:
                out += self.username
                if self.password:
                    out += f':{self.password}'
                out += '@'
            out += self.host
            if self.port is not None:
                out += f':{self.port}'
        elif self.opaque_path is None and len(self.path) > 1 and self.path[0] == '':
            out += '/.'
        out += self.pathname
        if self.query is not None:
            out += f'?{self.query}'
        if self.fragment is not None:
            out += f'#{self.fragment}'
        return out

    __str__ = href

    def search_param(self, name):
        """url.searchParams.get(name)."""
        for key, value in parse_form(self.query or ''):
            if key == name:
                return value
        return None

    def _shorten(self):
        if self.scheme == 'file' and len(self.path) == 1 and NORMALIZED_DRIVE.match(self.path[0]):
            return
        if self.path:
            self.path.pop()


def parse_form(text):
    pairs = []
    for sequence in text.split('&'):
        if sequence == '':
            continue
        name, _, value = sequence.partition('=')
        decode = lambda part: percent_decode(part.replace('+', ' ')).decode('utf-8', 'replace')  # noqa: E731
        pairs.append((decode(name), decode(value)))
    return pairs


def _starts_with_drive(text, pointer):
    rest = text[pointer:]
    return (
        len(rest) >= 2 and rest[0] in ASCII_ALPHA and rest[1] in ':|'
        and (len(rest) == 2 or rest[2] in '/\\?#')
    )


def parse(raw):
    """new URL(raw) sem base. Lança URLError quando o JavaScript lançaria."""
    text = str(raw)
    text = text.strip(''.join(chr(c) for c in range(0x21)))
    text = re.sub('[\t\n\r]', '', text)
    url = URL()
    state = 'scheme start'
    buffer = ''
    at_sign_seen = inside_brackets = password_token_seen = False
    pointer = 0
    length = len(text)

    def c_at(position):
        return text[position] if 0 <= position < length else EOF

    while True:
        c = c_at(pointer)
        if state == 'scheme start':
            if c is not EOF and c in ASCII_ALPHA:
                buffer += c.lower()
                state = 'scheme'
            else:
                raise URLError(raw)  # "no scheme" sem base
        elif state == 'scheme':
            if c is not EOF and (c in ASCII_ALNUM or c in '+-.'):
                buffer += c.lower()
            elif c == ':':
                url.scheme = buffer
                buffer = ''
                if url.scheme == 'file':
                    state = 'file'
                elif url.special:
                    state = 'special authority slashes'
                elif c_at(pointer + 1) == '/':
                    state = 'path or authority'
                    pointer += 1
                else:
                    url.opaque_path = ''
                    state = 'opaque path'
            else:
                raise URLError(raw)
        elif state == 'special authority slashes':
            if c == '/' and c_at(pointer + 1) == '/':
                state = 'special authority ignore slashes'
                pointer += 1
            else:
                state = 'special authority ignore slashes'
                continue
        elif state == 'path or authority':
            if c == '/':
                state = 'authority'
            else:
                state = 'path'
                continue
        elif state == 'special authority ignore slashes':
            if c not in ('/', '\\'):
                state = 'authority'
                continue
        elif state == 'authority':
            if c == '@':
                if at_sign_seen:
                    buffer = '%40' + buffer
                at_sign_seen = True
                for code_point in buffer:
                    if code_point == ':' and not password_token_seen:
                        password_token_seen = True
                        continue
                    encoded = _encode(code_point, _userinfo)
                    if password_token_seen:
                        url.password += encoded
                    else:
                        url.username += encoded
                buffer = ''
            elif c is EOF or c in '/?#' or (url.special and c == '\\'):
                if at_sign_seen and buffer == '':
                    raise URLError(raw)
                # Volta ao início do host (a especificação recua len+1 e o laço avança 1).
                pointer -= len(buffer)
                buffer = ''
                state = 'host'
                continue
            else:
                buffer += c
        elif state == 'host':
            if c == ':' and not inside_brackets:
                if buffer == '':
                    raise URLError(raw)
                url.host = parse_host(buffer, url.special)
                buffer = ''
                state = 'port'
            elif c is EOF or c in '/?#' or (url.special and c == '\\'):
                if url.special and buffer == '':
                    raise URLError(raw)
                url.host = parse_host(buffer, url.special)
                buffer = ''
                state = 'path start'
                continue
            else:
                if c == '[':
                    inside_brackets = True
                if c == ']':
                    inside_brackets = False
                buffer += c
        elif state == 'port':
            if c is not EOF and c in '0123456789':
                buffer += c
            elif c is EOF or c in '/?#' or (url.special and c == '\\'):
                if buffer != '':
                    port = int(buffer)
                    if port > 65535:
                        raise URLError(raw)
                    url.port = None if SPECIAL_PORTS.get(url.scheme, -1) == port else port
                    buffer = ''
                state = 'path start'
                continue
            else:
                raise URLError(raw)
        elif state == 'file':
            url.host = ''
            if c in ('/', '\\'):
                state = 'file slash'
            else:
                state = 'path'
                continue
        elif state == 'file slash':
            if c in ('/', '\\'):
                state = 'file host'
            else:
                state = 'path'
                continue
        elif state == 'file host':
            if c is EOF or c in '/\\?#':
                if WINDOWS_DRIVE.match(buffer):
                    state = 'path'
                elif buffer == '':
                    url.host = ''
                    state = 'path start'
                else:
                    host = parse_host(buffer, True)
                    url.host = '' if host == 'localhost' else host
                    buffer = ''
                    state = 'path start'
                continue
            else:
                buffer += c
        elif state == 'path start':
            if url.special:
                state = 'path'
                if c not in ('/', '\\'):
                    continue
            elif c == '?':
                url.query = ''
                state = 'query'
            elif c == '#':
                url.fragment = ''
                state = 'fragment'
            elif c is not EOF:
                state = 'path'
                if c != '/':
                    continue
        elif state == 'path':
            separator = c == '/' or (url.special and c == '\\')
            if c is EOF or separator or c in '?#':
                lowered = buffer.lower()
                if lowered in DOUBLE_DOT:
                    url._shorten()
                    if not separator:
                        url.path.append('')
                elif lowered in SINGLE_DOT and not separator:
                    url.path.append('')
                elif lowered not in SINGLE_DOT:
                    if url.scheme == 'file' and not url.path and WINDOWS_DRIVE.match(buffer):
                        buffer = buffer[0] + ':'
                    url.path.append(buffer)
                buffer = ''
                if c == '?':
                    url.query = ''
                    state = 'query'
                if c == '#':
                    url.fragment = ''
                    state = 'fragment'
            else:
                buffer += _encode(c, _path)
        elif state == 'opaque path':
            if c == '?':
                url.query = ''
                state = 'query'
            elif c == '#':
                url.fragment = ''
                state = 'fragment'
            elif c is not EOF:
                url.opaque_path += _encode(c, _c0)
        elif state == 'query':
            if c is EOF or c == '#':
                in_set = _special_query if url.special else _query
                url.query += ''.join(_encode(code_point, in_set) for code_point in buffer)
                buffer = ''
                if c == '#':
                    url.fragment = ''
                    state = 'fragment'
            else:
                buffer += c
        elif state == 'fragment':
            if c is not EOF:
                url.fragment += _encode(c, _fragment)
        if c is EOF:
            break
        pointer += 1
    return url


def serialize_form(pairs):
    """URLSearchParams.toString()."""
    def encode(text):
        out = ''
        for byte in text.encode('utf-8'):
            char = chr(byte)
            if char in ASCII_ALNUM or char in '*-._':
                out += char
            elif char == ' ':
                out += '+'
            else:
                out += f'%{byte:02X}'
        return out
    return '&'.join(f'{encode(name)}={encode(value)}' for name, value in pairs)
