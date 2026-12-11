import RefreshRounded from '@mui/icons-material/RefreshRounded';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';
import { TeacherPageHeader } from '../teacher/TeacherUi';

export function AdminPageHeader({ title, description, actions }) {
  const { reload, loading } = useAdminWorkspace();
  return (
    <TeacherPageHeader
      eyebrow="Administração"
      title={title}
      description={description}
      actions={(
        <>
          {actions}
          <button type="button" onClick={() => void reload()} disabled={loading} className="mr-button-secondary text-sm disabled:opacity-50">
            <RefreshRounded sx={{ fontSize: 18 }} /> Atualizar
          </button>
        </>
      )}
    />
  );
}

export function AdminFeedback() {
  const { error, notice } = useAdminWorkspace();
  return (
    <>
      {error && <p role="alert" className="mt-5 rounded-2xl border border-(--mr-danger)/40 bg-(--mr-danger-soft) p-4 text-sm font-bold text-(--mr-danger-ink)">{error}</p>}
      {notice && <p role="status" className="mt-5 rounded-2xl border border-emerald-500/30 bg-emerald-500/10 p-4 text-sm font-bold text-emerald-300">{notice}</p>}
    </>
  );
}

export function SchoolSelect({ value, onChange, includeEmpty = 'Sem escola', onlyActive = false, className = '', ...props }) {
  const { schools } = useAdminWorkspace();
  return (
    <select value={value || ''} onChange={(event) => onChange(event.target.value)} className={`mr-field px-3 text-sm font-bold ${className}`} {...props}>
      {includeEmpty && <option value="">{includeEmpty}</option>}
      {schools.filter((school) => !onlyActive || school.active).map((school) => (
        <option key={school.id} value={school.id}>{school.name}{school.active ? '' : ' (inativa)'}</option>
      ))}
    </select>
  );
}

export function CountPill({ children }) {
  return <span className="inline-flex min-w-7 items-center justify-center rounded-full bg-(--mr-surface-sunken) px-2 py-0.5 text-xs font-black text-(--mr-text-muted)">{children}</span>;
}
