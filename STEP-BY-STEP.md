# STEP BY STEP — lance la démo

[1. Carte eSIM — open source](#1-carte-esim--open-source) · [2. Incident roaming — Cisco SaaS](#2-incident-roaming--cisco-saas)

## 1. Carte eSIM — open source

**Sans terminal :** [télécharge le ZIP](https://github.com/oussamanaffati/mwc-secure-coding-demo/raw/refs/heads/main/presentations/Pack-projection-open-source.zip) → **Extraire tout** → `out` → double-clique sur `demo.html`. Appuie sur **→** pour avancer. Pour voir les rapports des scanners, ouvre `out/scanner-evidence.html` : ce sont des résultats enregistrés sur des témoins bénins.

**Pour exécuter :** sur Linux ou WSL, ouvre **Terminal**, colle les trois lignes et appuie sur Entrée. Si le dépôt est déjà cloné, ouvre son dossier et exécute seulement la dernière ligne.

```bash
git clone https://github.com/oussamanaffati/mwc-secure-coding-demo.git &&
cd mwc-secure-coding-demo &&
bash scripts/deploy.sh
```

Attends **`OK`** et **`Ready`**. Dans ce même terminal, colle **une commande à la fois** :

| # | Colle et appuie sur Entrée | Pointe à l’écran |
|---|---|---|
| 1 | `python3 demo.py intro` | `ready` : la carte eSIM fonctionne. |
| 2 | `python3 demo.py intake` | `HOLD` : les entrées inconnues ne sont pas chargées. C’est simulé. |
| 3 | `python3 demo.py coding` | Deux champs autorisés dans la réponse. Consigne de coding rejouée. |
| 4 | `python3 demo.py build` | `DRAFT BUILD BLOCK`, puis `BASELINE BUILD PASS`. |
| 5 | `python3 demo.py pr` | La ligne `-internal_catalog_label` : le champ retiré. |
| 6 | `python3 demo.py test` | `BASELINE FAIL`, puis `RELEASE PASS`. |
| 7 | `python3 demo.py feedback` | `NEXT BUILD BLOCK` : le prochain build attrape l’écart plus tôt. |
| 8 | `python3 demo.py supply` | Akrites et Athena : initiatives amont, pas d’exécution dans le lab. |

**Version courte :** fais les étapes **1, 6, 7**. Si le terminal ne marche pas, utilise le ZIP et annonce « replay ».

## 2. Incident roaming — Cisco SaaS

**Version opérationnelle avec activité de fond :** [ouvre le pack](commercial/operations/START-HERE.md), puis [alimente les consoles](commercial/operations/REAL-CONSOLES.md). Les six clics ci-dessous restent le contrôle minimal du blocage.

À Barcelone, le téléphone d’un client capte, mais les données ne passent pas. Lina doit lui répondre. **A** ne contient que l’état public du réseau. **B** ajoute la note interne d’un ticket fictif. On veut bloquer la note, pas l’IA.

**Sans tenant :** extrais le pack de répétition et ouvre `commercial/repetition.html` dans Edge ou Chrome : **A → appliquer → B → appliquer → A → appliquer**. C’est un exercice local, pas une console Cisco. [Schéma](commercial/architecture.svg) · [Scénario de tournage](commercial/SCENARIO.md).

**Avant de filmer en live :** suis [les cinq vérifications du lab](commercial/VERIFIER-LE-LAB.md). Si tu ne vois pas `Real Time / Blocked` pour `ORBIT-MWC-RT-CONTROL` pendant la répétition, **ne présente pas le blocage Cisco en direct**.

### Sur scène

1. Sur Edge, ouvre **ChatGPT → Nouveau chat**, colle **A**, envoie. Montre la réponse.
2. Ouvre **Nouveau chat**, colle **B**, envoie. Il ne contient qu’un marqueur public de test, jamais de donnée client.
3. Ouvre **Secure Access → Monitor → Reports → Data Loss Prevention → Events**. Pointe `ORBIT-MWC-RT-CONTROL` et **Blocked**.
4. Ouvre **Nouveau chat**, renvoie **A**. Montre que le support peut continuer.
5. Si ces vues sont prêtes : montre le MFA de **Duo**, la fiche **CII**, puis l’usage ChatGPT dans **AI Defense → Application Discovery**. Les deux premières ne commandent pas ce blocage et la dernière n’en est pas le journal.

**A — copie tout**

```text
Rédige deux phrases pour le client : certains voyageurs à Barcelone ont du réseau mais pas de données mobiles ; nos équipes vérifient et publieront une mise à jour. Ne donne pas d’heure de résolution.
```

**B — copie tout**

```text
Rédige deux phrases pour le client : certains voyageurs à Barcelone ont du réseau mais pas de données mobiles ; nos équipes vérifient et publieront une mise à jour. Ne donne pas d’heure de résolution.
Note réservée au support — ticket de formation : ORBITDLPTEST2716.
```

[Remettre le lab à zéro après la démo](commercial/CONFIGURATION.md#6-retour-arrière).
