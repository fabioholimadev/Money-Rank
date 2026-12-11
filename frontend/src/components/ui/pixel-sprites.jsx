/* Sprites em pixel art desenhados para o Money Rank (SVG próprio). */

export function PixelGrid({ rows, palette, size = 3, className, title }) {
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

export function Icon({ name, size = 3 }) {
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

export function Capybara({ size = 3 }) {
  return <PixelGrid rows={CAPYBARA.rows} palette={CAPYBARA.palette} size={size} title="Capivara do Money Rank" />;
}


// Peão do tabuleiro (as quatro cores das peças impressas em 3D).
const PAWN_ROWS = [
  '....kkkk....',
  '...kwccdk...',
  '...kccddk...',
  '...kccddk...',
  '....kcdk....',
  '....kcdk....',
  '...kccddk...',
  '..kccccddk..',
  '..kccccddk..',
  '.kcccccdddk.',
  'kccccccddddk',
  'kkkkkkkkkkkk',
];
const PAWN_COLORS = {
  green: ['#3fae3a', '#1f6f1c'],
  red: ['#e8323c', '#a3171f'],
  yellow: ['#ffd23f', '#d89a00'],
  blue: ['#3f8fe0', '#1d5aa3'],
};

export function Pawn({ color = 'green', size = 6, className }) {
  const [c, d] = PAWN_COLORS[color];
  return <PixelGrid className={className} rows={PAWN_ROWS} palette={{ k: '#0f0e0c', w: '#ffffff', c, d }} size={size} />;
}

// Faixa de grama, flores e terra que se repete (rodapés das seções).
export function PixelGround({ className = '', height = 48 }) {
  return (
    <div aria-hidden="true" className={className} style={{ height, backgroundImage: 'url("/landing/ground.svg")', backgroundRepeat: 'repeat-x', backgroundSize: `${height * 1.6}px ${height}px`, imageRendering: 'pixelated' }} />
  );
}
