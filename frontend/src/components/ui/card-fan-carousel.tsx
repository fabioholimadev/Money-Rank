"use client";

import { useEffect, useRef, useState, type KeyboardEvent } from 'react';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import gsap from 'gsap';

export interface CardItem {
  imgUrl: string;
  alt: string;
  title: string;
  caption: string;
  linkUrl?: string;
}

const arrowClass = 'grid size-11 shrink-0 place-items-center rounded-full border border-(--mr-border) bg-(--mr-surface) text-(--mr-accent-ink) transition-colors hover:border-(--mr-accent) focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-(--mr-accent)';

export default function CardFanCarousel({ cards }: { cards: CardItem[] }) {
  const list = useRef<HTMLUListElement>(null);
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

  useEffect(() => {
    const container = list.current;
    if (!container) return;
    const cardsInFan = container.querySelectorAll<HTMLElement>('[data-fan-offset]');
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

    function layout(animate: boolean) {
      if (!container) return;
      const spacing = Math.min(container.clientWidth * 0.105, 126);
      cardsInFan.forEach(card => {
        const offset = Number(card.dataset.fanOffset);
        const distance = Math.abs(offset);
        gsap.to(card, {
          x: spacing * offset,
          y: 8 * distance ** 2,
          rotation: 7 * offset,
          scale: 1 - 0.024 * distance ** 2,
          opacity: distance <= 3 ? 1 : 0,
          duration: animate && !reducedMotion.matches ? 0.46 : 0,
          ease: 'power2.out',
          overwrite: 'auto',
        });
      });
    }

    layout(true);
    const observer = new ResizeObserver(() => layout(false));
    observer.observe(container);
    return () => {
      observer.disconnect();
      gsap.killTweensOf(cardsInFan);
    };
  }, [active, cards.length]);

  if (!selected) return null;

  return (
    <section aria-label="Galeria fotográfica do Espaço CRIA" onKeyDown={onKeyDown}>
      <div className="overflow-hidden rounded-3xl border border-(--mr-border) bg-linear-to-b from-(--mr-accent-soft) to-(--mr-surface)">
        <ul ref={list} className="relative flex h-64 items-center justify-center sm:h-[23rem]">
          {cards.map((card, i) => {
            let offset = (i - active + cards.length) % cards.length;
            if (offset > Math.floor(cards.length / 2)) offset -= cards.length;
            const visible = Math.abs(offset) <= 3;
            return (
              <li
                key={card.imgUrl}
                data-fan-offset={offset}
                aria-hidden={!visible}
                className="absolute aspect-[4/3] w-[58%] max-w-sm overflow-hidden rounded-xl border border-(--mr-border-strong) bg-(--mr-surface) shadow-lg"
                style={{ zIndex: 10 - Math.abs(offset), visibility: visible ? 'visible' : 'hidden' }}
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
