<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik (Filetages) 2.0

[Polski](README.md) · [English](README.en.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md)

**Filetages paramétriques dans FreeCAD, y compris pour l'impression 3D.**

Choisissez un filetage dans le catalogue et l'extension le crée comme nouveau corps ou sur un cylindre sélectionné. Elle fonctionne hors ligne. Elle s'appelait auparavant Thread Studio.

| Version | État | Prérequis | Licence |
|:---:|:---:|:---:|:---:|
| 2.0 | en développement | FreeCAD 26.3 | [MIT](LICENSE) |

### [⬇ Télécharger la version 2.0](https://github.com/SQ2KRR/Gwintownik/raw/main/wydania/Gwintownik-2.0.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="Profil UNC"><br><sub>Profil UNC</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/ACME.svg" alt="Profil ACME"><br><sub>Profil ACME</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Profil Rd"><br><sub>Profil Rd</sub></td>
</tr>
</table>

## Fonctions

- 16 familles et 516 tailles : M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd et autres
- Filetages intérieurs et extérieurs, simplifiés ou modélisés
- Jeu réglable et variantes de trous pour l'impression FDM
- Logements d'écrous et d'inserts à chaud
- Catalogue illustré d'applications, 633 entrées
- Mode simple et mode avancé, une description de chaque réglage et la documentation du modèle avec vue, coupe et cotes, enregistrée en PDF ou HTML

## Installation

**Depuis le gestionnaire d'extensions de FreeCAD.** Supprimez du dossier `Mod` toute copie installée à la main. Dans les réglages du gestionnaire, sous **Custom repositories**, ajoutez l'adresse `https://github.com/SQ2KRR/Gwintownik` et la branche `main`. Trouvez ensuite l'extension dans la liste et installez-la.

**À la main depuis le paquet :**

1. Supprimez l'ancien dossier `ThreadStudio` de `Mod` s'il s'y trouve. Exécutez `App.getUserAppDataDir()` dans la console Python de FreeCAD pour trouver le dossier de données.
2. Décompressez le paquet dans `Mod`. Vous devez obtenir `Mod/Gwintownik/InitGui.py`.
3. Redémarrez FreeCAD et choisissez l'atelier **Gwintownik (Threads)**.

## Premiers pas

1. Ouvrez un modèle contenant un solide. Le panneau s'ouvre sur l'onglet **Internal thread**.
2. Cliquez la position du trou sur une face, ou sélectionnez une esquisse contenant des cercles.
3. Choisissez la famille, la taille et le modèle. Pour l'impression 3D, prenez **With turns · clearance for FDM printing**.
4. Cliquez sur **Create hole**. Imprimez un petit échantillon et essayez-le avec une vis avant d'imprimer toute la pièce.

## Avant l'utilisation

- C'est une version de développement. Aucune famille de filetages n'a d'ajustement confirmé ni de conformité complète à une norme.
- Les paires G et Tr interfèrent avec un jeu nul. Imprimez d'abord un échantillon.
- Ne convient pas aux raccords sous pression, au contact alimentaire ni aux assemblages de sécurité.
- L'interface de cette version existe en anglais, polonais et russe. Une interface française est prévue ; en attendant, cette page donne les noms anglais des boutons.

## Documentation

- [Manuel et limites (en polonais)](INSTRUKCJA.md)
- [Historique des versions (en polonais)](CHANGELOG.md)
- [Crédits photo](grafiki/zdjecia/ATRYBUCJA.txt)
- [Description détaillée (en polonais)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Signaler un problème](https://github.com/SQ2KRR/Gwintownik/issues)

## Licence

Code et documentation du projet : [MIT](LICENSE). Les bibliothèques et éléments d'autres auteurs gardent leurs propres licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">Tous les projets</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Norme des projets (en polonais)</a></p>
