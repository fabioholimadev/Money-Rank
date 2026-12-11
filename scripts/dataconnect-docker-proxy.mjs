import net from 'node:net';

// O emulador do SQL Connect só escuta 127.0.0.1 dentro do contêiner. Este
// proxy expõe a API do SQL Connect (9400 → 9399) e o PostgreSQL do PGlite
// (5433 → 5432, usado pela API Django) para os outros contêineres.
const PUBLIC_HOST = '0.0.0.0';
const EMULATOR_HOST = '127.0.0.1';
const ROUTES = [
  { name: 'SQL Connect', publicPort: 9400, emulatorPort: 9399 },
  { name: 'PostgreSQL', publicPort: 5433, emulatorPort: 5432 },
];

function createProxy({ name, publicPort, emulatorPort }) {
  const server = net.createServer((clientSocket) => {
    const emulatorSocket = net.createConnection({ host: EMULATOR_HOST, port: emulatorPort });

    emulatorSocket.once('connect', () => {
      clientSocket.pipe(emulatorSocket);
      emulatorSocket.pipe(clientSocket);
    });

    emulatorSocket.on('error', (error) => {
      if (error.code !== 'ECONNREFUSED') {
        console.error(`[proxy] Falha na conexão com o ${name}:`, error.message);
      }
      clientSocket.destroy();
    });

    clientSocket.on('error', () => emulatorSocket.destroy());
    clientSocket.on('close', () => emulatorSocket.destroy());
  });

  server.listen(publicPort, PUBLIC_HOST, () => {
    console.log(
      `[proxy] ${name} exposto em ${PUBLIC_HOST}:${publicPort} ` +
        `e encaminhado para ${EMULATOR_HOST}:${emulatorPort}.`,
    );
  });
  return server;
}

const servers = ROUTES.map(createProxy);

function shutdown() {
  let pending = servers.length;
  for (const server of servers) server.close(() => { pending -= 1; if (!pending) process.exit(0); });
}

process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
