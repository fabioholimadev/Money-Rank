import { useId, useMemo, useState } from 'react';
import Check from '@mui/icons-material/Check';
import GroupsOutlined from '@mui/icons-material/GroupsOutlined';
import Person from '@mui/icons-material/Person';
import PhotoCamera from '@mui/icons-material/PhotoCamera';
import ProfileAvatar from './ProfileAvatar';
import WorkshopQrScanner from './WorkshopQrScanner';
import {
  AVATAR_OPTIONS,
  CLASS_OPTIONS,
  isValidAvatarId,
  isValidClassName,
} from '../constants/profileOptions';

const MAX_PHOTO_SIZE_BYTES = 5 * 1024 * 1024;
const PROFILE_PHOTO_DIMENSION = 320;
const MAX_STORED_PHOTO_LENGTH = 400_000;
const ALLOWED_PHOTO_TYPES = new Set([
  'image/jpeg',
  'image/png',
  'image/webp',
]);

function normalizeText(value) {
  return value.trim().replace(/\s+/g, ' ');
}

function validateProfile({ nome, fullName, turma, teamCode, avatarId, photoUrl }, workshopMode) {
  if (nome.length < 2) {
    return 'Digite um nome preferido com pelo menos 2 caracteres.';
  }

  if (workshopMode && fullName.length < 3) {
    return 'Digite seu nome completo.';
  }

  if (workshopMode && !turma) {
    return 'Informe sua turma.';
  }

  if (workshopMode && !/^\d{8}$/.test(teamCode)) {
    return 'Informe o código da equipe com oito dígitos.';
  }

  if (!workshopMode && !isValidClassName(turma)) {
    return 'Selecione sua turma: 3º DSA ou 3º DSB.';
  }

  if (!avatarId && (!photoUrl || workshopMode)) {
    return 'Escolha uma Capi profissional ou envie uma foto de perfil.';
  }

  return '';
}

function readFileAsDataUrl(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = () => reject(new Error('Não foi possível ler a imagem.'));
    reader.readAsDataURL(file);
  });
}

function loadImage(dataUrl) {
  return new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => resolve(image);
    image.onerror = () =>
      reject(new Error('O arquivo selecionado não contém uma imagem válida.'));
    image.src = dataUrl;
  });
}

async function createProfilePhoto(file) {
  if (!ALLOWED_PHOTO_TYPES.has(file.type)) {
    throw new Error('Escolha uma imagem JPG, PNG ou WebP.');
  }

  if (file.size > MAX_PHOTO_SIZE_BYTES) {
    throw new Error('A foto deve ter no máximo 5 MB.');
  }

  const originalDataUrl = await readFileAsDataUrl(file);
  const image = await loadImage(originalDataUrl);
  const sourceSize = Math.min(image.naturalWidth, image.naturalHeight);
  const sourceX = (image.naturalWidth - sourceSize) / 2;
  const sourceY = (image.naturalHeight - sourceSize) / 2;
  const canvas = document.createElement('canvas');
  canvas.width = PROFILE_PHOTO_DIMENSION;
  canvas.height = PROFILE_PHOTO_DIMENSION;

  const context = canvas.getContext('2d');
  if (!context) {
    throw new Error('O navegador não conseguiu preparar a foto.');
  }

  context.fillStyle = '#121110';
  context.fillRect(0, 0, canvas.width, canvas.height);
  context.drawImage(
    image,
    sourceX,
    sourceY,
    sourceSize,
    sourceSize,
    0,
    0,
    canvas.width,
    canvas.height
  );

  const preparedPhoto = canvas.toDataURL('image/jpeg', 0.84);

  if (preparedPhoto.length > MAX_STORED_PHOTO_LENGTH) {
    throw new Error(
      'Não foi possível reduzir esta foto. Escolha uma imagem mais simples.',
    );
  }

  return preparedPhoto;
}

export default function ProfileForm({
  initialProfile,
  onSubmit,
  submitLabel = 'Salvar perfil',
  requireChanges = false,
  workshopMode = false,
  initialTeamCode = '',
}) {
  const photoInputId = useId();
  const teamCodeInputId = useId();
  const initialValues = useMemo(() => {
    const initialAvatarId = isValidAvatarId(initialProfile?.avatar_id)
      ? initialProfile.avatar_id
      : '';

    return {
      nome: initialProfile?.nome ?? '',
      fullName: initialProfile?.full_name ?? '',
      turma: workshopMode
        ? initialProfile?.workshop?.className || initialProfile?.turma || ''
        : isValidClassName(initialProfile?.turma)
        ? initialProfile.turma
        : '',
      teamCode: String(initialTeamCode || '').replace(/\D/g, '').slice(0, 8),
      avatarId: initialAvatarId,
      photoUrl: initialAvatarId ? '' : initialProfile?.avatar_url ?? '',
    };
  }, [initialProfile, initialTeamCode, workshopMode]);

  const [nome, setNome] = useState(initialValues.nome);
  const [fullName, setFullName] = useState(initialValues.fullName);
  const [turma, setTurma] = useState(initialValues.turma);
  const [teamCode, setTeamCode] = useState(initialValues.teamCode);
  const [avatarId, setAvatarId] = useState(initialValues.avatarId);
  const [photoUrl, setPhotoUrl] = useState(initialValues.photoUrl);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isProcessingPhoto, setIsProcessingPhoto] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');

  const normalizedProfile = {
    nome: normalizeText(nome),
    fullName: normalizeText(fullName),
    turma,
    teamCode,
    avatarId,
    photoUrl: avatarId ? '' : photoUrl,
  };

  const hasChanges =
    normalizedProfile.nome !== normalizeText(initialValues.nome) ||
    normalizedProfile.fullName !== normalizeText(initialValues.fullName) ||
    normalizedProfile.turma !== initialValues.turma ||
    normalizedProfile.teamCode !== initialValues.teamCode ||
    normalizedProfile.avatarId !== initialValues.avatarId ||
    normalizedProfile.photoUrl !== initialValues.photoUrl;

  const selectAvatar = (selectedAvatarId) => {
    setAvatarId(selectedAvatarId);
    setPhotoUrl('');
    setErrorMessage('');
  };

  const handlePhotoChange = async (event) => {
    const file = event.target.files?.[0];
    event.target.value = '';
    if (!file) return;

    setErrorMessage('');
    setIsProcessingPhoto(true);

    try {
      const preparedPhoto = await createProfilePhoto(file);
      setPhotoUrl(preparedPhoto);
      setAvatarId('');
    } catch (error) {
      setErrorMessage(error.message);
    } finally {
      setIsProcessingPhoto(false);
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setErrorMessage('');

    const validationError = validateProfile(normalizedProfile, workshopMode);
    if (validationError) {
      setErrorMessage(validationError);
      return;
    }

    setIsSubmitting(true);

    try {
      await onSubmit({
        nome: normalizedProfile.nome,
        full_name: normalizedProfile.fullName,
        turma: normalizedProfile.turma,
        team_code: normalizedProfile.teamCode,
        avatar_id: normalizedProfile.avatarId || null,
        avatar_url: normalizedProfile.photoUrl || null,
      });
    } catch (error) {
      setErrorMessage(
        error?.message ||
          'Não foi possível salvar o perfil. Verifique sua conexão e tente novamente.'
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  const isBusy = isSubmitting || isProcessingPhoto;

  return (
    <form className="space-y-7" onSubmit={handleSubmit}>
      <div className="grid gap-5 sm:grid-cols-2">
        {workshopMode && (
          <label className="block sm:col-span-2">
            <span className="mb-2 flex items-center gap-2 text-xs font-black uppercase tracking-wider text-(--mr-text-soft)">
              <Person className="text-(--mr-accent-ink)" sx={{ fontSize: 18 }} />
              Nome completo
            </span>
            <input
              autoComplete="name"
              className="w-full rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-4 py-3.5 text-sm text-(--mr-text) outline-none transition focus:border-(--mr-accent) focus:ring-2 focus:ring-(--mr-accent)/20 placeholder:text-(--mr-text-subtle)"
              disabled={isBusy}
              maxLength={100}
              onChange={(event) => setFullName(event.target.value)}
              placeholder="Seu nome completo"
              required
              type="text"
              value={fullName}
            />
          </label>
        )}
        <label className="block">
          <span className="mb-2 flex items-center gap-2 text-xs font-black uppercase tracking-wider text-(--mr-text-soft)">
            <Person className="text-(--mr-accent-ink)" sx={{ fontSize: 18 }} />
            Nome preferido
          </span>
          <input
            autoComplete="name"
            className="w-full rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-4 py-3.5 text-sm text-(--mr-text) outline-none transition focus:border-(--mr-accent) focus:ring-2 focus:ring-(--mr-accent)/20 disabled:opacity-60 placeholder:text-(--mr-text-subtle)"
            disabled={isBusy}
            maxLength={40}
            onChange={(event) => setNome(event.target.value)}
            placeholder="Como devemos chamar você?"
            required
            type="text"
            value={nome}
          />
          <span className="mt-1.5 block text-right text-xs text-(--mr-text-subtle) font-medium">
            {nome.length}/40
          </span>
        </label>

        <label className="block">
          <span className="mb-2 flex items-center gap-2 text-xs font-black uppercase tracking-wider text-(--mr-text-soft)">
            <GroupsOutlined className="text-(--mr-accent-ink)" sx={{ fontSize: 18 }} />
            Turma
          </span>
          {workshopMode ? (
            <input
              className="w-full rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-4 py-3.5 text-sm text-(--mr-text) outline-none transition focus:border-(--mr-accent) focus:ring-2 focus:ring-(--mr-accent)/20 placeholder:text-(--mr-text-subtle)"
              disabled={isBusy}
              maxLength={80}
              onChange={(event) => setTurma(event.target.value)}
              placeholder="Ex.: 2º ano A ou comunidade"
              required
              type="text"
              value={turma}
            />
          ) : (
            <select
              className="w-full rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-4 py-3.5 text-sm text-(--mr-text) outline-none transition focus:border-(--mr-accent) focus:ring-2 focus:ring-(--mr-accent)/20 disabled:opacity-60 cursor-pointer"
              disabled={isBusy}
              onChange={(event) => setTurma(event.target.value)}
              required
              value={turma}
            >
              <option disabled value="">Selecione sua turma</option>
              {CLASS_OPTIONS.map((className) => (
                <option key={className} value={className}>{className}</option>
              ))}
            </select>
          )}
          <span className="mt-1.5 block text-xs text-(--mr-text-subtle) font-medium">
            {workshopMode
              ? 'Use a identificação que a organização da oficina informou.'
              : 'Turmas disponíveis: 3º DSA e 3º DSB.'}
          </span>
        </label>
        {workshopMode && (
          <div className="block sm:col-span-2">
            <span className="mb-2 flex items-center gap-2 text-xs font-black uppercase tracking-wider text-(--mr-text-soft)">
              <GroupsOutlined className="text-(--mr-accent-ink)" sx={{ fontSize: 18 }} />
              <label htmlFor={teamCodeInputId}>Código da equipe</label>
            </span>
            <input
              id={teamCodeInputId}
              className="w-full rounded-2xl border border-(--mr-border) bg-(--mr-surface) px-4 py-3.5 text-center font-mono text-lg tracking-[0.3em] text-(--mr-text) outline-none transition focus:border-(--mr-accent) focus:ring-2 focus:ring-(--mr-accent)/20 placeholder:text-(--mr-text-subtle)"
              disabled={isBusy}
              inputMode="numeric"
              maxLength={8}
              onChange={(event) => setTeamCode(event.target.value.replace(/\D/g, '').slice(0, 8))}
              placeholder="00000000"
              required
              value={teamCode}
            />
            <span className="mt-1.5 block text-xs text-(--mr-text-subtle) font-medium">
              Digite o código exibido pelo professor ou use a câmera para ler o QR Code.
            </span>
            <WorkshopQrScanner
              disabled={isBusy}
              onCode={(code) => {
                setTeamCode(code);
                setErrorMessage('');
              }}
            />
          </div>
        )}
      </div>

      <fieldset disabled={isBusy}>
        <legend className="text-xs font-black uppercase tracking-wider text-(--mr-text-soft)">
          Escolha sua Capi profissional
        </legend>
        <p className="mt-1 text-xs leading-relaxed text-(--mr-text-muted)">
          {workshopMode
            ? 'Este avatar aparecerá nos rankings individual e da equipe.'
            : 'Você também pode enviar uma foto pessoal logo abaixo.'}
        </p>

        <div
          aria-label="Avatares de capivaras profissionais"
          className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6"
          role="radiogroup"
        >
          {AVATAR_OPTIONS.map((avatar) => {
            const isSelected = avatar.id === avatarId;

            return (
              <button
                aria-checked={isSelected}
                aria-label={avatar.label}
                className={`relative flex min-h-36 flex-col items-center justify-center gap-2 rounded-2xl border p-2.5 transition focus:outline-none focus:ring-2 focus:ring-(--mr-accent) cursor-pointer ${
                  isSelected
                    ? 'border-(--mr-accent) bg-(--mr-accent)/10 ring-2 ring-(--mr-accent)/40 shadow-lg'
                    : 'border-(--mr-border) bg-(--mr-surface-muted) hover:border-(--mr-border-strong)'
                }`}
                key={avatar.id}
                onClick={() => selectAvatar(avatar.id)}
                role="radio"
                type="button"
              >
                <ProfileAvatar avatarId={avatar.id} size="lg" />
                <span className="text-center text-[10px] font-bold leading-tight text-(--mr-text-soft)">
                  {avatar.label}
                </span>
                {isSelected && (
                  <Check
                    className="absolute right-1.5 top-1.5 rounded-full bg-(--mr-surface) text-(--mr-accent-ink)"
                    sx={{ fontSize: 18 }}
                  />
                )}
              </button>
            );
          })}
        </div>
      </fieldset>

      {!workshopMode && <><div className="relative flex items-center gap-3">
        <span className="h-px flex-1 bg-(--mr-border)" />
        <span className="text-[10px] font-black uppercase tracking-[0.25em] text-(--mr-text-subtle)">
          ou use sua foto
        </span>
        <span className="h-px flex-1 bg-(--mr-border)" />
      </div>

      <div
        className={`flex flex-col items-center gap-4 rounded-2xl border border-dashed p-5 sm:flex-row ${
          photoUrl && !avatarId
            ? 'border-(--mr-accent)/50 bg-(--mr-accent)/5'
            : 'border-(--mr-border) bg-(--mr-surface-muted)'
        }`}
      >
        <ProfileAvatar
          avatarId={avatarId}
          name={nome || initialProfile?.nome}
          photoUrl={photoUrl}
          size="lg"
        />
        <div className="flex-1 text-center sm:text-left">
          <p className="text-sm font-bold text-(--mr-text)">
            {photoUrl && !avatarId
              ? 'Foto pessoal selecionada'
              : 'Prefere usar sua própria foto?'}
          </p>
          <p className="mt-1 text-xs leading-relaxed text-(--mr-text-muted)">
            JPG, PNG ou WebP, com até 5 MB. A imagem será recortada em formato
            quadrado e reduzida automaticamente.
          </p>
        </div>

        <input
          accept="image/jpeg,image/png,image/webp"
          className="sr-only"
          disabled={isBusy}
          id={photoInputId}
          onChange={handlePhotoChange}
          type="file"
        />
        <label
          className={`flex cursor-pointer items-center justify-center gap-2 rounded-xl border border-(--mr-border) bg-(--mr-surface) px-4 py-2.5 text-xs font-bold text-(--mr-text) transition hover:border-(--mr-accent) hover:text-(--mr-accent-ink) ${
            isBusy ? 'pointer-events-none opacity-50' : ''
          }`}
          htmlFor={photoInputId}
        >
          {isProcessingPhoto ? (
            <span
              aria-hidden="true"
              className="h-4 w-4 animate-spin rounded-full border-2 border-slate-500 border-t-(--mr-accent)"
            />
          ) : (
            <PhotoCamera sx={{ fontSize: 18 }} />
          )}
          {isProcessingPhoto
            ? 'Preparando…'
            : photoUrl && !avatarId
              ? 'Trocar foto'
              : 'Escolher foto'}
        </label>
      </div></>}

      {errorMessage && (
        <div
          className="rounded-2xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm font-semibold text-rose-300"
          role="alert"
        >
          {errorMessage}
        </div>
      )}

      <button
        className="flex w-full items-center justify-center gap-2 rounded-2xl bg-(--mr-accent) hover:bg-(--mr-accent-pressed) px-6 py-4 text-sm font-black text-(--mr-on-accent) shadow-[0_4px_0_var(--mr-accent-pressed)] transition-all active:translate-y-1 active:shadow-none focus:outline-none focus:ring-2 focus:ring-(--mr-accent) disabled:cursor-not-allowed disabled:opacity-50 cursor-pointer"
        disabled={isBusy || (requireChanges && !hasChanges)}
        type="submit"
      >
        {isSubmitting && (
          <span
            aria-hidden="true"
            className="h-4 w-4 animate-spin rounded-full border-2 border-(--mr-canvas)/30 border-t-(--mr-canvas)"
          />
        )}
        {isSubmitting ? 'Salvando…' : submitLabel}
      </button>
    </form>
  );
}
