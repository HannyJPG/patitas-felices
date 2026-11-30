/**
 * sw.js
 * Service Worker PWA: precarga rutas estáticas en caché (network-first con respaldo offline)
Esto sirve para que la web funcione como instalable y gestiona el cache de los usuarios 
 * y excluye explícitamente las peticiones /api/ para no servir datos clínicos o de sesión obsoletos.
 */

const CACHE_NAME = "patitas-felices-pwa-v5";
const RECURSOS_BASE = ["/", "/login", "/tienda", "/perfil", "/doctor", "/admin", "/admin-app", "/visor-bd", "/img/logotipoveterinaria.jpg"];

self.addEventListener("install", evento => {
    evento.waitUntil(
        caches.open(CACHE_NAME).then(cache => cache.addAll(RECURSOS_BASE)).catch(() => {})
    );
    self.skipWaiting();
});

self.addEventListener("activate", evento => {
    evento.waitUntil(
        caches.keys().then(claves =>
            Promise.all(claves.filter(c => c !== CACHE_NAME).map(c => caches.delete(c)))
        )
    );
    self.clients.claim();
});

self.addEventListener("fetch", evento => {
    if (evento.request.method !== "GET" || evento.request.url.includes("/api/")) return;
    evento.respondWith(
        fetch(evento.request).catch(() => caches.match(evento.request))
    );
});
