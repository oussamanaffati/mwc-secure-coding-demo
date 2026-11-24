# MWC · Plan de déploiement, capture et secours

**Runbook de production, pas compte rendu de test.** Aucun accès, catalogue, sandbox, VM, RDP ou débit dCloud n’a été validé pour cette démo. [Cisco dCloud](https://dcloud.cisco.com/) est le point d’entrée public ; ce document n’attribue à la plateforme ni offre précise, ni import de VM, ni accès administrateur, ni résolution, ni disponibilité garantie.

## 1 · Choisir le poste de démonstration

| Option | Quand l’utiliser | Limites |
|---|---|---|
| **A · Session dCloud planifiée / sandbox autorisée** | L’opérateur vérifie dans son compte l’environnement réellement disponible. S’il existe une session planifiable adaptée, réserver un créneau de répétition et celui de la prise, avec marge et fuseau de Barcelone. Si une sandbox est proposée et adaptée, confirmer ses règles de persistance et de transfert. | Suivre la fiche de l’environnement et la méthode d’accès fournies ; confirmer par le propriétaire le droit de transférer et exécuter le kit, d’accéder au bureau et de filmer. Pas de modification sur une session partagée ou non autorisée. |
| **B · VM dédiée fournie par l’équipe (BYO)** | Uniquement si l’opérateur est habilité **et** si la politique et l’environnement retenus autorisent explicitement cette option, le transfert et la capture. | Ne pas supposer que dCloud accepte l’import ou l’hébergement d’une VM personnelle. Si le BYO n’est pas autorisé, passer à C ; aucune ouverture de port ni contournement des règles réseau pour cette démo. |
| **C · Poste local hors ligne** | Chemin autonome, préparé même si A est validé. Privilégier ce chemin si la stabilité ou la lisibilité à distance n’est pas confirmée. | Ne pas présenter la capture locale comme une exécution dCloud. Lancer exactement les mêmes scènes et conserver la même VO. |

Le kit principal n’a besoin ni d’un accès à un modèle ni d’un scanner externe. La voie séparée `scripts/scanners.py` est facultative et ne constitue pas une condition de tournage ; suivre [docs/scanners.md](scanners.md) pour les prérequis, l’invocation et les sorties. Pour une session planifiée, suivre le [guide officiel](https://content.ciscodcloud.com/us/en/home/support/help/using-dcloud/sched_demo.html) et confirmer le mode d’accès dans la fiche du lab.

## 2 · Préparer le kit hors ligne

Sur un poste autorisé disposant de Bash, Python 3.10+ et d’un navigateur moderne, depuis la racine :

```bash
bash scripts/deploy.sh
python3 demo.py all
```

- Préparer une archive contrôlée de la version répétée : code et données de démo nécessaires, script de déploiement, deck généré `out/demo.html` et éventuelles ressources locales, dossier `visuals/`, conducteur et runbook. Exclure `.git`, secrets, jetons, téléchargements non approuvés, fichiers de connexion RDP et données client. Conserver une empreinte SHA-256 et tester la copie extraite, pas seulement le dépôt source.
- Pour une session distante approuvée, transférer par le moyen autorisé puis extraire sur le poste qui exécute. Ouvrir le deck dans le navigateur **de ce poste** ; `file://` suit le système de fichiers du navigateur, pas celui de la machine OBS. Sans transfert autorisé, utiliser le poste local.
- Hors ligne sur le poste de secours (réseau réellement coupé), tester le build, `all`, l’ouverture du deck `file:///CHEMIN/ABSOLU/out/demo.html#1` et les huit ancres `#1` à `#8`. Ouvrir aussi `visuals/architecture.html` et vérifier le texte sur le moniteur de sortie.
- Placer hors ligne les plans de secours validés par scène, un master de secours et les sous-titres, sur le poste OBS et sur un second support autorisé. Ne pas inclure de rapports scanner si leur partage n’a pas été approuvé.

## 3 · Bureau distant et OBS (réglages cibles, non promis par dCloud)

1. Si le mode d’accès retenu propose un bureau / RDP, ouvrir le **client natif** approuvé quand il est disponible, plutôt que compter sur un redimensionnement dans un onglet. Avant connexion, demander `3840×2160` en 16:9, si le client, le poste de capture et la session le permettent. Vérifier les pixels effectivement rendus côté bureau distant et le cadrage côté régie : un flux distant de faible résolution agrandi n’est pas de la 4K native. Ne pas modifier une configuration imposée. Pour le chemin local, régler l’écran de capture directement.
2. Sur OBS, régler le canevas et la sortie sur la définition native réellement capturée : cible `3840×2160` à `30 i/s` ; si résolution ou fluidité insuffisante, préférer `2560×1440` à `30 i/s`, puis `1920×1080` à `30 i/s`. Pas d’upscale présenté comme 4K. Ajuster le zoom du navigateur et la taille du terminal sans couper les lignes importantes ; contrôler un export à 1080p.
3. Créer les scènes OBS « Démo » (fenêtre dédiée ou écran dédié propre), « Architecture » (fichier local), « Secours » (médias locaux). Ne pas capturer les écrans de connexion. Désactiver notifications, aperçus sensibles, audio desktop inutile et logiciels superflus ; enregistrer le micro séparément de la capture si possible. Vérifier niveaux et dérive audio pendant une prise de test.
4. Enregistrer sur SSD local en MKV, puis utiliser **Fichier → Remuxer les enregistrements** si un MP4 est requis ([guide officiel OBS](https://obsproject.com/kb/standard-recording-output-guide)). Faire un essai d’au moins 60 s : navigateur → terminal → retour deck, parole, média de secours. Inspecter l’enregistrement réel pour pixellisation, rognage, son, synchronisation, rendu et retards d’encodage (Statistiques OBS). Confirmer espace disque et autonomie avant la prise.

## 4 · Feuille de vérification / GO–NO GO

- **J−1, régie + opérateur :** confirmer l’autorisation, la réservation et son expiration avec marge, le compte opérateur, MFA hors champ, méthode d’accès et réseau autorisés. Noter la définition **mesurée** et le chemin retenu. Répéter sur le réseau du lieu si possible ; faire tourner `all` deux fois et comparer la sortie. Contrôler le blocage de revue attendu, la différence baseline/release du test et le retour de règle. Enregistrer et relire les secours avant de clore la répétition.
- **T−30 min :** reconnecter sans filmer les identifiants ; vérifier le créneau restant, les chemins vers la copie extraite, l’ouverture des huit ancres, l’accès au terminal et la lecture des médias sans Internet. Faire un contrôle son, confirmer cadrage natif, format et définition dans un fichier test, pas seulement dans OBS.
- **T−5 min :** deck ouvert à `#1`, architecture prête en onglet, terminal propre à la racine, micro prêt, espace disque suffisant, secours en pause. Ne conserver un insert scanner que si l’exécution bénigne a réellement abouti et si le rapport est lisible, expurgé et étiqueté comme tel ; ne jamais extrapoler son verdict.
- **NO GO distant :** réservation ou transfert non confirmé, expiration imminente, authentification instable, latence ou résolution rendant le terminal illisible → basculer au poste local **avant** la prise. **Pendant la prise :** écran figé ou commande indisponible après 10 s → régie bascule sur le même numéro de scène en local ou sur le clip validé (carton « REPLAY » si préenregistré). Si rien n’est exploitable, rester sur le deck et signaler l’indisponibilité. Retirer tout insert outil non vérifié. Ne pas improviser de réglage de sécurité.
- **Après :** relire le fichier livré, confirmer durée/résolution/son et absence de données sensibles, archiver le master et fermer la session distante selon les consignes du propriétaire.

Plan de coupe et VO : [film.md](film.md). Limites de correspondance produit : [upstream.md](upstream.md).
