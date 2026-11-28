# Validation du pack Operations

## Vérifié localement

- **21 tests Python passent** : ancien lab eSIM et nouveau kit Operations. Ils incluent le plan d’inspection hors ligne, la limite de six requêtes, l’arrêt sur erreur, le refus de redirection et les réponses invalides. Un test reproduit une réponse HTTP chunkée tronquée avec le parseur standard : l’échec est conservé dans `manifest.json`, sans faux résultat ni nouvelle tentative. Le fichier HTML généré est également comparé au template et aux données. Les tests de transport utilisent des fixtures explicitement marquées ; ce ne sont pas des réponses Cisco.
- **360 événements synthétiques** : identifiants uniques, ordre temporel déterministe, rôles cohérents, provenance sur chaque ligne. Le fichier n’est pas un export Cisco et n’est jamais envoyé aux consoles.
- **Parcours navigateur** : ouverture de l’incident, dossier interne, synthèse partageable, reprise du support et remise à zéro. Aucune ressource réseau chargée automatiquement à l’ouverture.
- **Warm-up** : confirmation obligatoire, douze demandes de navigation horodatées testées dans le navigateur, treizième clic sans effet. Les onglets de test ont été fermés. Ce test a été fait depuis le poste d’exécution de l’auteur, pas derrière ton Secure Access ; il valide les commandes de navigation, pas les verdicts Cisco.
- **Capture** : contrôles de scène visibles sans débordement horizontal en 1920×1080, 2560×1440 et 3840×2160. Vue principale inspectée visuellement ; ceci n’est pas un essai RDP/OBS.
- **Copie du texte** : le repli sélectionne le texte et indique Ctrl+C / Cmd+C si le navigateur refuse le presse-papiers.
- **JavaScript** : syntaxe vérifiée avec Node ; aucune erreur observée sur le parcours principal. La commande Python par défaut imprime un plan et ne contacte pas Cisco.

## À vérifier dans ton tenant avant la prise

- La navigation passe réellement par le SWG avec la bonne identité et l’inspection HTTPS.
- Le dossier interne génère la bonne règle **Real Time DLP / Blocked** ; la synthèse partageable reste autorisée.
- Les comptes de test créent un MFA réel dans Duo et sont visibles via les sources effectivement connectées à CII.
- Si tu utilises Inspection API, le tenant accepte la clé, la région et la politique ; les six réponses du service constituent la preuve obtenue par ton exécution. La clé n’est pas disponible dans ce kit et aucun appel authentifié n’a été effectué par l’auteur.

## Repères de provenance à garder au tournage

| Artefact | Ce que tu peux dire |
|---|---|
| `OPEN-ME.html`, historique et personnes | « Décor et données d’exploitation fictifs » |
| `browser-navigation-attempts.jsonl` | « Demandes de navigation émises par le poste de lab » |
| `live-runs/.../manifest.json` | « Statuts de transport effectivement reçus par cette exécution » |
| Réponse API et événement dans une console Cisco | Montrer le contenu observé et son périmètre, sans le remplacer par le décor |

Un enregistrement de répétition doit être identifié comme replay. Une erreur TLS, un refus du modèle ou une absence de logs ne devient jamais un verdict de sécurité.
