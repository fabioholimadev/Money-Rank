import { useState, type KeyboardEvent } from 'react';
import { ChevronLeft, ChevronRight } from 'lucide-react';

export interface CardItem {
  imgUrl: string;
  alt: string;
  title: string;
  caption: string;
  linkUrl?: string;
}

const arrowClass = 'grid size-11 shrink-0 place-items-center rounded-full border border-(--mr-border) bg-(--mr-surface) text-(--mr-accent-ink) transition-colors hover:border-(--mr-accent) focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-(--mr-accent)';

export default function CardFanCarousel({ cards }: { cards: CardItem[] }) {
  const [index, setIndex] = useState(0);
  const active = index % Math.max(cards.length, 1);
  const selected = cards[active];

  function move(step: number) {
    setIndex(previous => (previous + step + cards.length) % cards.length);
  }

  function onKeyDown(event: KeyboardEvent<HTMLElement>) {
    if (cards.length < 2 || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  }

  if (!selected) return null;

  return (
    <section aria-label="Galeria fotográfica do Espaço CRIA" onKeyDown={onKeyDown}>
      <div className="overflow-hidden rounded-3xl border border-(--mr-border) bg-linear-to-b from-(--mr-accent-soft) to-(--mr-surface)">
        <ul className="relative flex h-64 items-center justify-center [container-type:inline-size] sm:h-[23rem]">
          {cards.map((card, i) => {
            let offset = (i - active + cards.length) % cards.length;
            if (offset > Math.floor(cards.length / 2)) offset -= cards.length;
            const distance = Math.abs(offset);
            const visible = distance <= 3;
            return (
              <li
                key={card.imgUrl}
                aria-hidden={!visible}
                className="absolute aspect-[4/3] w-[58%] max-w-sm overflow-hidden rounded-xl border border-(--mr-border-strong) bg-(--mr-surface) shadow-lg motion-safe:transition-transform motion-safe:duration-500 motion-safe:ease-out"
                style={{
                  zIndex: 10 - distance,
                  visibility: visible ? 'visible' : 'hidden',
                  transform: `translate(calc(min(10.5cqw, 126px) * ${offset}), ${8 * distance ** 2}px) rotate(${7 * offset}deg) scale(${1 - 0.024 * distance ** 2})`,
                }}
              >
                <button
                  type="button"
                  onClick={() => setIndex(i)}
                  tabIndex={-1}
                  aria-label={card.title}
                  className="block size-full focus-visible:outline-2 focus-visible:outline-(--mr-accent)"
                >
                  <img src={card.imgUrl} alt={card.alt} loading="lazy" decoding="async" className="size-full object-cover" />
                </button>
              </li>
            );
          })}
        </ul>
      </div>
      <div className="mt-4 flex items-center justify-between gap-3">
        {cards.length > 1 && <button type="button" className={arrowClass} onClick={() => move(-1)} aria-label="Foto anterior"><ChevronLeft aria-hidden="true" size={19} /></button>}
        <p className="grow text-center text-sm font-semibold text-(--mr-text-muted)" role="status">{active + 1} de {cards.length}</p>
        {cards.length > 1 && <button type="button" className={arrowClass} onClick={() => move(1)} aria-label="Próxima foto"><ChevronRight aria-hidden="true" size={19} /></button>}
      </div>
      <div className="mt-3 text-center">
        <h4 className="font-bold text-(--mr-text)">{selected.title}</h4>
        <p className="mt-1 text-sm leading-relaxed text-(--mr-text-muted)">{selected.caption}</p>
        {selected.linkUrl && <a className="mt-2 inline-block text-sm font-semibold text-(--mr-accent-ink) underline underline-offset-4" href={selected.linkUrl} target="_blank" rel="noreferrer">Abrir foto</a>}
      </div>
    </section>
  );
}
