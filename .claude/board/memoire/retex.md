# Retours d'expérience du conseil

Le Directeur général relit ce fichier au début de chaque séance `/board` et en applique les leçons. À la fin d'une séance, il ajoute au plus trois lignes : l'expert qui a manqué, l'erreur à ne pas refaire, ce qui a bien marché.

- Les prix, stocks et coloris donnés de mémoire par les agents se sont révélés faux plusieurs fois. Il faut toujours les vérifier sur la fiche produit, et recruter un acheteur sourceur dès qu'une décision mène à un achat.
- Pour tout produit soumis à une réglementation (émissions, sécurité, normes), il faut rappeler les limites légales dès le cadrage : un spécialiste de la réglementation a déjà changé une liste d'achat.
- Relancer de nouveaux agents au tour 2 a coûté environ 80 000 tokens de contexte chacun. Il faut continuer les agents existants avec SendMessage.
- Deux experts recrutés après le tour 1, demandés chacun par deux membres, ont fait bouger le chiffrage et la liste de pièces. Le recrutement en cours de séance est utile.
- Les outils de lecture web génériques lisent mal les boutiques en ligne : relever prix et stock dans les données structurées de la fiche (JSON-LD) et chercher les produits dans le sitemap de la boutique. Un spécialiste léger équipé de ce relevé devient fiable.
- Vérifier le prix et le stock de la variante choisie (couleur, taille, version), pas le prix d'appel de la fiche : la relecture finale par le comité a ainsi corrigé un total.
- Quand un opposant pose une condition vérifiable pour changer d'avis, la remplir par des faits sourcés tranche mieux qu'un nouveau face-à-face.
- Quand l'outil de lecture web d'un spécialiste échoue sur une boutique (boucle de redirections, refus), relever soi-même prix et stock en ligne de commande dans le balisage de la fiche (microdata `itemprop`, couche de données de suivi) plutôt que relancer l'agent : c'est rapide et fiable.
- En période de soldes, le prix d'appel des métadonnées peut différer du prix courant : retenir le prix effectivement facturé, vérifier le stock de chaque variante (couleur, KV, taille) et signaler que le prix est temporaire.
- Faire voter sur des paniers déjà vérifiés et chiffrés plutôt que sur des architectures abstraites : les écarts réels de prix et de stock ont fait bouger des votes que les débats n'avaient pas fait bouger.
- Toute question ou correction posée après la synthèse, dans la même conversation, repasse par le conseil : le DG rouvre la séance (nouvelle séance du même projet, sur la base déjà acquise), injecte les faits nouveaux, recrute si un manque apparaît, fait revoter, puis répond. Le DG ne tranche jamais seul une révision de livrable, même petite (couleur, pièce, budget) ; il peut ajouter les étapes utiles et décide sans solliciter le demandeur sauf impasse réelle.
- Vérifier sur les photos des fiches la couleur réelle de chaque pièce visible quand un code couleur est imposé : une étiquette de batterie jaune vif est passée inaperçue jusqu'à la relecture.
- Faire auditer la compatibilité de tout le système (mécanique, électrique, logiciel, radio, matériel déjà possédé) par un agent indépendant, sur modèle fort, sans web ni échange avec le conseil, à partir des fiches relevées, avant le vote final : l'audit a révélé une pièce physiquement impossible à monter qu'aucun pôle n'avait vue.
- Quand un vote se disperse entre variantes d'un même camp, organiser un tour de départage à deux options plutôt que d'additionner les voix soi-même.
- Contrôler sur photo la couleur de toutes les pièces dès le premier panier, électronique comprise (VTX, circuit imprimé, câbles, connecteurs, pièces imprimées) : un VTX bleu et un châssis à pièces bleues ont été refusés après coup.
- Vérifier le contenu des kits (vis, écrous, sangles fournis) avant d'ajouter de la quincaillerie au panier, puis contrôler que la visserie fournie convient à l'épaisseur réelle des pièces.
- Un plafond budgétaire ferme se tient en chiffrant chaque coupe possible avec le comité, et en recalculant les lots réels (pièces par lot) plutôt que de raisonner à l'unité.
- Le DG a répondu seul à des questions de suivi posées dans une conversation du conseil : toute question, même factuelle, repasse par le conseil, avec seulement l'agent ou les deux agents concernés.
- Un contrôle final par un agent neuf et sans contexte a trouvé des contradictions entre deux livrables que les agents impliqués ne voyaient plus : le faire systématiquement avant toute remise.
- Ne jamais écraser l'historique du tableau (échanges, débats, réflexions) d'une séance à l'autre : on ne peut plus reconstituer ce qui a été dit.
- Tester l'accès réel à chaque source (protection anti-robots, captcha, limite de débit) dès le cadrage, avant de promettre une donnée. Si une donnée demandée est inaccessible, le dire tout de suite et proposer un navigateur humain ou un relevé suivi dans la durée.
- Les champs structurés des annonces classent mal la nature du bien. Lire la description pour écarter les locaux commerciaux, les ventes occupées et les données manquantes avant de calculer des écarts au marché : un écart extrême est presque toujours une erreur de catégorie.
- Transmettre au contrôleur les réponses de Théophile mot pour mot, jamais résumées : un résumé ambigu a fait croire à un critère inversé.
- Dans un texte destiné à Théophile, distinguer ce qui est écrit dans la source de ce qui est déduit : une déduction présentée comme un fait a été prise à défaut par le contrôle, et elle ne doit pas peser autant qu'un fait dans un score.
- Une règle annoncée dans le texte d'un livrable n'était pas appliquée aux données (des biens « retirés » restaient dans la liste) : chaque règle écrite doit être un filtre dans le code, vérifié ligne par ligne au contrôle.
- Le contrôleur sans contexte a contesté un choix fait par Théophile lui-même : lui transmettre à chaque contrôle le registre complet des critères décidés, avec les mots exacts de Théophile.

- Pour un montage de fichiers multimédias, vérifier l'ordre et le contenu par transcription automatique des sources avant tout traitement, et faire contrôler le résultat final de la même façon, sans se fier aux noms de fichiers.
- Distinguer un défaut présent dans les sources d'un défaut introduit par le traitement : mesurer le même indicateur dans les deux, pour ne corriger que ce qui vient du montage.
- Quand une pièce attendue manque, le signaler franchement au livrable et proposer de l'ajouter plus tard plutôt que de la fabriquer.
