# Archive — guide technique de la première version

# Orbit Mobile · Une feature eSIM, quatre points de contrôle

**[▶ STEP BY STEP — ouvre, clique, copie](../STEP-BY-STEP.md)** · Aucun PowerPoint nécessaire.

**Monday delivery:** [English rehearsal checklist and word-for-word script for all four Cisco products](../commercial/MONDAY.md).

**Roaming :** [Scénario](../commercial/SCENARIO.md) · [Schéma](../commercial/architecture.svg) · [Vérifier le lab Cisco](../commercial/VERIFIER-LE-LAB.md).

## Choisis ta démo

| Démo | Téléchargement | Par où commencer |
|---|---|---|
| **1 · Open source — Carte eSIM** | [PowerPoint](../presentations/01-Open-Source-Orbit-eSIM.pptx) · [ZIP projection sans installation](../presentations/Pack-projection-open-source.zip) | [Guide pour copier-coller les commandes](../docs/DEMARRER.md) |
| **2 · SaaS payant — Incident roaming** | [Répétition locale (simulation)](../commercial/repetition.html) | [Vérifier le lab](../commercial/VERIFIER-LE-LAB.md) · [Scénario 6:20](../commercial/SCENARIO.md) · [Configuration détaillée](../commercial/CONFIGURATION.md) |

Le lab eSIM fonctionne hors ligne. La démo roaming dépend de consoles et licences Cisco sur un **tenant de test** ; les slides ne sont pas des captures produit, et le kit ne configure aucun tenant automatiquement.

Kit de tournage MWC : **6 min 20 s**, voix off anglaise, conduite technique en français. Un DevOps demande à un agent de coding une carte « eSIM readiness » pour l’application self-care d’un opérateur fictif. La carte fonctionne ; le contrat proposé contient un champ superflu, et le premier build accepté ne satisfait pas la politique de revue du staging. La dernière scène montre comment faire remonter le test post-build jusqu’au prochain build.

## Démarrer en une commande

Sur un poste Linux avec Bash et Python 3.10+ (WSL possible), depuis ce dossier :

```bash
bash scripts/deploy.sh
```

Ouvrir `out/demo.html` dans Chromium ou Firefox, en plein écran. Scènes 01–08, flèches gauche/droite et liens `#1` à `#8`. Préouvrir `out/scanner-evidence.html` pour l’insert de la scène 02 : la page affiche les résultats réellement enregistrés sur les témoins bénins, sans relancer les scanners. Garder `out/rehearsal.txt` pour le conducteur terminal. Le parcours principal ne nécessite ni réseau, ni GPU, ni clé, ni compte GitHub, ni service démarré. Le ZIP `out/release.zip` contient la fonction et le contrat, pas un service déployé. Rejouer le script pour remettre les sorties principales à l’état initial.

**Si tu n’as que 90 secondes pour répéter :** lance le script, ouvre le deck à `#1`, puis exécute `python3 demo.py test` et `python3 demo.py feedback`. Le résultat à retenir : une première version passe le build générique, échoue sur la politique de staging ; après revue, la règle correspondante bloque cette même version dès le prochain build.

| Scène | Commande | Résultat à montrer |
|---|---|---|
| 1. Feature | `python3 demo.py intro` | `ready` / `start_activation` sur un appareil et un forfait fictifs |
| 2. Intake | `python3 demo.py intake` | Skill et MCP simulés mis en attente, inventaire déclaré ; utiliser la [voie scanners](../docs/scanners.md) pour les vraies sorties |
| 3. Coding | `python3 demo.py coding` | Replay de consigne : contrat minimal et comportement sur entrée inconnue |
| 4. Build | `python3 demo.py build` | Brouillon bloqué, contrôle statique local et build baseline OK |
| 5. PR | `python3 demo.py pr` | Diff local du contrat, sans ouvrir de PR distante |
| 6. Post-build | `python3 demo.py test` | Baseline FAIL en retail staging, release PASS |
| 7. Feedback | `python3 demo.py feedback` | `ORBIT-ESIM-002` proposée, reprise en amont après décision humaine |
| 8. Upstream | `python3 demo.py supply` | Akrites et Athena : coordination, correctifs et suivi auprès des mainteneurs |

**Statut des preuves.** Le parcours Python et la voie scanners sur témoins bénins ont été exercés. AI BOM : détecteur MCP installé et exécuté, analyse complète non exécutée. CodeGuard : version officielle récupérée et vérifiée, pas d’exécution d’agent pendant la démo nominale. Foundry / Antares / Frontier : architecture illustrée et mini-harnais local, pas d’inférence. dCloud : procédure fournie, session distante à valider en répétition.

Pour matérialiser des codes retour de CI sans lancer de CI distante :

```bash
python3 demo.py pr --gate draft       # sortie 1 (attendue)
python3 demo.py pr --gate release     # sortie 0
python3 demo.py build --gate baseline # sortie 0 (règle staging inactive)
python3 demo.py build --gate baseline --accept-staging-rule # sortie 1 (attendue)
python3 demo.py build --gate release --accept-staging-rule  # sortie 0
```

### CodeGuard : plan live optionnel

1. En répétition connectée : `bash scripts/codeguard.sh`. Le script épingle et vérifie le commit du tag v1.5.0 du [dépôt officiel CoSAI / OASIS](https://github.com/cosai-oasis/project-codeguard). Il n’active aucune skill.
2. Inspecter le dossier `skills/codeguard` récupéré. Dans un profil de démo approuvé, utiliser le chemin indiqué par l’[installation officielle](https://github.com/cosai-oasis/project-codeguard#quick-start), puis démarrer une session neuve dans une copie de travail. Ne pas installer la fixture d’intake comme skill.
3. Donner [le brief DevOps](../policy/brief.md) : « Utilise CodeGuard. Cite les règles consultées, propose le contrat avant modification, puis compare-le au diff en revue. Ne connecte aucun MCP. » Garder le résultat de cette répétition pour le plan IDE. Le parcours principal ne prétend pas que cet agent a tourné.
4. Au build, le contrôle AST local vérifie les clés des retours littéraux de `enrich` et le contrat JSON. C’est une petite adaptation locale inspirée de CodeGuard, ni un scanner généraliste ni une intégration CI officielle. En revue, la même contrainte de contrat rend le diff actionnable. La règle proposée après le test reste propre à Orbit ; pas de contribution automatique au projet CodeGuard.

## Régie et preuve

- [Script de tournage scène par scène](../docs/film.md) · [Réglages dCloud et OBS](../docs/dcloud.md) · [Vue d’architecture](../visuals/architecture.html)
- [MCP Scanner, Skill Scanner, AI BOM](../docs/scanners.md) · [Foundry, Test Harness, Antares et Frontier LLMs](../docs/harness.md) · [Sources officielles et upstream](../docs/upstream.md)

**Périmètre.** Les signaux suspects sont des fixtures inertes : aucun payload, aucune skill malveillante, aucun serveur MCP malveillant et aucun code vulnérable exécutable. Pas de données abonnés. Les libellés de provenance distinguent un replay, un vrai scan sur témoin bénin, et les composants présentés en architecture. Une détection n’est pas un blocage ; dans le film, la mise en attente est une décision du workflow de démo. Aucun test local ne constitue une validation dCloud ou une preuve de conformité Foundry.
