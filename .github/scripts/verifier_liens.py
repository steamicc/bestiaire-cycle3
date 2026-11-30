#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Vérifie les liens internes de index.html et les fichiers locaux référencés.

- chaque ancre (href="#…", url(#…)) vise un id présent dans la page ;
- chaque fichier local (href, src) de la page et chaque lien relatif de README.md existe.

Sans dépendance : python3 .github/scripts/verifier_liens.py
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

RACINE = Path(__file__).resolve().parents[2]
PAGE = RACINE / "index.html"
README = RACINE / "README.md"


class Collecteur(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.refs = []  # (ligne, valeur)

    def handle_starttag(self, tag, attrs):
        ligne = self.getpos()[0]
        for nom, valeur in attrs:
            if valeur is None:
                continue
            if nom == "id":
                self.ids.append(valeur)
            elif nom in ("href", "src", "xlink:href", "poster", "action"):
                self.refs.append((ligne, valeur))

    handle_startendtag = handle_starttag


def est_externe(valeur):
    return bool(urlsplit(valeur).scheme) or valeur.startswith("//")


def verifier_fichier(source, ligne, valeur, base, erreurs):
    chemin = unquote(urlsplit(valeur).path)
    if not chemin:
        return
    cible = (base / chemin).resolve()
    if RACINE not in cible.parents and cible != RACINE:
        erreurs.append(f"{source}:{ligne}: {valeur} sort du dépôt")
    elif not cible.exists():
        erreurs.append(f"{source}:{ligne}: fichier introuvable : {valeur}")


def main():
    erreurs = []
    texte = PAGE.read_text(encoding="utf-8")
    page = Collecteur()
    page.feed(texte)
    ids = set(page.ids)
    # url(#…) des attributs (clip-path, fill…) et des styles.
    refs = page.refs + [
        (texte.count("\n", 0, m.start()) + 1, "#" + m.group(1))
        for m in re.finditer(r"url\(#([^)]+)\)", texte)
    ]
    for ligne, valeur in refs:
        if est_externe(valeur):
            continue
        if valeur.startswith("#"):
            if valeur != "#" and valeur[1:] not in ids:
                erreurs.append(f"index.html:{ligne}: ancre sans cible : {valeur}")
        else:
            verifier_fichier("index.html", ligne, valeur, RACINE, erreurs)

    for num, ligne in enumerate(README.read_text(encoding="utf-8").splitlines(), 1):
        for valeur in re.findall(r"\]\(([^)\s]+)\)", ligne):
            if not est_externe(valeur) and not valeur.startswith("#"):
                verifier_fichier("README.md", num, valeur, RACINE, erreurs)

    for erreur in erreurs:
        print(erreur)
    if erreurs:
        print(f"{len(erreurs)} lien(s) cassé(s)")
        return 1
    print(f"Liens vérifiés : {len(refs)} références, {len(ids)} id")
    return 0


if __name__ == "__main__":
    sys.exit(main())
