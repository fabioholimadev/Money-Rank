# Como rodar o Money Rank localmente

Este guia descreve o ambiente atual no Windows com PowerShell. A aplicacao usa
uma unica API HTTP em `backend/render-api`; o backend Supabase antigo foi
removido.

## 1. Pre-requisitos

- Node.js 22, que corresponde ao runtime de producao;
- npm;
- acesso ao projeto Firebase `money-rank` para testar o login Google;
- Java apenas para o modo opcional com Storage Emulator.

Confira o ambiente:

```powershell
node --version
npm --version
npx -y firebase-tools@latest --version
```

## 2. Primeira instalacao

Nao existe `package.json` na raiz. Instale cada aplicacao separadamente:

```powershell
cd frontend
npm ci

cd ..\functions
npm ci

cd ..\backend\render-api
npm ci

cd ..\..
```

Crie a configuracao do frontend:

```powershell
Copy-Item .\frontend\.env.example .\frontend\.env.local
```

O exemplo ja aponta `VITE_API_URL` para `http://localhost:8080`.

## 3. Opcao recomendada: Docker

Com o Docker Desktop ativo, um comando sobe banco, API e site:

```powershell
docker compose up -d
```

Site em `http://localhost:5173`, API em `http://localhost:8080`. Detalhes em
[`ADMIN_ESCOLAS_OFICINAS_REDESIGN.md`](ADMIN_ESCOLAS_OFICINAS_REDESIGN.md).
Para entrar como administrador, inclua seu e-mail em `ADMIN_EMAILS` no
`backend/render-api/.env.local`.

## 3.1 Fluxo diario sem Docker

Use tres terminais, todos iniciados na raiz do repositorio.

### Terminal 1 — Capi Bank local

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start-local-emulators.ps1
```

Esse comando inicia somente o SQL Connect em `127.0.0.1:9399`, suficiente para
a API HTTP atual. Ele nao depende de Java ou Docker.

### Terminal 2 — API HTTP

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start-local-api.ps1
```

Na primeira execucao, o script cria `backend/render-api/.env.local` a partir do
exemplo versionado. A configuracao local:

- escuta em `http://localhost:8080`;
- aceita o frontend em `http://localhost:5173`;
- usa o SQL Connect Emulator em `127.0.0.1:9399`;
- desativa App Check explicitamente somente em desenvolvimento.

Use `-InstallDependencies` para forcar um novo `npm ci` antes de iniciar.

### Terminal 3 — frontend

```powershell
cd frontend
npm run dev
```

Acesse o endereco exibido pelo Vite, normalmente
`http://localhost:5173`.

## 4. Verificar se o backend esta pronto

Com a API em execucao:

```powershell
Invoke-RestMethod http://localhost:8080/healthz
Invoke-WebRequest http://localhost:8080/readyz
```

- `/healthz` confirma que o processo HTTP esta ativo;
- `/readyz` confirma acesso ao Capi Bank e exige os 140 itens pedagogicos
  ativos; responde `503` quando o banco iniciou, mas ainda nao foi populado.

Se o retorno mostrar `activeItems: 0`, carregue o banco no emulador local em
um quarto terminal aberto na raiz:

```powershell
$env:FIREBASE_DATA_CONNECT_EMULATOR_HOST="127.0.0.1:9399"
cd backend\render-api
npm run bank:import
cd ..\..
Remove-Item Env:FIREBASE_DATA_CONNECT_EMULATOR_HOST
```

O nome dessa variavel pertence a CLI do Firebase. A API usa
`DATA_CONNECT_EMULATOR_HOST`, que ja esta configurada no `.env.local`.

## 5. App Check

`APP_CHECK_ENFORCEMENT=false` e aceito apenas fora de producao. A API ignora
essa desativacao quando `NODE_ENV=production`, mesmo que a variavel seja
configurada incorretamente.

Para testar localmente com App Check real:

1. altere `APP_CHECK_ENFORCEMENT=true` na API;
2. defina `VITE_FIREBASE_APPCHECK_DEBUG=true` no frontend;
3. inicie o frontend e copie o token exibido pelo SDK no console do navegador;
4. registre o token em **Firebase Console > App Check > Manage debug tokens**;
5. opcionalmente grave o token somente em `frontend/.env.local` como
   `VITE_FIREBASE_APPCHECK_DEBUG_TOKEN`.

Nunca versione ou envie um token de depuracao em builds de producao.

## 6. Pilha Firebase completa opcional

Functions e Storage nao sao necessarios para o fluxo HTTP diario. Para testar
esses emuladores de referencia:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start-local-emulators.ps1 -FullFirebaseStack
```

Esse modo inicia SQL Connect (`9399`), Functions (`5001`) e Storage (`9199`) e
exige Java no `PATH`.

## 7. IA desativada

Esta versao nao usa IA em tempo de execucao. Nao configure `GEMINI_API_KEY`,
`GEMINI_MODEL` nem variaveis equivalentes no ambiente local ou no Render. Se
um arquivo local antigo ainda contiver essas chaves, remova-as sem copiar o
valor para comandos, logs ou documentacao.

## 8. Testes e validacoes

```powershell
cd functions
npm run lint
npm test

cd ..\backend\render-api
npm test

cd ..\..\frontend
npm run lint
npm run build

cd ..
powershell -ExecutionPolicy Bypass -File .\scripts\test-dataconnect.ps1
git diff --check
```

## 9. Solucao de problemas

- **Porta 8080 ocupada:** encerre a API anterior ou altere `PORT` e
  `VITE_API_URL` juntos.
- **Porta 9399 ocupada:** encerre o SQL Connect Emulator anterior antes de
  executar o script novamente.
- **`healthz` passa e `readyz` falha:** confira o Terminal 1 e confirme que o
  banco pedagogico foi carregado.
- **Erro de CORS:** `FRONTEND_ORIGIN` aceita uma lista separada por virgulas.
  Em desenvolvimento, origens locais em `localhost`, `127.0.0.1` e `[::1]`
  sao aceitas mesmo quando o Vite escolhe outra porta livre; em producao, cada
  origem deve ser declarada explicitamente.
- **Resposta `missing_app_check`:** use a desativacao local documentada ou
  registre um token debug; producao nunca aceita o bypass.
- **Login Google falha:** habilite o provedor Google e autorize `localhost` no
  Firebase Authentication.
- **Java nao encontrado:** Java e necessario apenas com
  `-FullFirebaseStack`.
- **Referencia antiga a Gemini:** confirme que voce esta na branch
  `feat/oficina-ciencia-delas-redesign` e nao use configuracoes historicas de
  IA nesta versao.
