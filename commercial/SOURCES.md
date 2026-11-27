# Sources — Orbit Mobile

Documentation publique consultée le **27 novembre 2026**. Les procédures sont vérifiées sur la documentation, pas dans un tenant. Les références [n] correspondent au [runbook](CONFIGURATION.md).

## [1] Cisco Live — BRKSEC-2716

Aaron T. Woland, *From Shadow AI to Zero Trust — How Cisco Identity Secures Agents, MCPs, and NHIs* (2026). [PDF original, Cisco Live](https://www.ciscolive.com/c/dam/r/ciscolive/apjc/docs/2026/pdf/BRKSEC-2716.pdf). Pages physiques (couverture = 1) : p. 5, plan ; pp. 13–16, *Discovery* et attribution ; p. 38, *Identity, AuthN & AuthZ* ; pp. 49–50, *Behavior & Observability* et contrôle réseau ; p. 60, *Secure Access: SSE that truly understands AI*. Le PDF et le texte ont été recoupés. Transposition à un humain dans ce runbook, pas preuve d’une intégration temps réel ni d’un agent déployé.

## [2] AI Access dans Secure Access

AI Access est intégré au SSE pour l’usage humain d’IA tierces, avec découverte et contrôle ; cette voie ne demande pas le déploiement d’une passerelle IA dédiée.

- [AI Access Control](https://www.cisco.com/site/us/en/products/security/secure-access/ai-access/index.html)

## [3] Abonnement et régions

Guide de comparaison pp. 5–6 : SIA Advantage inclut DLP et AI Access guardrails ; la matrice indique des add-ons pour SIA Essentials. « Admin > Subscription » est le chemin du guide d’abonnement ; certaines pages DLP indiquent encore « Admin > Licensing ». La matrice régionale indique SWG et DLP, pas une garantie par IA, tenant, détecteur ou lieu de résidence des données.

- [SSE Packages Comparison Guide, pp. 5–6](https://www.cisco.com/c/en/us/solutions/collateral/security-service-edge-sse/security-service-edge-sse-package-og.pdf)
- [Determine Your Current Package](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/introduction-secure-access-intro/determine_your_current_package.html)
- [Secure Access Regions](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/regions-intro/secure-access-regions.html)

## [4] Réseau et PAC explicite

IP de sortie publique, identité réseau, activation DNS, prérequis de téléchargement, lien PAC du tenant et déploiement Windows. Le guide recommande un Secure Client pris en charge pour le chemin nomade et documente aussi le prérequis Registered Network pour le PAC.

- [Manage Registered Networks / Point Your DNS](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/basic-network-setup-intro/manage-registered-networks.html)
- [Manage PAC Files / Deploy for Windows](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/pac-files-intro/manage_pac_files.html)

## [5] Inspection HTTPS et règle d’accès

Certificat depuis la console, profil Internet avec Enable Decryption, règle d’accès et journalisation. Voir « Ensure Rule Matching for Encrypted Internet Traffic » : distinguer domaine visible et destination connue seulement après déchiffrement.

- [Install the Cisco Secure Access Root Certificate](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/certificates-intro/install_the_cisco_secure_access_root_certificate.html)
- [Security Profiles for Internet Access](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/security-profiles-intro/security_profiles_for_internet_access.html)
- [Add an Internet Access Rule](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-access-rules-intro/add_an_internet_access_rule.html)
- [Internet Access Rules / Encrypted Traffic](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-access-rules-intro/get_started_with_internet_access_rules.html)
- [Manage Destination Lists](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-saas-resource-intro/manage_destination_lists.html)

## [6] AI Guardrails : règle, classification, portée

« you cannot create custom AI guardrails data identifiers ». L’assistant de règle décrit PREVIEW, identité, destination, direction Prompt, Monitor/Block ; Supported Applications mentionne le flux ChatGPT « Create conversation ». Le catalogue de destination AI Guardrails du tenant reste à vérifier.

- [Add an AI Guardrails Rule](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/add_an_ai_guardrails_rule_to_the_data_loss_prevention_policy.html)
- [AI Guardrails Data Classifications](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/ai-guardrails-data-classification-intro/manage-ai-guardrail-classifications.html)
- [Manage the Data Loss Prevention Policy](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/manage-data-protection-policies.html)

## [7] Real Time DLP : marqueur de contrôle

« For Terms, add up to 100 terms and click ADD for each term. » Les identifiants personnalisés entrent dans les classifications DLP classiques ; une règle Real Time peut cibler des formulaires Web des applications prises en charge.

- [Built-in Data Identifiers / Create a Custom Identifier](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/built-in-data-identifiers-intro/built-in_data_identifiers.html)
- [Create a Data Classification](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-classifications-intro/create_a_data_classification.html)
- [Add a Real Time Rule](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/data-loss-prevention-intro/add_a_real_time_rule_to_the_data_loss_prevention_policy.html)

## [8] Journaux Secure Access

Activity Search filtrable sur Web ; App Discovery pour les applications observées ; le rapport Data Loss Prevention permet de distinguer les types AI Guardrails et Real Time, avec règle, action, classification et détails.

- [Activity Search Report](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/activity-reports-intro/activity-search-report.html)
- [App Discovery Report](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/app-reports-intro/app-discovery-report.html)
- [Data Loss Prevention Report](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/dlp-report-intro/data_loss_prevention_report.html)

## [9] Duo : activer et ouvrir CII

Duo Advantage/Premier, rôles de gestion, provisionnement, accès SSO, appariement par identifiant de l’annuaire ou e-mail correspondant et ingestion asynchrone. Le guide API Duo est pour une intégration Duo supplémentaire ; ne pas dupliquer celle du provisionnement.

- [Duo Identity Security with Cisco Identity Intelligence](https://duo.com/docs/identity-security)
- [CII Knowledge Base — Duo Security](https://docs.oort.io/integrations/duo-security-integration)

## [10] CII : source et comptes liés

Source Entra de test en lecture seule ; User360, Providers et Linked Users. « Click Add and search for another account to link to this user. Click Add to link the accounts. »

- [Microsoft Entra ID Data Integration](https://docs.oort.io/integrations/azure-active-directory-integration)
- [Linking User Accounts](https://docs.oort.io/understanding-your-users/linking-user-accounts)
- [User360 Overview Tab](https://docs.oort.io/understanding-your-users/user-360/overview-tab)

## [11] Duo : enrôlement, politiques, preuve MFA

Enrôlement d’un utilisateur, politique Duo, Home > Full authentication log ; filtrage par application, utilisateur et facteur. Le journal SSO seul ne prouve pas le second facteur.

- [Enroll and Add Users](https://duo.com/docs/enrolling-users)
- [Duo Policy & Control](https://duo.com/docs/policy)
- [Duo Admin Panel Overview](https://duo.com/docs/administration)
- [Duo Logs and Reports](https://duo.com/docs/administration-reporting)

## [12] Valeur synthétique de paiement

Stripe publie 4242 4242 4242 4242 comme numéro de test. Ce document ne garantit pas que Cisco le classera en PCI. Aucun paiement, appel API ou donnée de compte réelle.

- [Stripe — Tester votre intégration](https://docs.stripe.com/testing)

## [13] Repli local Secure Client

Téléchargement officiel du client et du profil OrgInfo.json depuis le tenant ; guide Windows pour l’installation du module Umbrella. Ce repli reste local, sans serveur ni tunnel dans la démo.

- [Download Cisco Secure Client](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/secure-client-windows-mac-linux-intro/download_cisco_secure_client.html)
- [Manage Internet Security](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/internet-security-intro/manage_internet_security.html)
- [Automated Deployment with Bundled Umbrella Profile](https://www.cisco.com/c/en/us/support/docs/security/umbrella/224723-understand-automated-deployment-with.html)

## [14] Intégration Secure Access/CII : hors périmètre

L’intégration via Security Cloud Control existe et n’inclut pas l’accès au tableau CII autonome. Elle n’est ni configurée, ni présentée comme le moteur du blocage de cette démo.

- [Integrate Cisco Identity Intelligence with Secure Access](https://www.cisco.com/c/en/us/td/docs/security/secure-access/secure-access-help/CiscoSecureAccessHelp/secure-access-integrations-intro/integrate-cisco-identity-intelligence.html)

## [15] AI Defense : console Application Discovery

La documentation décrit la connexion SaaS depuis **AI Defense → Administration**, avec une clé Secure Access limitée à **Reports/App Discovery** et au moins une règle AI Guardrails dans Secure Access. La vue sert à montrer l’usage découvert ; la preuve du blocage reste le rapport DLP du point d’application.

- [Secure Access Integration](https://securitydocs.cisco.com/docs/ai-def/user/97375.dita)
- [Track AI Application Use](https://securitydocs.cisco.com/docs/ai-def/user/97364.dita)

## Ce que les sources ne prouvent pas

Ni disponibilité du tenant, ni routage du poste, ni classification effective du numéro synthétique, ni délai de remontée, ni ingestion ou MFA effectives n’ont été testés. Un libellé absent ou différent se vérifie dans l’aide du tenant et avec Cisco ; ne pas substituer une fonction portant un nom voisin. Aucun scénario d’attaque n’est nécessaire.
