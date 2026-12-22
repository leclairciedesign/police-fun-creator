---
name: police-fun-creator
description: Crée une version personnalisée d'une police (Sour Gummy par défaut, ou la police choisie par la personne en fichier .ttf ou .otf) avec des lettres qui penchent alternativement à gauche et à droite, qui montent ou descendent un peu, et un espace réglable. À utiliser dès que la personne parle de faire sa propre typo, de modifier une police, d'incliner ou de faire tourner les lettres, de lettres qui « décrochent » ou « sautent », de réglages d'inclinaison, de hauteur ou d'espace entre lettres, ou demande l'éditeur de typo. Déclenche aussi pour « Sour Gummy Funny » ou une police « funny » de ce genre, même si la personne ne dit pas le mot « skill ».
---

# Créer sa propre typo (Sour Gummy Funny)

La personne règle sa police dans une page qui s'ouvre dans son navigateur, colle ses réglages dans la conversation, et **c'est toi (Claude) qui fabriques la police** avec le script.

Parle simplement, en français, et une étape à la fois. La personne ne doit pas avoir à toucher au code.

## Au démarrage : ouvrir l'éditeur et donner le mode opératoire

À faire juste après l'installation de la skill, et à chaque fois que la personne la lance sans avoir déjà collé ses réglages. Ne pose aucune question avant.

1. Ouvre l'éditeur toi-même : `open ~/.claude/skills/police-fun-creator/assets/editeur.html`. Si ça ne marche pas, donne-lui le chemin du fichier à ouvrir dans son navigateur.
2. Affiche ce mode opératoire tel quel :

> **La page « Police Fun Creator » vient de s'ouvrir dans ton navigateur. À toi de jouer :**
>
> 1. **Insère ta police** : clique sur le bouton à côté de « Choisis ta police » et prends ton fichier `.ttf` ou `.otf`. Tu n'en as pas ? Passe cette étape, on partira de Sour Gummy, qui est gratuite.
> 2. **Fais tes réglages** : bouge les curseurs Inclinaison, Hauteur et Espace. Le résultat s'affiche en direct, et tu peux taper ton propre texte.
> 3. **Donne un nom** à ta nouvelle police, en bas de la page.
> 4. **Clique sur « Copier les réglages ».**
> 5. **Reviens ici et colle-les** dans la conversation. Si tu as choisi ta propre police, **dépose aussi son fichier** ici : la page ne me l'envoie pas.
>
> Ensuite, je fabrique ta police et je te dis comment l'installer.
>
> Si c'est ta propre police, vérifie que sa licence autorise à la modifier et à la partager. Je te demanderai de me la montrer.

3. Attends qu'elle colle ses réglages. Ils ressemblent à : « Fabrique ma police « Chewy Funny » : inclinaison 8, hauteur 2.5, espace 1. Police de départ : Chewy-Regular.ttf. »

## Réglages et sens (fixes)

- **Inclinaison** : une lettre sur deux penche d'un côté, l'autre de l'autre, selon sa place dans l'alphabet. Valeur validée pour Sour Gummy : **8**.
- **Hauteur** : B et K montent ; F M N P Q R S V W X Y descendent ; les autres restent en place. Valeur validée : **2,5** (en % de la taille).
- **Espace** : entre toutes les lettres. Valeur validée : **1** (en % de la taille).
- **Accents** : une lettre accentuée (É, ç, è…) suit sa lettre de base (É suit E, ç suit C).
- **Chiffres** : ils ne bougent pas, ni dans l'éditeur ni dans la police.

Les curseurs acceptent des valeurs négatives, qui inversent le sens. Seule l'amplitude se règle : les sens ne changent pas.

## Étape 1 : vérifier la police de départ

Lis « Police de départ » dans les réglages collés.

- **Sour Gummy (par défaut)** : rien à demander (gratuite, licence OFL : modification et partage permis). Passe à l'étape 2.
- **Un nom de fichier** : c'est sa propre police. Les réglages ne contiennent que le nom : s'il manque le fichier, demande-lui de le déposer dans la conversation ou de te dire où il se trouve. Puis vérifie la licence avec elle.

**Règle de licence, sans exception :** la police de départ n'est fabriquée que si sa licence autorise **explicitement la modification ET le partage** de la police modifiée (par exemple la SIL OFL, ou une licence libre équivalente). Si la licence est absente, inconnue, ou interdit la modification ou le partage (c'est le cas de beaucoup de polices payantes), arrête-toi, explique-le-lui, et ne fabrique rien. Ne retiens la police que si elle a montré la licence et l'a validée.

## Étape 2 : préparer l'environnement (une seule fois par ordinateur)

1. Vérifier si la bibliothèque est déjà là : `~/sour-gummy-outils/venv/bin/python -c "import fontTools"`. Si ça marche, passer à l'étape 3.
2. Si ça ne marche pas, **expliquer à la personne ce qui va être installé** : une bibliothèque (fonttools) dans un dossier `~/sour-gummy-outils`, rien dans le reste de son ordinateur. **Attendre son accord.**
3. Après son accord, lancer `bash ~/.claude/skills/police-fun-creator/scripts/preparer.sh`, puis revérifier avec la commande du point 1.

Pour retirer l'installation plus tard, il suffit de supprimer le dossier `~/sour-gummy-outils`.

## Étape 3 : fabriquer la police (c'est toi qui le fais)

Reprends les valeurs et le nom collés. Le nom ne doit pas être le nom d'origine seul : ajoute un mot (par exemple « Sour Gummy Funny »). Lance toujours le script avec le Python du dossier `~/sour-gummy-outils`, jamais avec le `python3` général, qui n'a pas la bibliothèque :

```bash
~/sour-gummy-outils/venv/bin/python ~/.claude/skills/police-fun-creator/scripts/build_font.py --tilt 8 --height 2.5 --spacing 1 --name "Sour Gummy Funny" --out ~/Desktop/typo
```

Pour sa propre police, ajoute `--font "chemin/vers/sa-police.otf"`.

Si le script dit qu'il manque `fonttools`, reviens à l'étape 2 (ne suis pas la commande d'installation qu'il affiche).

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
