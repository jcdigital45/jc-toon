# JC Toon dans Gemini : le mode d'emploi

Tu peux créer tes dessins animés JC Toon directement dans l'application Gemini (gemini.google.com), sans rien installer sur ton ordinateur.

## Ce qu'il te faut
- Un compte Gemini avec accès au mode **Tâche** (« Task »). C'est le mode où Gemini a son propre ordinateur pour lancer du code.
- Les 2 fichiers du paquet : **SKILL.md** et **jc-toon-kit.zip**.
- Ta voix off en mp3 ou wav, et le texte de ton script (Gemini te le fait écrire à l'étape 3).

## Étapes
1. Ouvre gemini.google.com et passe de **Chat** à **Tâche** (« Task »).
2. Choisis le modèle le plus puissant pour le code (par exemple **Neon**).
3. Envoie **SKILL.md** avec ce message :
   *« Voici mon skill JC Toon. Lis-le en entier et suis-le à la lettre pour toute la suite. »*
4. Envoie **jc-toon-kit.zip** :
   *« Voici le kit JC Toon. Décompresse-le et prépare l'environnement (étape Mise en place du skill). »*
5. Gemini te demande d'où tu pars : choisis **« Il me faut des idées »**. Il te propose 10 idées : réponds par un numéro.
6. Il écrit le script. Enregistre ta voix off (ou fais-la avec ElevenLabs), puis envoie le mp3 avec :
   *« Voici ma voix off. Fais la vidéo complète. »*
7. Il te montre une planche d'images fixes : valide ou demande des retouches.
8. Il fait le rendu et le son, puis te donne le MP4 final.

## Astuces
- Si Gemini s'arrête en plein rendu, écris : *« Continue le rendu avec RESUME=1 là où tu t'es arrêté. »* Les images déjà faites sont gardées.
- Pour aller plus vite : *« Fais le rendu en 720 de large. »*
- Pour une retouche : *« Dans le plan 3, mets Papa Moussa à gauche et fais-le rire. »* Seules les images de ce plan sont refaites.
- Garde le même fil de discussion du début à la fin : Gemini garde les fichiers et le kit décompressé.

## Ça marche aussi avec
- **Claude** (claude.ai, Claude Code) : ajoute le skill JC Toon.
- **Gemini CLI** sur ton PC : `git clone https://github.com/jcdigital45/jc-toon.git ~/.gemini/skills/jc-toon`.

JC Toon — © 2026 JC Digital, licence MIT. YouTube : JC Digital (@JCTECH2)
