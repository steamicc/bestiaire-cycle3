# Le Bestiaire STeaMi

**Observer le vivant, mesurer l'environnement, comparer nos perceptions.**

Un projet scientifique et créatif pour le cycle 3, autour de la carte programmable
[STeaMi](https://steami.cc). Des animaux-sentinelles embarquent une carte et permettent aux élèves
de passer d'une observation du vivant à une mesure, puis à une proposition pour leur école.

👉 **[Voir la présentation du projet](https://steamicc.github.io/bestiaire-cycle3/)**

---

## L'idée

Chaque animal est choisi pour un comportement documenté, lié à une grandeur que la carte sait
mesurer. La STeaMi ne reproduit pas les sens de l'animal : elle apporte un troisième point de vue,
à confronter aux deux autres.

| Le regard du vivant | Le regard humain | Le regard du capteur |
|---|---|---|
| Ce que l'animal perçoit et le comportement qu'il adopte | Ce que les élèves observent et ressentent | Ce que la carte mesure et transforme en données |

Les écarts entre ces trois lectures font naître les questions à explorer en classe.

## Les six sentinelles de départ

| Animal | Comportement | Capteur intégré | Grandeur |
|---|---|---|---|
| L'abeille | Perception particulière des couleurs des fleurs | APDS-9960 (V1a, V1b) | Couleur |
| Le crocodile | Thermorégulation comportementale | BME280 | Température |
| La chouette | Vision adaptée à la faible lumière | APDS-9960 (V1a, V1b) | Éclairement |
| La rainette | Sensibilité à l'humidité du milieu | BME280 | Humidité |
| La chauve-souris | Estimation des distances par écholocation | VL53L1X | Distance |
| Le fennec | Perception de sons faibles | IMP34DT05 | Niveau sonore |

Le martinet (pression), le chat (mouvement) et la tortue caouanne (orientation et lumière)
pourront rejoindre le bestiaire dans un second temps.

Tous ces capteurs sont **intégrés à la carte** : aucun câblage n'est nécessaire.

**Avec une carte V1c**, seule version diffusée aujourd'hui : le BME280 mesure à lui seul la température,
l'humidité et la pression (le WSEN-HIDS et le WSEN-PADS n'équipent que les V1a et V1b). La V1c n'a pas de
capteur de lumière ni de couleur : l'APDS-9960 n'existe que sur les V1a et V1b. Avec une V1c, l'abeille, la
chouette et la mesure de lumière de la tortue caouanne ne sont donc pas réalisables avec les seuls capteurs
de la carte.

Pour les mener avec une V1c, brancher sur l'un de ses connecteurs Qwiic/STEMMA QT (J3 ou J4) un module
APDS-9960 au même format : c'est la même puce que sur les V1a et V1b, donc le même pilote `apds9960`, à la
même adresse (0x39). Il suffit de passer à ce pilote le bus du connecteur, l'I2C3 (SCL : PC0, SDA : PC1), car
les fonctions `Light` et `Color` de la bibliothèque `steami` ne lisent que le bus interne de la carte (I2C1) :

- en MicroPython : `capteur = uAPDS9960(I2C(3))`, après `from machine import I2C` et
  `from apds9960 import uAPDS9960` ;
- en Arduino : `SteamiAPDS9960 capteur(Wire);`, puis `Wire.begin();` avant `capteur.begin();` (sur la STeaMi,
  `Wire` est le bus du connecteur Qwiic).

Le branchement est décrit sur la page
[Connecteur STEMMA/Qwiic](https://wiki.steami.cc/docs/hardware/main-components/connectors/stemma-qwiic) du
wiki STeaMi.

## Trois exemples d'investigation

- **Nos nuits sont-elles vraiment noires ?** — la chouette, la lumière nocturne et notre sommeil.
- **Où et quand l'école est-elle trop bruyante ?** — le fennec, le paysage sonore et la concentration.
- **Où fait-il bon dans la cour quand il fait chaud ?** — le crocodile, les microclimats et le confort d'été.

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `index.html` | La page de présentation, publiée avec GitHub Pages |
| `presentation/generateur/` | Les scripts Python qui produisent la page, ses illustrations et ses schémas |
| `texte/bestiaire-steami-texte-notion.md` | Le texte seul, en Markdown, importable dans Notion |

### Régénérer la page

Les illustrations, les schémas et la mise en page sont générés par des scripts Python, sans
dépendance à installer (Python 3 suffit).

```bash
cd presentation/generateur
python3 site.py        # produit la page (index.html)
python3 export_md.py   # produit l'export Markdown (texte/)
```

La CI régénère les deux fichiers à chaque PR et échoue s'ils diffèrent de ceux du dépôt : après une
modification des scripts, commiter aussi `index.html` et `texte/`. Elle valide aussi le HTML (Nu Html
Checker du W3C) et vérifie les liens internes et les fichiers référencés.

La page est autonome : un seul fichier HTML, avec toutes ses illustrations en SVG.
Seules les polices sont chargées depuis Google Fonts.

## État du projet

Projet **en conception**. Le principe, les sentinelles et la démarche d'investigation sont posés ;
la présentation sert à en discuter avec des enseignant·es et des partenaires.

Restent à valider :

- les dimensions de la carte équipée de sa batterie, et le principe de fixation ;
- la fabrication d'un premier prototype ;
- un programme d'enregistrement et la récupération des données par les élèves ;
- l'autonomie de la carte en enregistrement continu.

## Ancrage dans le programme

Le projet s'appuie sur le programme de sciences et technologie du cycle 3
([BO n° 24 du 11 juin 2026](https://www.education.gouv.fr/bo/2026/Hebdo24-0)), notamment :
relier les êtres vivants aux caractéristiques physiques de leur milieu, réaliser des mesures avec
des capteurs, aborder la variabilité des mesures, concevoir et fabriquer un objet technique,
et le programmer.

## Financement

Le développement de ce projet a été financé dans le cadre du projet I-NOVMICRO #2.

> Opération soutenue par l'État dans le cadre de l'AMI Compétences et Métiers d'Avenir du Programme France 2030, opéré par la Caisse des Dépôts, avec le soutien de la Région Sud.

<p>
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/france-2030.png" alt="France 2030" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/banque-des-territoires-caisse-des-depots.png" alt="Banque des Territoires – Caisse des Dépôts" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/region-sud.png" alt="Région Sud" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/campus-excellence-industrie-du-futur.png" alt="Campus d'excellence Industrie du Futur Sud" height="80">
</p>

## Crédits

Projet porté par le [L.A.B — Laboratoire d'Aix-périmentation et de Bidouille](https://labaixbidouille.fr),
dans le cadre du programme I-NOVMICRO. Carte STeaMi : [steamicc](https://github.com/steamicc).

## Licences

Le dépôt partage deux licences, comme le reste des projets STeaMi :

| Contenu | Licence | Fichier |
|---|---|---|
| Textes, présentation et illustrations : le texte de `index.html` et de `texte/`, les illustrations et schémas générés, `favicon.svg` et `favicon-180.png` | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr), comme le [wiki STeaMi](https://wiki.steami.cc) | [`LICENSE-CC-BY-SA-4.0`](LICENSE-CC-BY-SA-4.0) |
| Code : la structure, les styles et le script de `index.html`, les scripts Python de `presentation/generateur/` | [GPL v3 ou ultérieure](https://www.gnu.org/licenses/gpl-3.0.html) (`GPL-3.0-or-later`), comme les bibliothèques STeaMi | [`LICENSE`](LICENSE) |

Éléments de tiers, qui gardent leur licence :

- les positions des capteurs viennent des fichiers de fabrication du dépôt
  [steami-reference-design](https://github.com/steamicc/steami-reference-design), sous licence BSD 2-Clause ;
  l'origine du contour de la carte (`presentation/generateur/steami_outline.txt`) reste à confirmer ;
- les polices League Spartan et Roboto ne sont pas dans le dépôt : la page les charge depuis Google Fonts,
  sous leurs propres licences.
