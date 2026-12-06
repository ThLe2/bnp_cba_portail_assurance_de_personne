# Portail formateur — Assurance de personne (BNP CBA)

## Ce qui se met à jour tout seul
Les tests, exercices, corrigés et calculateurs lisent les paramètres réglementaires
en direct dans la base TMK (tables `parametres_prevoyance`, `parametres_sante`,
`parametres_epargne`, `parametres_parcours`). Modifier une valeur en base suffit.
- `commun/tmk_parametres.js` : lecture de la base + valeurs de secours. Dans un texte,
  `{{cle|eur}}`, `{{cle|pct}}`, `{{cle|date}}` ou `{{=expression|eur2}}` sont remplacés à l'ouverture.
- `commun/tmk_arret_travail.js` : moteur de calcul de l'arrêt de travail des calculateurs
  (maladie, AT/MP avant/après le 01/11/2026, accident de trajet, maintien de salaire, prévoyance).

## Ce qu'il faut relancer après un changement en base
- Documents stagiaires (Word + PDF) : `python3 _outils/generer_documents_stagiaires.py`
  (`--verifier` pour voir les valeurs reportées sans rien écrire).
- Valeurs de secours (si la base ne répond pas) : `python3 _outils/maj_secours.py`

## Fichiers
- `_outils/sources_pdf/` : version validée des documents stagiaires (source des conversions).
- `_outils/sql/` : script SQL unique de mise à jour des paramètres.
- Dans chaque dossier de support : le PowerPoint ou le Word d'origine et sa version PDF, à télécharger.

## Page « Corrigés à jour » (ajoutée le 06/12/2026)

Une page par module : `Conso_des_acquis/corriges_a_jour/` et `Pratique_pro/corriges_a_jour/`, accessibles depuis le bandeau en tête de chaque espace formateur.

- Elle liste les montants **écrits dans les books et les synthèses** (relevés le 06/12/2026) et les compare aux montants **recalculés avec la base**.
- Pour les cas qui ont un corrigé en ligne (Nadia, invalidité, Suzanne, Delcourt cas 3), elle charge ce corrigé en arrière-plan et reprend ses calculs : aucune formule n'est recopiée.
- Pour la Pratique pro, les formules sont écrites dans `generer_corriges_a_jour.py`.

**Quand un paramètre change** : la console admin du LMS (espace-formation, rôle admin seulement) affiche en tête un bandeau « N montants des books formateur ont changé » et un onglet **Books formateur** listant les écarts, document par document.

**Quand un book est corrigé** : corriger le Word, le republier sur le portail, puis cliquer « Book corrigé » dans cet onglet. La valeur à jour est enregistrée dans la table `public.books_valeurs` (fonction `books_valeur_enregistrer`, réservée au rôle admin) et prime sur la valeur écrite dans la page. Plus aucun script à lancer.

`generer_corriges_a_jour.py` ne sert plus qu'à **ajouter** une ligne, un document ou une formule. Prérequis : avoir exécuté le script SQL du 06/12/2026, qui crée la table.

**Encadré « Montants à vérifier avant chaque séance »** en tête des books, et note sur la diapositive 3 des synthèses Conso 4 et PP 2 : posés par `ajouter_alerte_books.py`. Le script ne pose pas l'encadré deux fois.
