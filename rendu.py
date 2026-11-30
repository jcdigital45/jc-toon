#!/usr/bin/env python3
"""JC Toon — rendu des images en Python (même résultat que rendu.mjs, sans Node).
   python3 rendu.py <histoire> <dossier> "0-299"        toutes les images d'une plage
   python3 rendu.py <histoire> <dossier> "10,80,150"    quelques images fixes
   python3 rendu.py --page planche.html <sortie.png>    capture d'une page de test (planche des personnages)
Variables : LARG=1080 (largeur ; hauteur = 16/9), RESUME=1 (saute les images déjà rendues).
Prérequis : pip install playwright  puis  python3 -m playwright install chromium  (si aucun Chromium n'est déjà installé)."""
import sys, os, base64, time, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(ICI, "web")


class Calme(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".mjs": "text/javascript"}
    def log_message(self, *a): pass


def serveur():
    s = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Calme, directory=WEB))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def navigateur(p):
    args = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
    try:
        return p.chromium.launch(args=args)
    except Exception:
        return p.chromium.launch(args=args, channel="chromium")


def main():
    a = sys.argv[1:]
    s = serveur(); port = s.server_address[1]
    with sync_playwright() as p:
        nav = navigateur(p); page = nav.new_page(viewport={"width": 400, "height": 400})
        page.on("pageerror", lambda e: print("[erreur]", e))
        if a[0] == "--page":
            page.goto(f"http://127.0.0.1:{port}/{a[1]}")
            page.wait_for_function("window.done === true", timeout=120000)
            url = page.evaluate("document.querySelector('canvas').toDataURL('image/png')")
            open(a[2], "wb").write(base64.b64decode(url.split(",")[1])); print("écrit", a[2]); return
        histoire, dossier, plage = a
        larg = int(os.environ.get("LARG", "1080"))
        if "-" in plage and "," not in plage:
            d, f = map(int, plage.split("-")); images = list(range(d, f + 1))
        else:
            images = [int(x) for x in plage.split(",")]
        os.makedirs(dossier, exist_ok=True)
        page.goto(f"http://127.0.0.1:{port}/index.html?histoire={histoire}&l={larg}")
        page.wait_for_function("window.pret || window.erreur", timeout=300000)
        err = page.evaluate("window.erreur")
        if err: sys.exit("échec du chargement : " + str(err))
        t0 = time.time(); n = 0
        for f in images:
            fichier = os.path.join(dossier, f"f{f:04d}.jpg")
            if os.environ.get("RESUME") and os.path.exists(fichier): continue
            url = page.evaluate("(f) => window.rendreImage(f)", f)
            open(fichier, "wb").write(base64.b64decode(url.split(",")[1])); n += 1
            if n == 1 or n % 10 == 0: print(f"image {f} ({n}/{len(images)}) — {(time.time() - t0) / n:.1f} s/image", flush=True)
        print(f"terminé : {n} images en {time.time() - t0:.0f} s")
        nav.close()
    s.shutdown()


if __name__ == "__main__":
    main()
