import { createHash } from "node:crypto";
import { readdir, readFile, writeFile } from "node:fs/promises";
import { join, relative, resolve, sep } from "node:path";
import type { Plugin, ResolvedConfig } from "vite";

// All paths in the worker are relative to its scope, so the build can live in a subdirectory.
export function offline(): Plugin {
  let config: ResolvedConfig;

  return {
    name: "atlas-offline",
    apply: "build",
    configResolved(resolved) {
      config = resolved;
    },
    transformIndexHtml() {
      const base = config.base;
      return [
        {
          tag: "link",
          attrs: { rel: "manifest", href: `${base}manifest.webmanifest` },
          injectTo: "head",
        },
        {
          tag: "script",
          children: `if ('serviceWorker' in navigator) {
  addEventListener('load', () => {
    navigator.serviceWorker.register(new URL(${JSON.stringify(`${base}service-worker.js`)}, document.baseURI)).catch(() => {});
  });
}`,
          injectTo: "body",
        },
      ];
    },
    async writeBundle(outputOptions) {
      const outputDir = resolve(
        config.root,
        outputOptions.dir ?? config.build.outDir,
      );
      const files: string[] = [];

      async function collect(dir: string): Promise<void> {
        for (const entry of await readdir(dir, { withFileTypes: true })) {
          const path = join(dir, entry.name);
          if (entry.isDirectory()) await collect(path);
          else if (
            entry.isFile() &&
            relative(outputDir, path) !== "service-worker.js"
          ) {
            files.push(relative(outputDir, path).split(sep).join("/"));
          }
        }
      }

      await collect(outputDir);
      files.sort();
      const hash = createHash("sha256");
      for (const file of files) {
        hash
          .update(file)
          .update("\0")
          .update(await readFile(join(outputDir, file)));
      }
      const revision = hash.digest("hex").slice(0, 16);
      const urls = files.map((file) =>
        file.split("/").map(encodeURIComponent).join("/"),
      );
      const worker = `const PREFIX = 'atlas-' + encodeURIComponent(self.registration.scope) + '-';
const CACHE = PREFIX + '${revision}';
const URLS = ${JSON.stringify(urls)}.map(path => new URL(path, self.registration.scope).href);
const INDEX = new URL('index.html', self.registration.scope).href;

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(URLS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(names => Promise.all(
    names.filter(name => name.startsWith(PREFIX) && name !== CACHE).map(name => caches.delete(name))
  )).then(() => self.clients.claim()));
});

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET' || new URL(request.url).origin !== self.location.origin) return;
  event.respondWith(caches.open(CACHE).then(async cache => {
    const hit = URLS.includes(request.url) && await cache.match(request, {ignoreVary:true});
    if (hit) return hit;
    if (request.mode === 'navigate') {
      const index = await cache.match(INDEX);
      if (index) return index;
    }
    return fetch(request);
  }));
});
`;
      await writeFile(join(outputDir, "service-worker.js"), worker);
    },
  };
}
