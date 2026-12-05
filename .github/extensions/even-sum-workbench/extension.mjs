import http from "node:http";
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createCanvas, joinSession } from "@github/copilot-sdk/extension";
import declaration from "./extension.json" with { type: "json" };

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const servers = new Map();

function calculateEvenSum() {
  const evenNumbers = Array.from({ length: 10 }, (_, index) => index + 1)
    .filter((number) => number % 2 === 0);

  return {
    numbers: evenNumbers,
    total: evenNumbers.reduce((sum, number) => sum + number, 0),
  };
}

async function openCanvas({ instanceId }) {
  const existing = servers.get(instanceId);
  if (existing) {
    return existing.url;
  }

  const server = http.createServer(async (request, response) => {
    const url = new URL(request.url ?? "/", "http://127.0.0.1");

    if (url.pathname === "/api/result") {
      response.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
      response.end(JSON.stringify(calculateEvenSum()));
      return;
    }

    if (url.pathname === "/") {
      try {
        const html = await fs.readFile(path.join(__dirname, "index.html"), "utf8");
        response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
        response.end(html);
      } catch {
        response.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
        response.end("Canvas page could not be loaded.");
      }
      return;
    }

    response.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    response.end("Not found");
  });

  await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", resolve);
  });

  const address = server.address();
  if (!address || typeof address === "string") {
    server.close();
    throw new Error("Canvas server could not start.");
  }

  const url = `http://127.0.0.1:${address.port}/`;
  servers.set(instanceId, { server, url });
  return url;
}

async function closeCanvas({ instanceId }) {
  const live = servers.get(instanceId);
  if (!live) {
    return;
  }

  servers.delete(instanceId);
  await new Promise((resolve) => live.server.close(resolve));
}

const actionHandlers = {
  recalculate: async () => calculateEvenSum(),
};

await joinSession({
  canvases: declaration.canvases.map((canvas) => createCanvas({
    ...canvas,
    actions: canvas.actions?.map((action) => ({
      ...action,
      handler: actionHandlers[action.name],
    })),
    open: openCanvas,
    onClose: closeCanvas,
  })),
});
