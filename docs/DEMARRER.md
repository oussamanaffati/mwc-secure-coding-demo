# Démo 1 — Démarrer sans coder

**Le plus simple :** [Télécharger le PowerPoint](../presentations/01-Open-Source-Orbit-eSIM.pptx). Dans le PowerPoint, les textes « Dis » sont les phrases à prononcer. Les textes « Regarde » sont les preuves à pointer.

## Mode 1 — Juste regarder (Windows, Mac ou Linux)

1. Sur GitHub, ouvrir le [pack projection](../presentations/Pack-projection-open-source.zip), puis cliquer **Download raw file**. Extraire le ZIP par clic droit → **Extraire tout** (ou double-clic sur Mac).
2. Ouvrir le dossier extrait → `out` → double-cliquer sur `demo.html`. Si le navigateur ne s’ouvre pas, clic droit → **Ouvrir avec** → Chrome/Edge/Firefox.
3. Appuyer sur **→** pour avancer. Pour la deuxième scène, ouvrir aussi `out/scanner-evidence.html` : c’est un résumé de vrais rapports enregistrés, pas un scan en cours.

## Mode 2 — Montrer le vrai résultat (terminal Linux du lab)

Ouvre **Terminal** ; copie ces trois lignes d’un coup et appuie sur Entrée. Il faut Git, Bash et Python 3.10 ou plus. Utilise un nouveau dossier si tu as déjà un dossier `mwc-secure-coding-demo`.

```bash
git clone https://github.com/oussamanaffati/mwc-secure-coding-demo.git
cd mwc-secure-coding-demo
bash scripts/deploy.sh
```

Attends `OK` et `Ready`. Dans **Fichiers**, ouvre le dossier `mwc-secure-coding-demo`, puis `out`, puis `demo.html`. Garde le terminal ouvert. Copie **une ligne à la fois** :

| Copie cette ligne | Regarde ceci |
|---|---|
| `python3 demo.py intro` | `ready` : le téléphone fictif est compatible. |
| `python3 demo.py intake` | `HOLD` : proposition simulée et mise en attente, rien n’est chargé. |
| `python3 demo.py coding` | Le cahier des charges limite la réponse à deux champs (replay). |
| `python3 demo.py build` | Brouillon bloqué ; build corrigé OK. |
| `python3 demo.py pr` | Le champ en trop disparaît dans la comparaison. |
| `python3 demo.py test` | La version générique échoue sur la règle de staging ; la version corrigée passe. |
| `python3 demo.py feedback` | Le prochain build détecte le même écart plus tôt. |
| `python3 demo.py supply` | Slide explicative : les deux initiatives upstream, non exécutées. |

Si tu n’as qu’une minute : montre la carte, exécute `python3 demo.py test`, puis `python3 demo.py feedback`. Si la machine du lab ne démarre pas : bascule sur le deck, et dis que c’est un replay. Pour installer les outils Cisco de la voie optionnelle, voir [le guide des scanners](scanners.md). Les 10 tests locaux n’ouvrent aucune console SaaS.
