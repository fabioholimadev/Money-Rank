export function StudioField({ label, hint, children }) {
  return (
    <label className="block">
      <span className="mb-2 block text-xs font-black uppercase tracking-wider text-(--mr-text-muted)">
        {label}
      </span>
      {children}
      {hint && <span className="mt-1.5 block text-xs text-(--mr-text-subtle)">{hint}</span>}
    </label>
  );
}

export const inputClassName =
  'min-h-11 w-full rounded-xl border border-(--mr-border-strong) bg-(--mr-canvas) px-3 py-2 text-sm text-(--mr-text) outline-none transition focus:border-(--mr-accent) disabled:opacity-60';

export const textareaClassName =
  'min-h-24 w-full resize-y rounded-xl border border-(--mr-border-strong) bg-(--mr-canvas) px-3 py-2 text-sm leading-6 text-(--mr-text) outline-none transition focus:border-(--mr-accent) disabled:opacity-60';

export function StudioSection({ title, description, children, accent = 'amber' }) {
  const accentClass = accent === 'cyan' ? 'text-cyan-300' : 'text-(--mr-accent-ink)';
  return (
    <section className="rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-4 sm:p-5">
      <h3 className={`font-black ${accentClass}`}>{title}</h3>
      {description && (
        <p className="mt-1 text-xs leading-5 text-(--mr-text-subtle)">{description}</p>
      )}
      <div className="mt-4 space-y-4">{children}</div>
    </section>
  );
}
