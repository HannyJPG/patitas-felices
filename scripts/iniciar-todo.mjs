/**
 * iniciar-todo.mjs arranca los dos 
 * Orquestador de arranque local: levanta FastAPI (uvicorn :8000) y, si existe Astro en node_modules,
 * lanza en paralelo el servidor de desarrollo (:4321). Sin Astro local, FastAPI sirve dist/ unificado.
 */

import { execSync, spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { join } from "node:path";

function verificarSqlServerWindows() {
    if (process.platform !== "win32") return true;
    try {
        const salida = execSync("sc query MSSQLSERVER", { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
        if (/RUNNING/i.test(salida)) {
            return true;
        }
        console.log("-> Servicio MSSQLSERVER detenido. Intentando iniciarlo...");
        execSync("net start MSSQLSERVER", { stdio: "inherit" });
        return true;
    } catch {
        console.error("\n[ERROR] El servicio de Microsoft SQL Server (MSSQLSERVER) está detenido.");
        console.error("        Sin SQL Server activo, el backend FastAPI (puerto 8000) no puede arrancar.");
        console.error("        Solución rápida:");
        console.error("        1) Haz clic derecho en 'iniciar-todo.bat' -> 'Ejecutar como administrador', O");
        console.error("        2) Abre 'services.msc', busca 'SQL Server (MSSQLSERVER)' e inícialo (puedes ponerlo en Automático).\n");
        return false;
    }
}

if (!verificarSqlServerWindows()) {
    process.exit(1);
}

const distIndex = join(process.cwd(), "dist", "index.html");
if (!existsSync(distIndex)) {
    console.log("-> No se encontró dist/index.html. Compilando frontend Astro (npm run build)...");
    execSync("npm.cmd run build", { stdio: "inherit" });
}

console.log("=========================================================================");
console.log("  CLÍNICA VETERINARIA PATITAS FELICES - MICROSOFT SQL SERVER");
console.log("=========================================================================");
console.log("  1. Portal Principal y Vistas       : http://127.0.0.1:8000/");
console.log("  2. Inicio de Sesión / Perfil       : http://127.0.0.1:8000/perfil");
console.log("  3. Espacio del Veterinario         : http://127.0.0.1:8000/doctor");
console.log("  4. App Administrativa (CRM)        : http://127.0.0.1:8000/admin-app");
console.log("  5. Visor en Vivo de las 16 Tablas  : http://127.0.0.1:8000/visor-bd");
console.log("  6. Documentación API (Swagger)     : http://127.0.0.1:8000/docs");
console.log("  7. Túnel público (en otra consola) : npx localtunnel --port 8000");
console.log("=========================================================================\n");

const backend = spawn(
    "python",
    ["-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8000", "--reload"],
    { stdio: "inherit", shell: true }
);

let frontend = null;
const tieneAstroLocal = existsSync(join(process.cwd(), "node_modules", ".bin", "astro")) ||
                       existsSync(join(process.cwd(), "node_modules", ".bin", "astro.cmd"));

if (tieneAstroLocal) {
    console.log("-> Se detectó entorno Astro local. Iniciando servidor Astro en http://127.0.0.1:4321/...");
    frontend = spawn(
        "npm.cmd",
        ["run", "dev"],
        { stdio: "inherit", shell: true }
    );
} else {
    console.log("-> El sistema se ejecuta de forma unificada desde FastAPI (puerto 8000), sirviendo el Frontend compilado y la API con SQL Server.");
}

function detenerProcesos() {
    backend.kill();
    if (frontend) {
        frontend.kill();
    }
    process.exit(0);
}

process.on("SIGINT", detenerProcesos);
process.on("SIGTERM", detenerProcesos);
