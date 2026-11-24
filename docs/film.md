# MWC · Orbit Mobile — conducteur de tournage

**Durée montée : 06:20 (380 s), 8 scènes.** Les indications de régie sont en français ; seules les citations sous « VO » sont lues, en anglais. Les timecodes sont des points de coupe, pas des temps d’exécution. Monter sur la voix, conserver le temps restant comme pause de lecture, sans rallonger la prise. Orbit Mobile et sa carte de compatibilité eSIM sont fictifs ; aucun provisionnement réel ni donnée abonné.

## Préparer la prise

Depuis la racine du dépôt :

```bash
bash scripts/deploy.sh
python3 demo.py all
```

Ouvrir `file:///CHEMIN/ABSOLU/out/demo.html#1` dans le navigateur local ; préparer les huit ancres numériques `#1` à `#8` dans l’ordre ci-dessous. Garder un terminal à la racine avec l’historique des huit commandes, navigateur et terminal sur un bureau propre. `all` sert à la répétition, pas à la prise continue. Capture native 16:9 / 30 i/s ; voir [dCloud et OBS](dcloud.md). Mettre les deux fenêtres à la même échelle visuelle. Afficher le texte lisible sur le moniteur de contrôle, pas seulement dans l’aperçu OBS. Garder la zone basse libre pour les sous-titres. Faire un clap audio/vidéo et enregistrer avec 2 s de marge avant et après chaque scène ; couper ces marges au montage.

Repères de montage : `LOCAL / DETERMINISTIC`, `SIMULATED METADATA`, `ILLUSTRATIVE ARCHITECTURE`, `OPTIONAL SCANNER RUN` (uniquement si filmé). Le [visuel d’architecture](../visuals/architecture.html) s’ouvre à part, hors ligne. Ne jamais filmer des identifiants, secrets, données client, configurations d’accès, exploit, exemple de code vulnérable ou démo d’attaque. Les métadonnées suspectes restent du JSON inerte : ne rien installer, connecter ni exécuter à partir de ces fichiers.

## 1 · 00:00–00:40 — Le besoin client

**Image / geste :** `#1` → `python3 demo.py intro`. Donner 3 s à la carte et à son état de disponibilité. Revenir au titre sur la dernière phrase. Ne pas suggérer qu’une eSIM est activée.

**VO**

> Meet Orbit Mobile, a fictional mobile operator. A customer wants a simple answer before switching: is this device ready for eSIM? The readiness card shows the answer without activating anything or touching a real subscriber account. That is the feature we are shipping today. The bigger question is what we can prove about the way it was built. We will follow one change from specification to release and show how a lesson from testing changes the next build.

## 2 · 00:40–01:27 — Contrôler les entrées

**Image / geste :** `#2` → `python3 demo.py intake`. Tenir le HOLD simulé, puis couper sur `out/scanner-evidence.html`, étiqueté « Recorded · benign controls ». Dans l’ordre : advisory de licence, YARA sur un outil, deux composants détectés. Si le plan de preuve n’est pas disponible, rester sur le deck `#2` ; aucune sortie produit ne doit être inventée.

**VO**

> Before the assistant gets new capabilities, review what it would be allowed to use. These unverified entries stay on hold. We do not install the skill or connect to the server. Separately, we ran Cisco’s tools on benign controls: Skill Scanner flagged a missing license, MCP Scanner checked one tool definition, and an AI BOM detector inventoried a server and a tool from source. None of these reports approves an integration. The hold is a review decision, not a scanner verdict.

## 3 · 01:27–02:15 — Écrire d’abord les exigences

**Image / geste :** `#3` → `python3 demo.py coding`. Mettre en évidence les exigences de la carte et les règles, pas un éditeur ou une IA factice. Si le plan de coupe est nécessaire, montrer le visuel d’architecture avec le carton « ILLUSTRATIVE ARCHITECTURE ».

**VO**

> Next, write down what the card may say before we write the feature. Readiness is a display decision, not an activation request. The spec gives a reviewer a concrete behavior to check. GitHub Spec Kit is a reference for moving from a specification to a plan and tasks. Project CodeGuard is a reference for bringing secure coding guidance into that work, including review. What you see here is local and deterministic. We are not asking a live model to generate the change. The point is that the security requirements are visible before the code is built.

## 4 · 02:15–03:00 — Rendre le build vérifiable

**Image / geste :** `#4` → `python3 demo.py build`. Pointer le lien entre exigences et vérifications réellement affichées. Tenir le résultat 3 s. Ne pas créer de sortie fictive si une vérification ne tourne pas.

**VO**

> Now we build the change and keep the checks close to the requirements. A reviewer should be able to tell which behavior we checked, what evidence the check produced, and what it did not cover. Repeatability matters: the same local inputs should give the same result, so a second person can rerun the demonstration rather than trust a screenshot. A passing build is useful, but it is not permission to ship. The next step is a separate decision about what can enter the release.

## 5 · 03:00–03:45 — Décider à la revue

**Image / geste :** `#5` → `python3 demo.py pr`. Tenir le diff, le champ retiré et le passage du candidat. Pour montrer le blocage de cette même porte en insert, capturer `python3 demo.py pr --gate draft` (code de sortie 1 attendu) à part. Ne pas montrer de vrai GitHub PR, ni laisser croire qu’un dépôt distant a été modifié.

**VO**

> At pull request review, we want a decision someone can explain. The local gate blocks the draft because its policy metadata does not meet the requirement. The release candidate passes this gate after that requirement is satisfied. That contrast is deliberate. We are testing whether a policy works, not demonstrating a vulnerability. The decision applies to these fixture inputs and this gate. It is not a certification of the application or a substitute for human review. A reviewer can use the evidence to decide what to check next.

## 6 · 03:45–04:44 — Tester et conserver la preuve

**Image / geste :** `#6` → `python3 demo.py test`. Cadrer `BASELINE FAIL` puis `RELEASE PASS` : écart de comportement selon l’environnement sur un cas de test déterministe, pas faille démontrée. S’il y a un plan architecture, montrer les voies en pointillés et revenir au résultat.

**VO**

> A gate can pass and still miss a behavior the tests should cover. In this run, the baseline fails a deterministic check for an environment mismatch. The release version passes the same check. Foundry Security Spec is Cisco's published blueprint for structuring security evaluations. It is a specification, not a packaged scanner; this small local implementation borrows the idea of keeping evidence with the result. In a different, approved setup, compact open-weight Antares models can run locally and help prioritize files for review. A frontier model can be a separate option, or the two can be combined. Neither runs here. What you see is a local regression test with a repeatable result.

## 7 · 04:44–05:31 — Transformer l’écart en règle

**Image / geste :** `#7` → `python3 demo.py feedback`. Tenir `ORBIT-ESIM-002` et `NEXT BUILD BLOCK`. Pour le plan terminal, montrer l’approbation explicite avec `python3 demo.py build --gate baseline --accept-staging-rule` (sortie 1 attendue), puis `release` à la place de `baseline` (sortie 0). Montrer la flèche de retour vers le build sans changer le timecode.

**VO**

> A failing test is useful once. A rule that keeps the same mistake out of the next build is useful again. Here we turn the environment mismatch into a local rule and show the next build block when the requirement is not met. That is the feedback loop: observe the behavior, keep the evidence, review the rule, then check it earlier. It is inspired by the Foundry and CodeGuard detection-to-prevention loop. Nothing is published upstream from this demo. The rule is a small, explicit change a reviewer can inspect.

## 8 · 05:31–06:20 — Inventaire et coordination amont

**Image / geste :** `#8` → `python3 demo.py supply`. Distinguer l’inventaire du kit du produit AI BOM. Si plan scanner validé, l’insérer à la place d’un plan fixe sans prolonger le film ; [procédure et résultats de cette voie](scanners.md). Tenir le carton final 3 s, inclus dans le timecode.

**VO**

> We finish with the supply chain. A declared inventory helps a reviewer ask which tools and AI components the workflow depends on, and what still needs independent verification. Cisco AI BOM is an upstream reference for generating an AI inventory; the list in this demo is a local artifact. Outside this demo, Chainguard's Athena coalition and the Linux Foundation's Akrites initiative help coordinate open source fixes and disclosure. They are not services running in this lab. The takeaway from Orbit Mobile is simple: set requirements early, make release decisions traceable, and turn test evidence into a check for the next change.

## Repli montage / plateau

- Si le navigateur ou la session distante décroche, basculer sur la copie locale, même ancre, ou sur le plan de secours validé. Incruster « REPLAY » si l’image est préenregistrée. Garder la VO et le timecode.
- Si la commande ne rend pas la sortie attendue, attendre au plus 10 s en plateau puis utiliser un plan de secours réellement capturé à la répétition. À défaut de plan validé, montrer le deck et dire que la commande n’est pas disponible ; ne pas fabriquer de verdict.
- Si les scanners sont indisponibles, utiliser le plan nominal du deck, sans résultat chiffré ni carton indiquant une exécution. Archiver les vrais résultats à part, le cas échéant.
- Contrôle final : vérifier les huit coupes, un master de `06:20`, les sous-titres anglais, la lisibilité à 1080p et l’absence de données privées. Les chiffres, noms et limites d’attribution sont dans [Sources et correspondances](upstream.md).
