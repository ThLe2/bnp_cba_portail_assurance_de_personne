#!/usr/bin/env python3
"""Génère les pages « Corrigés à jour » des deux modules.

Les valeurs « dans le document » (b) ont été relevées dans les books et les
synthèses le 06/12/2026. Quand un book est corrigé, il n'y a plus rien à faire
ici : l'administrateur enregistre la nouvelle valeur depuis la console admin du
LMS (onglet « Books formateur »), dans la table public.books_valeurs, qui prime
sur la valeur b écrite ci-dessous.
Ce script ne sert plus qu'à ajouter une ligne, un document ou une formule.
"""
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent

GABARIT = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__MODULE__ &mdash; Corrig&eacute;s &agrave; jour &mdash; TMK Performances</title>
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="copyright" content="TMK Performances">
<style>
:root{--prune:#8C1E70;--prune-dark:#5E1349;--prune-light:#F4E6EE;
      --gris:#8A7A85;--trame:#E8DCE5;--fond:#FAF6F8;--ambre:#9A5B00;--ambre-l:#FFF4E0;--vert:#2E7D4F;--vert-l:#E8F5EC}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
  background:var(--fond);color:#3C3C3C;min-height:100vh;display:flex;flex-direction:column}
header{background:var(--prune-dark);color:#fff;border-bottom:3px solid var(--prune)}
header .barre{max-width:1120px;margin:0 auto;padding:12px 24px;display:flex;align-items:center;gap:16px}
header .wordmark{font-weight:700;letter-spacing:.5px;font-size:15px}
header .licence{margin-left:auto;font-size:11px;background:rgba(255,255,255,.12);
  border:1px solid rgba(255,255,255,.25);padding:4px 10px;border-radius:3px}
.hero{max-width:1120px;margin:0 auto;padding:30px 24px 6px;width:100%}
.retour{display:inline-block;font-size:12.5px;color:var(--prune);text-decoration:none;margin-bottom:14px;
  border:1px solid var(--trame);background:#fff;padding:6px 12px;border-radius:4px}
.retour:hover{background:var(--prune-light);border-color:var(--prune)}
.hero .sur{font-size:11px;letter-spacing:2.4px;text-transform:uppercase;color:var(--prune);font-weight:700}
.hero h1{font-size:28px;color:var(--prune-dark);margin:8px 0 10px;font-weight:700;letter-spacing:-.3px}
.hero p{color:var(--gris);font-size:14px;line-height:1.65;max-width:75ch}
.hero p+p{margin-top:8px}
main{flex:1;max-width:1120px;margin:0 auto;padding:18px 24px 40px;width:100%}
.outils{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:16px}
.outils label{font-size:13px;color:var(--prune-dark);display:flex;align-items:center;gap:7px;cursor:pointer}
.outils input{accent-color:var(--prune);width:16px;height:16px}
.outils button{margin-left:auto;border:1px solid var(--trame);background:#fff;color:var(--prune-dark);
  cursor:pointer;border-radius:4px;padding:8px 14px;font-size:12.5px;font-family:inherit}
.outils button:hover{background:var(--prune-light);border-color:var(--prune)}
.bilan{border-radius:6px;padding:14px 18px;font-size:14px;line-height:1.6;margin-bottom:18px;border:1px solid}
.bilan .compte{float:right;font-size:12px;opacity:.8;margin-left:12px}
.bilan .sous{font-size:12px;margin-top:6px;opacity:.9}
.bilan.attente{background:#fff;border-color:var(--trame);color:var(--gris)}
.bilan.ok{background:var(--vert-l);border-color:#BFDCC9;color:#1F5C39}
.bilan.ecart{background:var(--ambre-l);border-color:#F0D2A0;color:#6B3F00}
.doc{background:#fff;border:1px solid var(--trame);border-radius:6px;padding:16px 18px 10px;margin-bottom:16px;break-inside:avoid}
.doc-tete{display:flex;align-items:baseline;gap:12px;margin-bottom:8px}
.doc h2{font-size:16px;color:var(--prune-dark)}
.doc .ouvrir{margin-left:auto;font-size:12px;color:var(--prune);text-decoration:none;border:1px solid var(--trame);padding:4px 10px;border-radius:3px;white-space:nowrap}
.doc .ouvrir:hover{background:var(--prune-light);border-color:var(--prune)}
.doc-note{font-size:12.5px;color:var(--gris);margin:-2px 0 8px;line-height:1.55}
table{width:100%;border-collapse:collapse;font-size:13px;table-layout:fixed}
th:nth-child(1){width:24%}th:nth-child(3),th:nth-child(4){width:15%}th:nth-child(5){width:120px}
th{text-align:left;font-size:10px;letter-spacing:1.3px;text-transform:uppercase;color:var(--gris);
  font-weight:700;border-bottom:1px solid var(--trame);padding:6px 8px}
td{padding:7px 8px;border-bottom:1px solid #F1EAEF;vertical-align:top;line-height:1.45}
tr:last-child td{border-bottom:0}
td.ou{color:var(--prune-dark);font-weight:600}
.num{text-align:right;white-space:nowrap}
td.maj{font-weight:700;color:var(--prune-dark)}
tr.ecart td{background:var(--ambre-l)}
tr.ecart td.maj{color:var(--ambre)}
td.etat{width:118px;text-align:right}
.st{font-size:11.5px;font-weight:700;white-space:nowrap}
.st.ok{color:var(--vert)}
.st.ecart{color:var(--ambre)}
.att{color:var(--gris);font-weight:400}
.vide{background:#fff;border:1px dashed var(--trame);border-radius:6px;padding:22px;text-align:center;color:var(--gris);font-size:14px}
.avis{margin-top:22px;font-size:12px;color:var(--gris);background:#fff;
  border-left:3px solid var(--prune);padding:12px 16px;line-height:1.65;border-radius:0 4px 4px 0}
footer{background:#fff;border-top:1px solid var(--trame);padding:16px 24px;
  text-align:center;font-size:11px;color:var(--gris);line-height:1.6}
footer strong{color:var(--prune-dark)}
@media (max-width:720px){td.ou{width:auto}.bilan .compte{float:none;display:block;margin:4px 0 0}}
@media print{
  @page{size:A4 landscape;margin:12mm}
  body{background:#fff}
  header,.retour,.outils,.avis{display:none}
  .hero{padding-top:0}.hero h1{font-size:20px}
  .doc{border-color:#ccc;page-break-inside:avoid}
  tr.ecart td{background:#FFF4E0 !important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  footer{border:0}
}
</style>
</head>
<body>
<header><div class="barre">
  <span class="wordmark">TMK Performances</span>
  <span class="licence" id="licence"></span>
</div></header>

<div class="hero">
  <a class="retour" data-lien href="../">&larr; __MODULE__ &middot; espace formateur</a>
  <div class="sur">Espace formateur &middot; contr&ocirc;le avant s&eacute;ance <span class="tmkp-badge"></span></div>
  <h1>Corrig&eacute;s &agrave; jour</h1>
  <p>Les books et les supports donnent les montants calcul&eacute;s avec les param&egrave;tres en vigueur au moment o&ugrave; ils ont &eacute;t&eacute; r&eacute;dig&eacute;s. Cette page recalcule chacun de ces montants avec les param&egrave;tres actuels de la base TMK et signale ceux qui ont chang&eacute;.</p>
  <p>Consultez-la avant chaque s&eacute;ance. En cas d'&eacute;cart, annoncez la valeur &laquo;&nbsp;&agrave; jour&nbsp;&raquo;__PHRASE_CORRIGES__</p>
</div>

<main>
  <div class="outils">
    <label><input type="checkbox" id="seul-ecarts"> Afficher seulement les montants qui ont chang&eacute;</label>
    <button type="button" onclick="window.print()">Imprimer ou enregistrer en PDF</button>
  </div>
  <div id="bilan" class="bilan attente"><b>Calcul en cours&hellip;</b></div>
  <div id="caj"></div>
  <div class="avis">__AVIS__</div>
</main>

<footer>
  <strong>&copy; TMK Performances &mdash; tous droits r&eacute;serv&eacute;s.</strong><br>
  TMK Performances - N&deg; Siret : 49841924100027 - Code NAF : 8559A
</footer>

<script src="../../commun/tmk_parametres.js"></script>
<script src="../../commun/tmk_corriges_a_jour.js"></script>
<script>
const params = new URLSearchParams(location.search);
const nettoie = v => (v || "").replace(/[<>&"']/g, "").slice(0, 60).trim();
const formateur = nettoie(params.get("f")) || "Exemplaire non nominatif";
const session   = nettoie(params.get("s"));
document.getElementById("licence").textContent =
  "Accès remis à " + formateur + (session ? " — session " + session : "");
document.querySelectorAll("[data-lien]").forEach(a => a.setAttribute("href", a.getAttribute("href") + location.search));

const r2 = TMK_CAJ.r2;
__CONFIG__
TMK_CAJ.lancer(CONFIG);
</script>
</body>
</html>
"""

INDEX = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>TMK Performances &mdash; Redirection</title>
<meta name="robots" content="noindex, nofollow">
<script>location.replace("corriges_a_jour.html" + location.search);</script>
<meta http-equiv="refresh" content="0; url=corriges_a_jour.html">
<style>body{font-family:Helvetica,Arial,sans-serif;background:#FAF6F8;color:#3C3C3C;
display:flex;align-items:center;justify-content:center;height:100vh;margin:0}
.b{text-align:center}.b strong{color:#5E1349;display:block;margin-bottom:8px;letter-spacing:.5px}
.b a{color:#8C1E70}</style>
</head>
<body><div class="b"><strong>TMK Performances</strong>Redirection&hellip;
<p><a href="corriges_a_jour.html">Ouvrir le document</a></p></div></body>
</html>
"""

# ───────────────────────────────────────────── Consolidation des acquis
CONSO = r"""const CONFIG = {
 module: "bnp-cba-ap-conso", titre: "Consolidation des acquis — Assurance de personne",
 sources: {
  nadia:  {url:"../J1_s4_corrige_cas_1_nadia/Cas1_Nadia_formateur.html", mode:"calculs"},
  inval:  {url:"../J1_s5_corrige_cas_2_invalidite/Cas2_Invalidite_formateur.html", mode:"calculs"},
  suzanne:{url:"../J1_s6_corrige_cas_3_suzanne/Cas3_Parent_age_formateur.html", mode:"calculs"},
  delc:   {url:"../J4_s6_corrige_cas_3_gerer_et_suivre/Cas3_Delcourt_formateur.html", mode:"tmkp"}
 },
 docs: [
  {titre:"Journée 1 · Book du formateur", lien:"../J1_book_du_formateur/", lignes:[
   {ou:"Cas 1 — Nadia", d:"Jours indemnisés par la Sécurité sociale", b:18, f:"j", v:S=>S.nadia.jSecu},
   {ou:"Cas 1 — Nadia", d:"Indemnités de la Sécurité sociale", b:680.58, f:"e2", v:S=>S.nadia.ijss},
   {ou:"Cas 1 — Nadia", d:"Jours de complément employeur", b:14, f:"j", v:S=>S.nadia.jEmp},
   {ou:"Cas 1 — Nadia", d:"Complément employeur", b:436.66, f:"e2", v:S=>S.nadia.comp},
   {ou:"Cas 1 — Nadia", d:"Total perçu", b:1117.24, f:"e2", v:S=>S.nadia.total},
   {ou:"Cas 1 — Nadia", d:"Perte par rapport au salaire habituel", b:492.76, f:"e2", v:S=>S.nadia.perte},
   {ou:"Cas 2 — invalidité", d:"Pension d'invalidité mensuelle", b:1150, f:"e2", v:S=>S.inval.pensionMois},
   {ou:"Cas 2 — invalidité", d:"Reste à charge du mois", b:82.45, f:"e2", v:S=>S.inval.resteAvant},
   {ou:"Cas 2 — invalidité", d:"Dont part que personne ne rembourse", b:26, f:"e2", v:S=>S.inval.irreductible},
   {ou:"Cas 2 — invalidité", d:"Franchises du mois", b:20, f:"e", v:S=>S.inval.franchTot},
   {ou:"Cas 2 — invalidité", d:"Plafond annuel des franchises", b:70, f:"e", v:S=>S.P.sante_franchise_plafond_annuel},
   {ou:"Cas 2 — invalidité", d:"Durée pour atteindre le plafond", b:4, f:"m", v:S=>S.inval.moisPlafond},
   {ou:"Cas 3 — Suzanne", d:"Reste à charge, aides auditives de classe II", b:2320, f:"e2", v:S=>S.suzanne.solde2}
  ]},
  {titre:"Journée 4 · Book du formateur", lien:"../J4_book_du_formateur/", lignes:[
   {ou:"Cas 3 — arrêt de travail", d:"Indemnité journalière à 50 %, avant plafond", b:50.96, f:"e2", v:S=>S.delc.c3_ij_brute},
   {ou:"Cas 3 — arrêt de travail", d:"Indemnité journalière retenue (plafond)", b:42.97, f:"e2", v:S=>Math.min(S.delc.c3_ij_brute, S.delc.ij_mal_montant_max)},
   {ou:"Cas 3 — arrêt de travail", d:"Sécurité sociale", b:2449.29, f:"e2", v:S=>S.delc.c3_ss},
   {ou:"Cas 3 — arrêt de travail", d:"Employeur, première période", b:1500.90, f:"e2", v:S=>S.delc.c3_e1},
   {ou:"Cas 3 — arrêt de travail", d:"Employeur, seconde période", b:595.93, f:"e2", v:S=>S.delc.c3_e2},
   {ou:"Cas 3 — arrêt de travail", d:"Total perçu", b:4546.12, f:"e2", v:S=>S.delc.c3_tot},
   {ou:"Cas 3 — arrêt de travail", d:"Perte", b:1653.88, f:"e2", v:S=>S.delc.c3_perte},
   {ou:"Cas 3 — arrêt de travail", d:"Fin du maintien de salaire", b:67, f:"o", v:S=>S.delc.c3_fin_maintien},
   {ou:"Cas 3 — arrêt de travail", d:"Complément de la prévoyance, par jour", b:34.53, f:"e2", v:S=>S.delc.c3_prev},
   {ou:"Cas 3 — rachat de 8 000 €", d:"Impôt", b:74.41, f:"e2", v:S=>S.delc.c3_pfl},
   {ou:"Cas 3 — rachat de 8 000 €", d:"Prélèvements sociaux", b:99.99, f:"e2", v:S=>S.delc.c3_ps},
   {ou:"Cas 3 — rachat de 8 000 €", d:"Montant net", b:7825.60, f:"e2", v:S=>S.delc.c3_net},
   {ou:"Points de vigilance · Erreurs à laisser venir", d:"Plafond de l'indemnité journalière maladie", b:42.97, f:"e2", v:S=>S.P.ij_mal_montant_max},
   {ou:"Points de vigilance", d:"Prélèvements sociaux de l'assurance vie", b:0.172, f:"p1", v:S=>S.P.epargne_ps_taux_assurance_vie},
   {ou:"Points de vigilance", d:"Prélèvement forfaitaire", b:0.128, f:"p1", v:S=>S.P.av_taux_pfu_ir}
  ]},
  {titre:"Journée 4 · S8 · Synthèse et clôture du module", lien:"../J4_s8_synthese_et_cloture_du_module/", lignes:[
   {ou:"Diapositive 3", d:"50 % du salaire journalier", b:50.96, f:"e2", v:S=>S.delc.c3_ij_brute},
   {ou:"Diapositive 3", d:"Indemnité après plafond", b:42.97, f:"e2", v:S=>Math.min(S.delc.c3_ij_brute, S.delc.ij_mal_montant_max)}
  ]}
 ]
};"""

CONSO_AVIS = ("Les journ&eacute;es 2 et 3 n'ont pas de book et leurs supports ne donnent aucun montant de cas : "
              "tout est dans les corrig&eacute;s en ligne, qui se recalculent seuls. Les valeurs &laquo;&nbsp;&agrave; jour&nbsp;&raquo; "
              "des cas reprennent les calculs de ces corrig&eacute;s, avec les m&ecirc;mes formules.")

# ───────────────────────────────────────────── Pratique pro
PP = r"""const P = S => S.P;
const pfu = S => S.P.av_taux_pfu_ir, psav = S => S.P.epargne_ps_taux_assurance_vie, psg = S => S.P.epargne_ps_taux_general;
/* PP1 · S1 : dermatologue secteur 1, hors parcours */
const am_derm = S => r2(S.P.sante_br_specialiste_s1*S.P.sante_taux_consultation_parcours - S.P.sante_majoration_tm_hors_parcours - S.P.sante_participation_forfaitaire);
const tm_derm = S => r2(S.P.sante_br_specialiste_s1*(1 - S.P.sante_taux_consultation_parcours));
/* PP1 · S2 : monture et deux verres simples, garantie Opale de 150 € au total */
const am_opt = S => r2((S.P.sante_optique_br_monture + 2*S.P.sante_optique_br_verre_simple_foyer)*S.P.sante_taux_optique_appareillage);
/* PP1 · P1 : arrêt maladie, 2 200 € brut */
const sjb = S => r2(2200*3/S.P.ij_mal_diviseur);
const ij  = S => Math.min(r2(2200*3/S.P.ij_mal_diviseur*S.P.ij_mal_taux), S.P.ij_mal_montant_max);
/* PP2 · E2 : 12 000 € un an, LDDS contre livret Opale Plus à 2,20 % */
const opale_net = S => r2(12000*0.022*(1 - (pfu(S) + psg(S))));
/* PP2 · E3 : rachat de 10 000 € sur 46 000 € dont 6 000 € de gains */
const g_e3 = r2(10000*6000/46000);
/* PP2 · N3 : rachat sur 62 000 € dont 12 000 € de gains, 8 ans dans deux mois */
const g_n3 = 4838.71;
/* PP4 · rachats */
const g_d1 = r2(3000*110/8110), g_d3 = r2(5000*600/45600), g_d5 = r2(20000*750/60750);
/* PP3 · C3 : couronne, base 120 €, garantie 250 % de la base, facture 850 € */
const brc = S => S.P.sante_dentaire_br_couronne, ss_c = S => r2(S.P.sante_dentaire_br_couronne*S.P.sante_taux_dentaire);

const CONFIG = {
 module: "bnp-cba-ap-pratique-pro", titre: "Pratique professionnelle RC — Assurance de personne",
 sources: {},
 docs: [
  {titre:"Journée 1 · Book du formateur", lien:"../J1_book_du_formateur/", lignes:[
   {ou:"S1 · M. Morel", d:"Consultation du dermatologue (base de remboursement)", b:31.5, f:"e2", v:S=>S.P.sante_br_specialiste_s1},
   {ou:"S1 · M. Morel", d:"Versé par la Sécurité sociale", b:9.45, f:"e2", v:am_derm},
   {ou:"S1 · M. Morel", d:"Versé par Opale", b:9.45, f:"e2", v:tm_derm},
   {ou:"S1 · M. Morel", d:"Reste à la charge du client", b:12.6, f:"e2", v:S=>r2(S.P.sante_br_specialiste_s1 - am_derm(S) - tm_derm(S))},
   {ou:"S1 · M. Morel", d:"Majoration hors parcours", b:10.6, f:"e2", v:S=>S.P.sante_majoration_tm_hors_parcours},
   {ou:"S1 · M. Morel", d:"Participation forfaitaire", b:2, f:"e", v:S=>S.P.sante_participation_forfaitaire},
   {ou:"S2 · Mme Dubois", d:"Remboursement de la Sécurité sociale", b:2.78, f:"e2", v:am_opt},
   {ou:"S2 · Mme Dubois", d:"Remboursement d'Opale (150 € au total)", b:147.22, f:"e2", v:S=>r2(150 - am_opt(S))},
   {ou:"S4 · Mme Perret", d:"Franchises sur 4 boîtes de médicaments", b:4, f:"e", v:S=>4*S.P.sante_franchise_medicament},
   {ou:"S4 · Mme Perret", d:"Franchises sur 8 séances de kinésithérapie", b:8, f:"e", v:S=>8*S.P.sante_franchise_acte_paramedical},
   {ou:"S4 · Mme Perret", d:"Franchises du mois", b:12, f:"e", v:S=>4*S.P.sante_franchise_medicament + 8*S.P.sante_franchise_acte_paramedical},
   {ou:"S4 · Mme Perret", d:"Plafond annuel des franchises", b:70, f:"e", v:S=>S.P.sante_franchise_plafond_annuel},
   {ou:"P1 · M. Benali", d:"Salaire journalier de base", b:72.33, f:"e2", v:sjb},
   {ou:"P1 · M. Benali", d:"Indemnité journalière brute", b:36.16, f:"e2", v:ij},
   {ou:"P1 · M. Benali", d:"Indemnités versées à partir du", b:4, f:"o", v:S=>S.P.ij_mal_carence + 1},
   {ou:"P1 · M. Benali", d:"Carence avant le complément employeur", b:7, f:"j", v:S=>S.P.mens_carence_maladie}
  ]},
  {titre:"Journée 2 · Book du formateur", lien:"../J2_book_du_formateur/", lignes:[
   {ou:"E1 · M. Mercier", d:"Taux du livret A", b:0.017, f:"p2", v:S=>S.P.arbitrage_taux_livret_a},
   {ou:"E1 · M. Mercier", d:"Taux du LDDS", b:0.017, f:"p2", v:S=>S.P.arbitrage_taux_ldds},
   {ou:"E1 · M. Mercier", d:"Plafond du LDDS", b:12000, f:"e", v:S=>S.P.ldds_plafond},
   {ou:"E1 · M. Mercier", d:"Plafond du livret A", b:22950, f:"e", v:S=>S.P.livret_a_plafond},
   {ou:"E2 · Mme Haddad", d:"Intérêts du LDDS sur 12 000 €", b:204, f:"e2", v:S=>r2(12000*S.P.arbitrage_taux_ldds)},
   {ou:"E2 · Mme Haddad", d:"Prélèvement forfaitaire et prélèvements sociaux", b:0.314, f:"p1", v:S=>pfu(S) + psg(S)},
   {ou:"E2 · Mme Haddad", d:"Intérêts nets du livret à 2,20 %", b:181.10, f:"e2", v:opale_net},
   {ou:"E2 · Mme Haddad", d:"Rendement net du livret à 2,20 %", b:0.0151, f:"p2", v:S=>opale_net(S)/12000},
   {ou:"E2 · Mme Haddad", d:"Écart en faveur du LDDS", b:22.90, f:"e2", v:S=>r2(12000*S.P.arbitrage_taux_ldds - opale_net(S))},
   {ou:"E3 · M. Renard", d:"Impôt sur les gains", b:166.96, f:"e2", v:S=>r2(g_e3*pfu(S))},
   {ou:"E3 · M. Renard", d:"Prélèvements sociaux sur les gains", b:224.35, f:"e2", v:S=>r2(g_e3*psav(S))},
   {ou:"E3 · M. Renard", d:"Total prélevé", b:391.31, f:"e2", v:S=>r2(r2(g_e3*pfu(S)) + r2(g_e3*psav(S)))},
   {ou:"E3 · M. Renard", d:"Net perçu", b:9608.69, f:"e2", v:S=>r2(10000 - r2(g_e3*pfu(S)) - r2(g_e3*psav(S)))},
   {ou:"E3 · M. Renard", d:"Taux des prélèvements sociaux de l'assurance vie", b:0.172, f:"p1", v:psav},
   {ou:"E3 · M. Renard", d:"Taux du prélèvement forfaitaire", b:0.128, f:"p1", v:pfu},
   {ou:"T3 · Mme Petit", d:"Réversion du régime de base, sur une pension de 1 200 €", b:648, f:"e", v:S=>r2(1200*S.P.reversion_taux)},
   {ou:"T3 · Mme Petit", d:"Réversion complémentaire, sur une pension de 700 €", b:420, f:"e", v:S=>r2(700*S.P.reversion_comp_taux)},
   {ou:"T3 · Mme Petit", d:"Total mensuel", b:1068, f:"e", v:S=>r2(1200*S.P.reversion_taux + 700*S.P.reversion_comp_taux)},
   {ou:"T4 · M. Morin", d:"Âge limite de déduction des versements PER", b:70, f:"a", v:S=>S.P.per_age_limite_deduction},
   {ou:"T4 · M. Morin", d:"Abattement par bénéficiaire en assurance vie", b:152500, f:"e", v:S=>S.P.av_990i_abattement_beneficiaire},
   {ou:"N3 · Mme Roussel", d:"Rachat total aujourd'hui : impôt", b:1536, f:"e0", v:S=>12000*pfu(S)},
   {ou:"N3 · Mme Roussel", d:"Rachat total : prélèvements sociaux", b:2064, f:"e0", v:S=>12000*psav(S)},
   {ou:"N3 · Mme Roussel", d:"Rachat total dans deux mois : impôt", b:555, f:"e0", v:S=>(12000 - S.P.av_abattement_annuel_seul)*S.P.av_taux_reduit},
   {ou:"N3 · Mme Roussel", d:"Économie en attendant deux mois", b:981, f:"e0", v:S=>Math.round(12000*pfu(S)) - Math.round((12000 - S.P.av_abattement_annuel_seul)*S.P.av_taux_reduit)},
   {ou:"N3 · Mme Roussel", d:"Rachat partiel dans deux mois : impôt", b:17.90, f:"e2", v:S=>r2(Math.max(0, g_n3 - S.P.av_abattement_annuel_seul)*S.P.av_taux_reduit)},
   {ou:"N3 · Mme Roussel", d:"Rachat partiel : prélèvements sociaux", b:832.26, f:"e2", v:S=>r2(g_n3*psav(S))},
   {ou:"N3 · Mme Roussel", d:"Rachat partiel aujourd'hui : impôt", b:619.35, f:"e2", v:S=>r2(g_n3*pfu(S))},
   {ou:"N3 · Mme Roussel", d:"Abattement annuel après huit ans", b:4600, f:"e", v:S=>S.P.av_abattement_annuel_seul}
  ]},
  {titre:"Journée 2 · S8 · Synthèse", lien:"../J2_s8_synthese/", lignes:[
   {ou:"Diapositive 3", d:"Intérêts nets du LDDS sur 12 000 €", b:204, f:"e0", v:S=>12000*S.P.arbitrage_taux_ldds},
   {ou:"Diapositive 3", d:"Intérêts nets du livret à 2,20 %", b:181, f:"e0", v:opale_net},
   {ou:"Diapositive 3", d:"Prélevé sur un rachat de 10 000 €", b:391, f:"e0", v:S=>r2(g_e3*pfu(S)) + r2(g_e3*psav(S))}
  ]},
  {titre:"Journée 3 · Book du formateur", lien:"../J3_book_du_formateur/", lignes:[
   {ou:"A4 · Mme André", d:"Plafond du livret A", b:22950, f:"e", v:S=>S.P.livret_a_plafond},
   {ou:"C3 · M. Gauthier", d:"Base de remboursement d'une couronne", b:120, f:"e", v:brc},
   {ou:"C3 · M. Gauthier", d:"Versé par la Sécurité sociale", b:72, f:"e", v:ss_c},
   {ou:"C3 · M. Gauthier", d:"Versé par Opale (250 % de la base au total)", b:228, f:"e", v:S=>r2(2.5*brc(S) - ss_c(S))},
   {ou:"C3 · M. Gauthier", d:"Reste à charge sur 850 €", b:550, f:"e", v:S=>r2(850 - 2.5*brc(S))}
  ]},
  {titre:"Journée 4 · Book du formateur", lien:"../J4_book_du_formateur/", lignes:[
   {ou:"Arrêt de travail", d:"Carence de la Sécurité sociale", b:3, f:"j", v:S=>S.P.ij_mal_carence},
   {ou:"Arrêt de travail", d:"Carence avant le maintien de salaire", b:7, f:"j", v:S=>S.P.mens_carence_maladie},
   {ou:"Rachat · dossier 1", d:"Impôt", b:5.21, f:"e2", v:S=>r2(g_d1*pfu(S))},
   {ou:"Rachat · dossier 1", d:"Prélèvements sociaux", b:7.00, f:"e2", v:S=>r2(g_d1*psav(S))},
   {ou:"Rachat · dossier 1", d:"Total prélevé", b:12.21, f:"e2", v:S=>r2(r2(g_d1*pfu(S)) + r2(g_d1*psav(S)))},
   {ou:"Rachat · dossier 3", d:"Total prélevé", b:19.74, f:"e2", v:S=>r2(g_d3*(pfu(S) + psav(S)))},
   {ou:"Rachat · dossier 5", d:"Impôt", b:31.60, f:"e2", v:S=>r2(g_d5*pfu(S))},
   {ou:"Rachat · dossier 5", d:"Prélèvements sociaux", b:42.47, f:"e2", v:S=>r2(g_d5*psav(S))},
   {ou:"Rachat · dossier 5", d:"Total prélevé", b:74.07, f:"e2", v:S=>r2(r2(g_d5*pfu(S)) + r2(g_d5*psav(S)))},
   {ou:"Rachat · dossier 5", d:"Net perçu", b:19925.93, f:"e2", v:S=>r2(20000 - r2(g_d5*pfu(S)) - r2(g_d5*psav(S)))},
   {ou:"Rachat · dossier 5", d:"Livret A et LDDS au plafond", b:34950, f:"e", v:S=>S.P.livret_a_plafond + S.P.ldds_plafond}
  ]}
 ]
};"""

PP_AVIS = ("Les montants fixés par les contrats fictifs (Opale, garanties, primes) ou donnés par le client ne d&eacute;pendent "
           "d'aucun param&egrave;tre et n'apparaissent pas ici. Seuls figurent les montants qui d&eacute;pendent des taux, plafonds "
           "et montants r&eacute;glementaires.")

def ecrire(module_dir, titre, phrase, config, avis):
    d = RACINE / module_dir / "corriges_a_jour"
    d.mkdir(exist_ok=True)
    html = (GABARIT.replace("__MODULE__", titre).replace("__PHRASE_CORRIGES__", phrase)
            .replace("__CONFIG__", config).replace("__AVIS__", avis))
    (d / "corriges_a_jour.html").write_text(html, encoding="utf-8")
    (d / "index.html").write_text(INDEX, encoding="utf-8")
    print("écrit", d)

ecrire("Conso_des_acquis", "Consolidation des acquis — Assurance de personne",
       ", pas celle du document&nbsp;: c'est elle que donnent les corrig&eacute;s en ligne des cas.", CONSO, CONSO_AVIS)
ecrire("Pratique_pro", "Pratique professionnelle RC — Assurance de personne",
       ", pas celle du document.", PP, PP_AVIS)
