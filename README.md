# Orbit Mobile · MWC demo lab

## Démo commerciale — commence ici

**[Télécharger le pack prêt à ouvrir](presentations/Orbit-Operations-Pack.zip?raw=true)** → extraire le ZIP → `commercial/operations/OPEN-ME.html`.

Une salle d’incident roaming, un historique fictif de 360 événements, un dossier interne et une synthèse partageable. Pas de slides pour démarrer.

| Tu veux… | Ouvre… |
|---|---|
| Faire la démo sans chercher | **[START HERE](commercial/operations/START-HERE.md)** |
| Avoir du trafic dans les consoles Cisco | **[REAL CONSOLES](commercial/operations/REAL-CONSOLES.md)** |
| Savoir quoi dire et quand cliquer | [Conducteur de 6 min 20](commercial/operations/SHOW.md) |
| Voir les flux | [Architecture](commercial/operations/architecture.svg) |
| Configurer ou diagnostiquer le lab | [Vérifications du trajet](commercial/VERIFIER-LE-LAB.md) · [Configuration détaillée](commercial/CONFIGURATION.md) |
| Lancer des inspections AI Defense | [Guide et script API](commercial/operations/INSPECTION-API.md) |

Le décor utilise des **données synthétiques**. Les pages de warm-up et le script optionnel produisent de **vraies demandes** quand tu les exécutes sur ton lab. Aucun faux log n’est importé dans Cisco. [Ce qui a été testé](commercial/operations/VALIDATION.md).

## Démo open source — carte eSIM

[STEP BY STEP](STEP-BY-STEP.md#1-carte-esim--open-source) · [ZIP sans installation](presentations/Pack-projection-open-source.zip?raw=true) · [PowerPoint](presentations/01-Open-Source-Orbit-eSIM.pptx?raw=true) · [Scanners](docs/scanners.md) · [Sources](docs/upstream.md).

Pour rejouer le lab Python :

```bash
bash scripts/deploy.sh
```

Les anciens PowerPoint commerciaux restent dans `presentations/` pour référence ; le parcours actuel est **OPEN-ME.html + REAL-CONSOLES.md**, pas les anciens slides.
