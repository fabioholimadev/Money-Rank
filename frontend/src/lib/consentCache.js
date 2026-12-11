// Lembra, durante a sessão do navegador, que o termo já foi aceito.
let accepted = false;

export function isConsentAccepted() {
  return accepted;
}

export function markConsentAccepted() {
  accepted = true;
}
