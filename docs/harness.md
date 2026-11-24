# Du test à la règle : un exemple Foundry

Foundry est une **spécification**, pas un exécutable. La version de démo ne prétend ni l’implémenter entièrement, ni exécuter un LLM : elle illustre le passage d'une preuve post-build à une règle de prévention. Sources officielles : [spec.md](https://github.com/CiscoDevNet/foundry-security-spec/blob/main/spec.md), [constitution.md](https://github.com/CiscoDevNet/foundry-security-spec/blob/main/constitution.md), [GitHub Spec Kit](https://github.com/github/spec-kit).

1. Le build générique refuse le brouillon de contrat qui ajoute un champ interne fictif. Aucun brouillon n'est servi par l'application.
2. Le build générique accepte le contrat corrigé, et package la fonction sûre et les métadonnées dans un ZIP local.
3. L'assertion post-build ouvre le ZIP en mémoire et vérifie les champs et le niveau de revue contre `policy/environment.json`. Elle ne déploie rien et n’extrait pas le ZIP sur disque.
4. La comparaison baseline/release isole une seule modification : `review_tier` passe de `general` à `restricted` pour retail staging. Ce label est une métadonnée de démonstration, pas un contrôle d'accès.
5. Le mini-harness produit `ORBIT-ESIM-002`, scoped à cet environnement. Le test réutilise le prédicat de la gate, tandis que la règle impérative est une adaptation locale (pas un scanner CodeGuard). `out/feedback-proposal.md` contient la proposition de règle. Après approbation humaine représentée à l’écran, on exécute le même prédicat au build : le baseline serait bloqué plus tôt. Aucun retour upstream automatique.

## Variante raisonnement, architecture seulement

| Profil | Usage défensif | Garde-fou |
|---|---|---|
| Antares seul | Localisation de fichiers avec un problème connu et un corpus autorisé | Modèle local à poids ouverts ; restreindre le contexte et vérifier indépendamment |
| Frontier seul | Examiner des preuves autorisées et suggérer une assertion/règle | Sortie structurée ; revue et test déterministe obligatoires |
| Antares + Frontier | Antares pour localiser, Frontier pour synthétiser/revoir quand la politique de données le permet | Aucun modèle n’approuve, ne fusionne ni ne déploie |

Ce laboratoire n’exécute pas ces profils et ne mesure aucune parité. Lire le [benchmark Antares](https://cisco-foundation-ai.github.io/antares/) : comparaison de localisation **au niveau fichier**, sous protocole et matériel spécifiés ; ne pas généraliser à tous les modèles ou usages. Coût benchmark ≠ coût de production.
