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
