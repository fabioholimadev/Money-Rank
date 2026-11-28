import { useTheme } from '../contexts/ThemeContext';

// Selo circular oficial (capivara dourada sobre preto).
export function BrandMark({ className = 'h-11 w-11', alt = 'Money Rank' }) {
  return <img src="/brand/money-rank-seal-192.png" alt={alt} className={`shrink-0 rounded-full object-contain ${className}`} />;
}

// Logotipo horizontal oficial; troca a cor dos traços conforme o tema.
export function BrandWordmark({ className = 'h-10', alt = 'Money Rank' }) {
  const { theme } = useTheme();
  const source = theme === 'light' ? '/brand/money-rank-wordmark-light.png' : '/brand/money-rank-wordmark-dark.png';
  return <img src={source} alt={alt} className={`w-auto object-contain ${className}`} />;
}

export function BrandName({ className = '' }) {
  return (
    <span
      className={`whitespace-nowrap font-black uppercase leading-none tracking-[-0.03em] ${className}`}
      aria-label="Money Rank"
    >
      <span className="text-(--mr-accent-ink)">Money</span>
      <span className="text-(--mr-text)"> Rank</span>
    </span>
  );
}

export default function BrandIdentity({
  className = '',
  markClassName = 'h-11 w-11',
  nameClassName = 'text-xl',
}) {
  return (
    <span className={`inline-flex items-center gap-3 ${className}`}>
      <BrandMark className={markClassName} alt="" />
      <BrandName className={nameClassName} />
    </span>
  );
}
