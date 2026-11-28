# Le Bestiaire STeaMi

*Observer le vivant, mesurer l’environnement, comparer nos perceptions*

**Et si les comportements des animaux nous aidaient à mieux comprendre nos propres conditions de vie ?**

Le Bestiaire STeaMi est un projet scientifique et créatif dédié à la découverte des cartes programmables au cycle 3. Il prend appui sur les comportements et les adaptations des animaux pour amener les élèves à observer leur environnement, puis à en mesurer certaines caractéristiques avec les capteurs de la carte STeaMi.

Repères : Cycle 3 · Projet interdisciplinaire entre les sciences, les arts et la technologie · Démarche d’investigation et approche scientifique

---

## Le vivant, sentinelle de nos conditions de vie
*Comprendre et mesurer*

Le Bestiaire s’appuie sur une idée centrale : les comportements des animaux rendent visibles certaines caractéristiques de leur milieu. Leur activité, leurs déplacements ou leurs choix d’habitat donnent des indices sur la lumière, l’humidité, la température, le bruit ou les changements météorologiques.

Les élèves partiront de ces indices pour observer leur propre environnement. Ils décriront ce qu’ils perçoivent, formuleront des hypothèses, puis utiliseront les capteurs de la STeaMi pour mesurer les grandeurs concernées. Il ne s’agira pas de faire croire que la carte perçoit le monde comme un animal, mais de confronter trois lectures complémentaires d’une même situation.

Ce que l’animal perçoit, ce à quoi il réagit et le comportement qu’il adopte.

Ce que les élèves observent, ressentent et pensent pouvoir expliquer.

Ce que la STeaMi mesure et transforme en données comparables.

### Trois regards sur un même environnement

- **Le regard du vivant** · Ce que l’animal perçoit, ce à quoi il réagit et le comportement qu’il adopte.
- **Le regard humain** · Ce que les élèves observent, ressentent et pensent pouvoir expliquer.
- **Le regard du capteur** · Ce que la STeaMi mesure et transforme en données comparables.

- La chouette sort à la tombée de la nuit : à quel moment la cour devient-elle aussi sombre qu’elle le recherche ?
- Le crocodile se déplace vers l’ombre quand il a trop chaud : les coins ombragés de la cour sont-ils vraiment plus frais ?
- Le fennec entend les sons les plus faibles : les moments qui nous semblent calmes le sont-ils aussi pour lui ?

---

## Du vivant jusqu’à nous
*Exemples d’investigation*

Les mesures donneront aux élèves de quoi agir : réduire un éclairage inutile, identifier un espace trop bruyant ou proposer davantage d’ombre dans la cour. Le Bestiaire fera ainsi de la mesure un outil pour comprendre l’école, argumenter des choix et imaginer des améliorations concrètes.

### Nos nuits sont-elles vraiment noires ?
*La chouette · Lumière nocturne*

- **Observer le vivant** : La chouette chasse dans de faibles niveaux de lumière et certaines espèces nocturnes évitent les zones fortement éclairées.
- **Mesurer** (Lumière) : Les sentinelles enregistrent la lumière dans la cour et près des bâtiments, du soir au matin.
- **Pour nous** : Comparer nos perceptions aux mesures et réfléchir aux effets de l’éclairage nocturne sur le vivant et le sommeil.

### Où et quand l’école est-elle trop bruyante ?
*Le fennec · Paysage sonore*

- **Observer le vivant** : Les grands pavillons du fennec favorisent la perception de sons faibles.
- **Mesurer** (Niveau sonore) : Les sentinelles relèvent le bruit dans la classe, les couloirs, la cantine et la cour.
- **Pour nous** : Comparer le bruit ressenti aux mesures et discuter de ses effets sur la fatigue, la concentration et le bien-être.

### Où fait-il bon dans la cour quand il fait chaud ?
*Le crocodile · Microclimats*

- **Observer le vivant** : Le crocodile alterne exposition au soleil et recherche d’ombre pour réguler sa température.
- **Mesurer** (Température) : Les sentinelles comparent le bitume, l’herbe, l’ombre et la proximité des murs.
- **Pour nous** : Comparer la chaleur ressentie aux mesures et imaginer des aménagements pour améliorer le confort d’été.

---

## Disciplines mobilisées
*Interdisciplinarité*

- Sciences et technologie · relations entre le vivant et son milieu, capteurs et protocoles
- Mathématiques · mesures, tableaux, graphiques et durées
- Géographie · espace proche, cartographie et rythmes du jour et de la nuit
- Enseignement moral et civique · débattre et argumenter des choix d’aménagement
- Français · recherche documentaire, compte rendu et argumentation
- Arts plastiques · conception visuelle et fabrication des sentinelles

---

## Six animaux pour commencer
*Les sentinelles*

Six animaux composeront la première vague du Bestiaire. Chacun ouvrira une porte d’entrée vers une question d’étude correspondant au programme du cycle 3 : voir dans la pénombre, percevoir un son faible, distinguer des couleurs, rechercher l’humidité, réguler sa température ou estimer une distance.

Pour les enfants, les animaux donneront un visage et une histoire à des grandeurs parfois abstraites. Plutôt que de découvrir une simple liste de capteurs, ils suivront neuf manières de percevoir le monde, choisiront leur sentinelle et chercheront à comprendre ce qu’elle révèle de leur propre environnement. Cette approche favorisera la curiosité, la mémorisation et l’envie d’expérimenter.

Avec une carte V1c La STeaMi V1c, seule version diffusée aujourd’hui, mesure la température, l’humidité et la pression avec un même capteur, le BME280. Elle n’a pas de capteur de lumière ni de couleur : l’APDS-9960 n’équipe que les V1a et V1b. Avec une V1c, l’abeille, la chouette et la mesure de lumière de la tortue caouanne ne sont donc pas réalisables avec les seuls capteurs de la carte, pas plus que l’exemple « Nos nuits sont-elles vraiment noires ? » et la courbe de lumière de l’exemple de la rainette. Pour les mener avec une V1c, brancher sur son connecteur Qwiic/STEMMA QT un module APDS-9960 au même format (la même puce que sur les V1a et V1b) et le lire avec le pilote apds9960 en lui passant le bus de ce connecteur, l’I2C3, par exemple uAPDS9960(I2C(3)) en MicroPython, car les fonctions Light et Color de la bibliothèque steami ne lisent que le bus interne de la carte. Le branchement est décrit sur la page « Connecteur STEMMA/Qwiic » du wiki STeaMi (wiki.steami.cc).

### D’autres animaux pourront rejoindre le bestiaire

### L’abeille (jour)

Elle perçoit l’ultraviolet, le bleu et le vert, mais ne distingue pas le rouge.

- **Capteur** : Couleur APDS-9960 (V1a, V1b)
- **Grandeur** : Composantes rouge, verte et bleue
- **Question** : Peut-on apprendre à la carte à reconnaître les couleurs des fleurs qu’une abeille visiterait ?

### Le crocodile (jour)

Ectotherme, il se chauffe au soleil sur les pierres ; la température du nid détermine le sexe des petits.

- **Capteur** : Température BME280
- **Grandeur** : Température (°C)
- **Question** : Quels sols de la cour gardent la chaleur du soleil la nuit ?

### La chouette (nuit)

Sa vision est adaptée à la très faible lumière : elle chasse au crépuscule et la nuit.

- **Capteur** : Lumière APDS-9960 (V1a, V1b)
- **Grandeur** : Éclairement
- **Question** : À quelle heure la nuit commence-t-elle réellement ?

### La rainette (nuit)

Sa peau perméable doit rester humide ; elle est active par les nuits humides.

- **Capteur** : Humidité BME280
- **Grandeur** : Humidité relative (%)
- **Question** : L’air est-il plus humide la nuit que le jour ?

### La chauve-souris (nuit)

Par écholocation, elle estime une distance à partir du délai de retour de l’écho.

- **Capteur** : Distance (temps de vol) VL53L1X
- **Grandeur** : Distance (mm)
- **Question** : Combien de passages la nuit, comparée au jour ?

### Le fennec (nuit)

Ses très grands pavillons auriculaires captent et concentrent les sons faibles.

- **Capteur** : Microphone IMP34DT05
- **Grandeur** : Niveau sonore relatif
- **Question** : Le chant des oiseaux à l’aube est-il visible dans les mesures ?

### Le martinet (jour)

Il vit presque toujours en vol et contourne les dépressions orageuses.

- **Capteur** : Pression atmosphérique BME280
- **Grandeur** : Pression (hPa)
- **Question** : La pression baisse-t-elle avant un orage ?

### Le chat (crépuscule)

Son oreille interne perçoit la gravité et les rotations : c’est le réflexe de redressement.

- **Capteur** : Accéléromètre et gyroscope ISM330DL
- **Grandeur** : Accélération (m/s²), rotation (°/s)
- **Question** : Comment mesurer une chute ou un mouvement, comme le fait l’oreille interne du chat ?

### La tortue caouanne (nuit)

À la naissance, les jeunes tortues rejoignent la mer de nuit en se dirigeant vers l’horizon le plus lumineux ; adultes, elles s’orientent grâce au champ magnétique terrestre.

- **Capteur** : Magnétomètre et lumière LIS2MDL · APDS-9960 (V1a, V1b)
- **Grandeur** : Direction (°) et éclairement
- **Question** : La nuit, vers où la lumière artificielle attirerait-elle une jeune tortue ?

---

## Observer jour et nuit
*L’observatoire*

Une fois les premières sentinelles réalisées, plusieurs dispositifs pourront être répartis dans l’établissement ou installés sous des abris adaptés. Ils formeront un petit observatoire de la lumière, de la température, de l’humidité et du bruit.

Les élèves passeront alors d’une mesure ponctuelle à une comparaison dans le temps et dans l’espace. Ils superposeront les courbes, compareront les lieux et rechercheront des régularités sur une journée, plusieurs nuits ou différentes saisons.

Ils découvriront qu’une donnée n’a de sens que si son contexte est connu :

Que les sentinelles soient utilisées seules ou en réseau, chaque investigation suivra la même progression, de l’observation du vivant jusqu’à une proposition pour l’école :

Contexte à noter : Emplacement de la carte, Heure de la mesure, Exposition au soleil, Présence d’un mur, Météo, Activité humaine, Événement particulier.

1. **Observer et se documenter** (Observer) — sur un animal, son milieu et son comportement.
2. **Décrire ses perceptions** (Observer) — et repérer ce qui semble varier dans l’environnement.
3. **Formuler une question et une hypothèse** (Questionner) — reliant le comportement à une grandeur mesurable.
4. **Choisir et programmer un capteur** (Mesurer) — en précisant ce qu’il mesure réellement.
5. **Concevoir un protocole** (Mesurer) — lieux, durée, fréquence, témoin et répétitions.
6. **Mesurer et représenter les données** (Mesurer) — sous forme de tableaux et de graphiques.
7. **Comparer** (Comparer) — le comportement documenté, les perceptions des élèves et les résultats.
8. **Conclure et proposer une action** (Interpréter) — pour l’école ou son environnement proche.

---

## L’exemple de la rainette
*La démarche en pratique*

Appliquée à la rainette, la progression commune prend cette forme :

**Pourquoi la rainette est-elle active la nuit ?**

- **Hypothèse** : L’air est plus humide la nuit, ce qui limite le dessèchement de sa peau.
- **Protocole** : Une sentinelle rainette et une sentinelle chouette au même endroit, une mesure toutes les 5 minutes pendant 48 heures ; une seconde rainette placée ailleurs comme témoin.
- **Préalable** : Les sentinelles posées côte à côte pendant une heure, pour comparer leurs mesures avant de les disperser.
- **Analyse** : La courbe de lumière délimite le jour et la nuit sur la courbe d’humidité ; on compare avec le témoin.

*Allure attendue si l’hypothèse est juste, sans valeurs : ce sont les mesures qui trancheront.*

---

## Mesurer, enregistrer, comparer
*L’ExAO au cycle 3*

Le Bestiaire introduit l’expérimentation avec des capteurs à partir d’actions concrètes. Les élèves ne se contentent pas d’observer : ils utilisent la STeaMi pour mesurer une grandeur, conserver les résultats et mettre leurs hypothèses à l’épreuve.

La carte relève automatiquement la lumière, la température, l’humidité, le niveau sonore ou le mouvement. Elle produit des séries de données que la classe organise dans des tableaux et représente sous forme de graphiques.

Pour l’enseignant·e Cette démarche relève de l’ExAO, l’expérimentation assistée par ordinateur. Le Bestiaire en propose une première approche adaptée au cycle 3, à partir d’activités proches du quotidien des élèves.

### Au fil du projet, les élèves apprennent à…

**Préparer la mesure** : identifier ce qui peut réellement être mesuré, choisir une fréquence et une durée d’acquisition, programmer une boucle de mesure
**Mesurer et enregistrer** : enregistrer des données horodatées, comparer plusieurs cartes, utiliser un témoin et répéter une expérience
**Interpréter** : reconnaître la variabilité des mesures, lire une série temporelle, distinguer une observation, un résultat et une interprétation, expliquer les limites d’un capteur

Pour l’enseignant·e Cette démarche relève de l’ExAO, l’expérimentation assistée par ordinateur. Le Bestiaire en propose une première approche adaptée au cycle 3, à partir d’activités proches du quotidien des élèves.

---

## Ancrage dans le programme
*Programme de cycle 3*

Le bestiaire s’appuie sur le programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026).

### CM1

### CM2

### 6e

---

## Donner vie à sa sentinelle
*Créativité et arts plastiques*

Chaque sentinelle est aussi une création. Les élèves imaginent le caractère de leur animal, en dessinent la silhouette et les motifs, et lui donnent des réactions : une expression, un mouvement, un son, une couleur. Le projet mobilise les arts plastiques autant que la technologie et la programmation.

- **Un visage expressif** : L’écran rond affiche des yeux et des expressions, que les élèves dessinent pixel par pixel et font changer selon la mesure.
- **Des mouvements** : Un petit servomoteur fait battre des ailes, dresser des oreilles ou tourner une tête lorsque la sentinelle détecte quelque chose.
- **Des sons et des lumières** : Le buzzer et la LED de la carte donnent une voix et une couleur à l’animal : un cri, un signal, une couleur qui change.
- **Motifs et matières** : Plumes, écailles, pelage : dessinés, peints, gravés ou collés, dans les matériaux choisis par la classe.

---

## Concevoir et fabriquer sa sentinelle
*Fabrication*

La sentinelle est un objet technique que les élèves conçoivent et fabriquent, en réponse directe au programme de cycle 3 . En CM1, ils en identifient les sous-ensembles et en décrivent le fonctionnement par un croquis légendé. En CM2, ils mènent la démarche de conception d’une maquette : rechercher des idées de solutions à l’aide de croquis, associer une contrainte à un choix de matériau, organiser le travail et fabriquer. Deux niveaux sont possibles : un assemblage simple réalisé en classe, dans le matériau de son choix, ou une fabrication menée avec un fablab partenaire, qui ajoute une étape de conception.

Des pièces simples (carton, bois, matériaux de récupération…), tracées, découpées et assemblées par les élèves. La carte se loge dans le dos de l’animal, sans colle.

Les élèves dessinent la silhouette et les motifs de leur animal ; le fablab les découpe, par exemple au laser. Les élèves comparent ensuite les solutions obtenues.

### En classe

Des pièces simples (carton, bois, matériaux de récupération…), tracées, découpées et assemblées par les élèves. La carte se loge dans le dos de l’animal, sans colle.

### Avec un fablab

Les élèves dessinent la silhouette et les motifs de leur animal ; le fablab les découpe, par exemple au laser. Les élèves comparent ensuite les solutions obtenues.

**Schéma d’assemblage**

1. **Dos** : découpé à la silhouette de l’animal.
2. **Ouverture** : la batterie, au dos de la carte, la traverse.
3. **Carte STeaMi** : posée sur le dos, écran vers l’avant.
4. **Chevilles** : relient le dos et la façade.
5. **Fenêtre capteur** : laisse passer la lumière jusqu’au capteur.
6. **Façade** : maintient la carte ; l’écran apparaît dans la fenêtre ronde.
7. **Pied à encoche** : tient la sentinelle debout.

Vue éclatée de la sentinelle chouette. La batterie, au dos de la carte, traverse l’ouverture du dos : la carte reste à plat et la façade la maintient.
