---
name: police-fun-creator
description: Crée une version personnalisée d'une police (Sour Gummy par défaut, ou la police choisie par la personne en fichier .ttf ou .otf) avec des lettres qui penchent alternativement à gauche et à droite, qui montent ou descendent un peu, et un espace réglable. À utiliser dès que la personne parle de faire sa propre typo, de modifier une police, d'incliner ou de faire tourner les lettres, de lettres qui « décrochent » ou « sautent », de réglages d'inclinaison, de hauteur ou d'espace entre lettres, ou demande l'éditeur de typo. Déclenche aussi pour « Sour Gummy Funny » ou une police « funny » de ce genre, même si la personne ne dit pas le mot « skill ».
---

# Créer sa propre typo (Sour Gummy Funny)

Cette skill fait trois choses, dans cet ordre :
1. la personne choisit sa police de départ ;
2. elle règle le rendu dans l'éditeur, en direct ;
3. quand les réglages sont validés, **c'est toi (Claude) qui fabriques la police** avec le script.

Parle simplement, en français, et une étape à la fois. La personne ne doit pas avoir à toucher au code.

## Réglages et sens (fixes)

- **Inclinaison** : une lettre sur deux penche d'un côté, l'autre de l'autre, selon sa place dans l'alphabet. Valeur validée pour Sour Gummy : **8**.
- **Hauteur** : B et K montent ; F M N P Q R S V W X Y descendent ; les autres restent en place. Valeur validée : **2,5** (en % de la taille).
- **Espace** : entre toutes les lettres. Valeur validée : **1** (en % de la taille).
- **Accents** : une lettre accentuée (É, ç, è…) suit sa lettre de base (É suit E, ç suit C).
- **Chiffres** : ils ne bougent pas, ni dans l'éditeur ni dans la police.

Les curseurs acceptent des valeurs négatives, qui inversent le sens. Seule l'amplitude se règle : les sens ne changent pas.

## Étape 0 : préparer l'environnement (une seule fois par ordinateur)

1. Vérifier si la bibliothèque est déjà là : `~/sour-gummy-outils/venv/bin/python -c "import fontTools"`. Si ça marche, passer à l'étape 1.
2. Si ça ne marche pas, **expliquer à la personne ce qui va être installé** : une bibliothèque (fonttools) dans un dossier `~/sour-gummy-outils`, rien dans le reste de son ordinateur. **Attendre son accord.**
3. Après son accord, lancer `bash ~/.claude/skills/police-fun-creator/scripts/preparer.sh`. Le script crée l'environnement isolé et y installe fonttools.
4. Vérifier que la commande de l'étape 1 marche, puis fabriquer la police avec `~/sour-gummy-outils/venv/bin/python` (et non le `python3` général).

Pour retirer l'installation plus tard, il suffit de supprimer le dossier `~/sour-gummy-outils`.

## Étape 1 : choisir la police de départ

Demande à la personne si elle veut partir de **Sour Gummy** (gratuite, licence OFL : modification et partage permis) ou de **sa propre police**.

Si c'est sa propre police, elle doit me donner le fichier `.ttf` ou `.otf`. Avant d'aller plus loin, vérifie la licence avec elle.

**Règle de licence, sans exception :** la police de départ n'est fabriquée que si sa licence autorise **explicitement la modification ET le partage** de la police modifiée (par exemple la SIL OFL, ou une licence libre équivalente). Si la licence est absente, inconnue, ou interdit la modification ou le partage (c'est le cas de beaucoup de polices payantes), arrête-toi, explique-le-lui, et ne fabrique rien. Ne retiens la police que si elle a montré la licence et l'a validée.

## Étape 2 : régler dans l'éditeur

Dis-lui d'ouvrir `assets/editeur.html` (dans le dossier de cette skill) dans son navigateur. Elle peut :
- choisir sa police avec le bouton « Police » (son fichier reste dans la page, rien n'est enregistré) ;
- taper son propre texte dans la ligne « Phrase » ;
- bouger les trois curseurs et noter les valeurs qui lui plaisent.

Attends qu'elle te dise « ces réglages-là » avant de continuer.

## Étape 3 : fabriquer la police (c'est toi qui le fais)

Demande-lui le nom de la nouvelle police. Le nom ne doit pas être le nom d'origine seul : ajoute un mot (par exemple « Sour Gummy Funny »). Si la personne n'a pas de nom, le script prend par défaut le nom de la police d'origine suivi de « Funny » (Chewy devient « Chewy Funny »). Puis lance le script :

```bash
python3 ~/.claude/skills/police-fun-creator/scripts/build_font.py --tilt 8 --height 2.5 --spacing 1 --name "Sour Gummy Funny" --out ~/Desktop/typo
```

Remplace les valeurs par celles qu'elle a choisies. Pour sa propre police, ajoute `--font chemin/vers/sa-police.otf`.

Si le script dit qu'il manque `fonttools`, demande-lui la permission avant d'installer quoi que ce soit, puis lance la commande d'installation que le script affiche.

## Étape 4 : installer et vérifier

- Dis-lui de double-cliquer sur le fichier `.ttf` ou `.otf`, puis de cliquer sur « Installer » dans Police (Font Book). Si une version du même nom est déjà installée, la retirer d'abord.
- Qu'elle tape une phrase dans une application pour vérifier.

## Métadonnées (noms et auteurs dans la police)

- Le script écrit le nom de la nouvelle police (nom de la police d'origine suivi de « Funny » par défaut) dans toutes les langues, pour que Font Book et Framer l'affichent bien.
- Les auteurs d'origine sont lus dans la police de départ, puis suivis de la mention : « modifiée avec un outil conçu par Estelle Specque, généré par Claude ». Exemple : « Stefie Justprince, modifiée avec un outil conçu par Estelle Specque, généré par Claude ». Ne jamais écrire « créée par » : la police n'est pas une création de Estelle.
- La licence OFL et le fichier `OFL.txt` restent dans la police : ne jamais les retirer.

## Licence (à rappeler une fois)

Sour Gummy est sous licence SIL OFL 1.1 : on peut la modifier, l'utiliser (même commercialement) et la partager. On ne peut pas la vendre seule, ni la donner sous une autre licence. Il faut garder le fichier `OFL.txt` à côté de la police partagée. Les visuels faits avec la police (posts, reels, etc.) ne sont pas soumis à cette licence.

## Limites

- Les lettres qui montent et descendent sont celles de la liste ci-dessus, validées pour cet alphabet. Pour une autre police, les lettres restent les mêmes ; si la personne veut d'autres lettres, il faut modifier les listes `MONTEE` et `DESCENTE` dans `scripts/build_font.py`, et le lui dire d'abord.
- Le script ne gère pas encore l'envoi de la police vers un site ou un éditeur en ligne.
