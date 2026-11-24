# MWC · Sources et correspondances amont

Sources publiques vérifiées le 24 novembre 2026. Ce document borne ce que la régie peut dire et relie les huit scènes aux références officielles ; ce n’est ni une matrice de conformité ni une liste de produits déployés. Orbit Mobile et la carte de compatibilité eSIM sont fictifs.

| Scène | Ce que montre le kit | Référence et limite d’attribution |
|---|---|---|
| **01 · Intro** | Carte de compatibilité eSIM et état de disponibilité fictif. | Pas d’activation ni de service opérateur. |
| **02 · Intake** | Décision de politique locale sur métadonnées JSON inertes ; inventaire déclaré. | Le **Skill Scanner** évalue les skills au mieux de ses détecteurs ; le **MCP Scanner** recherche des signaux de risque dans les outils/serveurs MCP ; **AI BOM** produit un inventaire structuré des composants IA. Aucun de ces résultats produit n’est simulé comme un vrai scan.[11][12][13] |
| **03 · Coding** | Exigences et règles locales de la fonctionnalité. | **GitHub Spec Kit** : démarche structurée et gabarits ; **Project CodeGuard** : règles et compétences de développement sécurisé, projet maintenu par CoSAI/OASIS après donation de Cisco. Correspondance de démarche, pas une exécution de Spec Kit ou de CodeGuard.[1][5][6] |
| **04 · Build** | Vérifications déterministes rattachées au comportement attendu. | Même logique de spécification → mise en œuvre → vérification que Spec Kit ; ne pas dire qu’un agent a exécuté cette chaîne.[6] |
| **05 · PR** | Contrôle local de métadonnées : brouillon refusé et candidat accepté. | CodeGuard peut éclairer la revue ; la décision affichée est celle de la règle locale, pas celle du produit ni une PR hébergée.[5] |
| **06 · Test** | Mini-implémentation locale, résultat déterministe avant/après sur un écart entre environnements. | Foundry : inspiration pour la preuve et les garde-fous ; Antares / Frontier : choix d’architecture hors exécution, pas d’inférence. Un échec de régression n’est pas une vulnérabilité démontrée.[1][2][7] |
| **07 · Feedback** | Un écart observé devient une règle locale, vérifiée plus tôt au build suivant. | Boucle Foundry → règle de prévention de type CodeGuard ; rien n’est synchronisé ni publié vers les projets amont.[1][5] |
| **08 · Supply** | Inventaire déclaré et discussion de la coordination amont. | La voie optionnelle utilise un détecteur AI BOM sur une fixture ; ce n’est pas une sortie du pipeline complet. Athena et Akrites relèvent de la coordination externe, pas d’une intégration locale.[13][14][23] |

## Foundry Security Spec : chiffres relus, périmètre limité

- **Publication = spécification ouverte, pas code ni produit prêt à exécuter.** Le README précise qu’il n’y a pas de code ; l’annonce parle d’une spécification et d’une constitution, pas d’un scanner ou service managé.[1][4]
- **Vérification de la source :** les tableaux §4.2 et §4.3 listent **8 rôles cœur et 5 rôles d’extension** ; la constitution énumère **11 principes** (I à XI).[2][3] Les **« ~130 » / « roughly 130 »** du README et de l’annonce sont un arrondi : la révision épinglée du seed `spec.md` comporte **129 déclarations fonctionnelles uniques**, de `FR-001` à `FR-129` sans trou. Écart d’une unité avec une lecture littérale « exactement 130 », pas de contradiction avec « environ 130 ». Ne pas transformer les 5 extensions en rôles cœur ou en 5 exigences supplémentaires.[1][4][25]
- **Correspondance limitée :** §7.3 inspire la conservation de la preuve ; §9 donne un cadre de gouvernance que cette démo n’implémente pas intégralement. Le mini-harnais vérifie un cas déterministe et met en scène la boucle de prévention ; il n’exécute pas les rôles de Foundry, ne démontre pas d’exploit et ne revendique aucune conformité au seed. Garder les chiffres hors VO : ils décrivent le document, pas ce que lance `demo.py`.[1][2]

## Antares et Frontier : options hors démonstration

**Antares** sert à localiser des fichiers candidats pour une revue humaine, pas à confirmer une vulnérabilité, à générer un correctif ou à remplacer les scanners. L’annonce Cisco cite les poids ouverts **350M et 1B** et la possibilité d’une exécution locale. La page de résultats traite aussi d’un **3B** évalué : ce n’est pas une affirmation que ses poids sont publiés.[7][9][10]

**Coût et qualité, si question en salle :** la page de résultats Cisco Foundation AI rapporte **File F1 0,223** pour Antares-3B sur le benchmark de localisation de **500 tâches**, et **0,82 $** pour le parcours de 500 tâches (~15 min sur un **H100**, **0,00164 $/tâche**). C’est un résultat publié par l’équipe sur ce protocole ; pas une mesure de notre kit, un tarif pour les modèles ouverts ni une promesse de coût total, de vitesse ou de performance sur d’autres dépôts ou matériels. Préférer en VO « compact open-weight models can run locally » sans chiffre.[8][9][10]

**Architecture illustrative, et/ou, ou aucune des deux voies :** une exécution approuvée pourrait exploiter des pistes file-level d’Antares en local, recourir à une option Frontier approuvée séparément, ou combiner les deux après revue humaine. Le passage à Frontier n’est ni automatique ni requis ; autoriser explicitement le périmètre, les données et les conditions de service avant tout usage. **Ni Antares ni Frontier ne sont exécutés ni connectés dans le kit.** Project Glasswing (Anthropic) et Daybreak / Trusted Access for Cyber (OpenAI) sont des initiatives/programmes partenaires cités par Cisco, pas des paquets, accès ou intégrations livrés avec la démo.[17][18][24]

## Scanners et coordination de l’écosystème

- **Voie locale principale :** aucune exécution, installation ni connexion des entrées suspectes ; simples fichiers JSON. Les verdicts de politique simulés et l’inventaire déclaré ne sont pas du rapport Cisco AI Defense. **Voie optionnelle :** `scripts/scanners.py`, selon [le guide de cette voie](scanners.md) ; contrôles bénins seulement. Skill Scanner prend en charge la détection de comportements suspects ; le plan de démo montre une alerte de manifeste, pas un résultat comportemental. MCP Scanner analyse la liste d’outils sans connexion au serveur dans cette voie. Scanner indisponible ≠ scan propre ; zéro résultat ≠ validation générale.[11][12][13]
- **Athena** : coalition portée par Chainguard pour la défense coordonnée de l’open source. Chainguard décrit notamment un relais vers **Akrites** pour la divulgation coordonnée en amont.[14][15]
  **Akrites** : initiative de la Linux Foundation avec équipe de réponse mutualisée et processus de divulgation coordonnée ; Cisco fait partie des organisations fondatrices citées.[22][23]
  Ce ne sont ni des scanners ni des services installés ici ; aucun signalement, partage, déploiement ni correctif amont n’est effectué par la démo.

## Sources

[1] https://github.com/CiscoDevNet/foundry-security-spec — foundry
[2] https://github.com/CiscoDevNet/foundry-security-spec/blob/main/spec.md — foundry-spec
[3] https://github.com/CiscoDevNet/foundry-security-spec/blob/main/constitution.md — foundry-constitution
[4] https://blogs.cisco.com/ai/announcing-foundry-security-spec — foundry-blog
[5] https://github.com/cosai-oasis/project-codeguard — codeguard
[6] https://github.com/github/spec-kit — spec-kit
[7] https://github.com/cisco-foundation-ai/antares-cli — antares-cli
[8] https://github.com/cisco-foundation-ai/vulnerability-localization-benchmark — antares-bench
[9] https://cisco-foundation-ai.github.io/antares — antares-site
[10] https://blogs.cisco.com/ai/introducing-antares-the-most-efficient-open-weight-ai-models-for-vulnerability-localization — antares-blog
[11] https://github.com/cisco-ai-defense/skill-scanner — skill
[12] https://github.com/cisco-ai-defense/mcp-scanner — mcp
[13] https://github.com/cisco-ai-defense/aibom — bom
[14] https://www.chainguard.dev/athena — athena
[15] https://www.chainguard.dev/unchained/expanding-athena — athena-handoff
[17] https://blogs.cisco.com/cisco-on-cisco/how-cisco-defends-against-ai-threats — frontier
[18] https://www.anthropic.com/glasswing — glasswing
[22] https://akrites.org — akrites-home
[23] https://linuxfoundation.org/press/linux-foundation-and-industry-leaders-launch-akrites-to-defend-critical-open-source-software-against-ai-enabled-cyber-threats — akrites-lf
[24] https://openai.com/daybreak — daybreak-official
[25] https://github.com/CiscoDevNet/foundry-security-spec/blob/c770bf7764265dda188d9a270b1105a4bb62759b/spec.md — Foundry spec — revision examined
