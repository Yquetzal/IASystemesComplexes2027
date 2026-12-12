# IA et systèmes complexes — Lyon, 15 juin 2027

[English guide](README.en.md)

Contenus Markdown du mini-site de la journée. Le programme est provisoire.

| Fichier | Contenu |
| --- | --- |
| [introduction.md](content/introduction.md) | Présentation de la journée |
| [modalites.md](content/modalites.md) | Modalités de participation |
| [pratique.md](content/pratique.md) | Date, lieu et informations pratiques |
| [organisateurs.md](content/organisateurs.md) | Noms des organisateurs |
| [scientia.md](content/sessions/scientia.md) | Session ScientIA |
| [cognition.md](content/sessions/cognition.md) | IA et raisonnement |
| [collectif.md](content/sessions/collectif.md) | Comportements sociaux et collectifs |
| [collectif-suite.md](content/sessions/collectif-suite.md) | Suite de la session de l’après-midi |

Les textes peuvent être modifiés directement sur GitHub avec le bouton d’édition de chaque fichier.

Le site lit les fichiers Markdown directement dans ce dépôt : les modifications apparaissent après rechargement de la page, sous réserve du cache de GitHub. Aucun transfert FTP n’est nécessaire pour modifier ces textes. Une copie locale est conservée dans le site et sert de secours si GitHub est indisponible. Ce dépôt ne déclenche aucun déploiement automatique. Les horaires et les paramètres du site restent dans `event.json`, dans le projet local ; les articles présentés sont lus dans Grist.

Site : https://www.sci-web.net/ia-complexite/

## Traductions anglaises

Les huit textes anglais sont dans [content/en](content/en/), avec les mêmes noms et sous-dossiers que les originaux. Les traductions sont manuelles. Pour une modification de fond, modifier les deux fichiers ensemble. Les titres des sessions et les libellés anglais sont dans [event.json](content/en/event.json).

Dans les informations pratiques anglaises, garder les marqueurs `{{date}}`, `{{hours}}`, `{{city}}` et `{{venue}}`. Le site bilingue les remplit à partir des données de la journée. Le marqueur `{{organisers}}` reprend les noms du fichier français. Les liens relatifs entre pages conservent la langue choisie.

Pour repérer les textes français modifiés depuis leur traduction, lancer `python3 check_translations.py` dans une copie à jour du dépôt. Le contrôle compare les versions Git et ne juge pas la qualité de la traduction.
