# Retomada — análise e redesign do site Money Rank (28/11/2026)

Trabalho pausado a pedido do usuário. Nada foi commitado. Este arquivo registra
o pedido, o que já foi feito e por onde continuar.

## 1. Pedido do usuário (ainda não iniciado, exceto o item 0)

0. Rodar o site localmente.
1. **Design:** o site está verde; a identidade do Money Rank é **dourado e
   preto**, incluindo as logos. Aplicar essa identidade.
2. **Back-end:** testar o sistema sob estresse, achar defeitos, código legado
   e processos que deixam o sistema lento.
3. **Migração:** analisar a mudança para **Python + Django** e o uso do
   **Power BI** com os dados, e dizer como fazer.
4. **Melhorias:** analisar como as atividades são feitas e como funciona a
   coleta de dados dos alunos para o professor analisar.
5. **Redesign geral padronizado** (um design system único).

## 2. O que já foi feito

- Repositório sincronizado com o GitHub (`git fetch`). A branch local
  `feat/oficina-ciencia-delas-redesign` está igual à do GitHub (`f9c0c9c`).
- **Atenção:** a `origin/main` tem commits mais novos (26/10/2026) que **não
  estão** na branch da oficina: `a8e068c` (docs sobre a relação entre os
  projetos Money Rank), `5ed2d6c` e `d512028` (motor de gamificação via RPC,
  streaks e políticas de storage). Antes do redesign, decidir qual branch é a
  base.
- Dependências instaladas com **pnpm** em `frontend/` e `backend/render-api/`
  (`node_modules` criados). O pnpm ignorou os scripts de build de
  `@firebase/util` e `protobufjs`. Não impediu o site de subir; se algo
  falhar, rodar `pnpm approve-builds`.
- `frontend/.env.local` criado a partir de `frontend/.env.example`.
- O site (Vite) subiu em `http://localhost:5173` sem erros. Foi encerrado ao
  pausar.

## 3. Bloqueio: o banco local (Capi Bank) não inicia

`scripts/start-local-emulators.ps1` falha com `Error: spawn UNKNOWN`. Ao
executar o binário direto, o Windows responde **Permission denied**:

```
C:\Users\fabio\.cache\firebase\emulators\dataconnect-emulator-3.4.19.exe
```

O arquivo foi baixado agora pela CLI do Firebase (a CLI 15.30.0 removeu a
versão 3.4.23 que estava no cache). Causa provável: o Windows (Controle
Inteligente de Aplicativos ou o Defender) bloqueando o executável recém-baixado.

Para destravar, uma destas opções:

- verificar em **Segurança do Windows > Controle de aplicativos e do navegador**
  se o arquivo foi bloqueado e liberá-lo;
- ou usar o caminho alternativo com Docker:
  `scripts/start-dataconnect-docker.ps1`.

Sem o banco, a API (`scripts/start-local-api.ps1`, porta 8080) não fica pronta
e o teste de estresse (`backend/render-api/scripts/load-test.mjs`) não pode
rodar. Depois que o banco subir, carregar o banco pedagógico com
`npm run bank:import` (ver `docs/COMO_RODAR_LOCALMENTE.md`, seção 4).

## 4. Observações para a análise

- Node instalado é **24.15**; o projeto declara `>=22 <23`. O script do
  emulador já usa Node 22 isolado via `npx`.
- `backend/render-api/.env.local` ainda tem as chaves `GEMINI_API_KEY` e
  `GEMINI_MODEL`. O próprio guia manda removê-las (a IA foi retirada).
- Há `package-lock.json` versionado e `pnpm-lock.yaml` não versionado nas
  três pastas. Escolher um gerenciador só.
- Arquivos pesados que não são código: `dataconnect/.dataconnect` (86 MB),
  `tmp/` (16 MB), `outputs/` (7 MB), `pglite-debug.log` e
  `dataconnect-debug.log` na raiz.
- Pontos de partida da auditoria: `backend/render-api/server.mjs` (cerca de
  1.400 linhas num arquivo só), `functions/` (Cloud Functions mantidas só como
  referência), `frontend/src/pages/TeacherDashboard.jsx` (739 linhas) e
  `TeacherStudio.jsx` (678 linhas).
- Ativos de marca atuais: `frontend/public/brand/capi-mark.png`,
  `frontend/public/favicon.svg`, `frontend/src/components/BrandIdentity.jsx` e
  `frontend/src/components/ui/DesignSystem.jsx`.
- Ainda falta saber onde estão as logos oficiais em dourado e preto (pedir ao
  usuário ou procurar no projeto Unity e no HD F:).

## 5. Próximos passos sugeridos

1. Destravar o emulador (seção 3) e subir banco, API e site.
2. Decidir a branch base (oficina ou `main`).
3. Fazer os itens 2 a 4 da seção 1 e publicar um relatório.
4. Criar uma branch para o redesign dourado e preto (itens 1 e 5).
