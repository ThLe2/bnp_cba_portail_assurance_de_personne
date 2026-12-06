/* ==========================================================================
   TMK Performances — Paramètres réglementaires en direct
   Une seule source : les tables parametres_* de Supabase (projet LMS).
   Chaque page qui inclut ce fichier lit les valeurs à l'ouverture.
   Si la base ne répond pas, les valeurs de secours ci-dessous servent
   (instantané du 2026-12-06 — à régénérer avec commun/maj_secours.py).

   Dans un texte :  {{cle}}  {{cle|eur}}  {{cle|eur2}}  {{cle|pct}}
                    {{cle|nb}}  {{cle|date}}  {{=expression|eur}}
   Une expression lit les valeurs par P.cle, ex. {{=P.sante_br_generaliste_s1*P.sante_taux_consultation_parcours|eur2}}
   ========================================================================== */
(function(){
"use strict";
var SB_URL = "https://ibkvyjlglwufxvzxnysa.supabase.co";
var SB_KEY = "sb_publishable_xUfZHSOHf4TnBRRyzU_qJA_TcXIMSKX";
var TABLES = ["parametres_prevoyance","parametres_sante","parametres_epargne","parametres_parcours"];
var SECOURS = {"age_taux_plein_automatique":[67.0,""],"apa_age_min":[60.0,"2026-01-01"],"apa_plafond_gir1":[2080.33,"2026-01-01"],"apa_plafond_gir2":[1682.3,"2026-01-01"],"apa_plafond_gir3":[1215.99,"2026-01-01"],"apa_plafond_gir4":[811.52,"2026-01-01"],"apa_seuil_versement":[36.06,"2026-01-01"],"apa_urgence_coef":[0.5,"2026-01-01"],"arbitrage_taux_cel":[0.01,"2026-08-01"],"arbitrage_taux_fonds_euros":[0.025,""],"arbitrage_taux_ldds":[0.017,"2026-08-01"],"arbitrage_taux_lep":[0.025,"2026-08-01"],"arbitrage_taux_livret_a":[0.017,"2026-08-01"],"arbitrage_taux_livret_fiscalise":[0.02,""],"at_carence":[0.0,"2026-01-01"],"at_coef_gain_net":[0.79,"2026-01-01"],"at_diviseur_sjr":[30.42,"2026-01-01"],"at_ij_max_1_28":[240.49,"2026-01-01"],"at_ij_max_1_28_reforme":[65.17,"2026-11-01"],"at_ij_max_29":[320.66,"2026-01-01"],"at_ij_max_29_reforme":[86.89,"2026-11-01"],"at_jours_periode1":[28.0,"2026-01-01"],"at_rente_conjoint":[0.4,"2026-01-01"],"at_rente_orphelin":[0.25,"2026-01-01"],"at_rente_orphelin_double":[0.3,"2026-01-01"],"at_rente_orphelin_sup":[0.2,"2026-01-01"],"at_sjr_plafond":[400.82,"2026-01-01"],"at_sjr_plafond_reforme":[108.62,"2026-11-01"],"at_taux1":[0.6,"2026-01-01"],"at_taux2":[0.8,"2026-01-01"],"av_757b_abattement_global":[30500.0,""],"av_757b_age_pivot":[70.0,""],"av_990i_abattement_beneficiaire":[152500.0,""],"av_990i_seuil_taux_2":[700000.0,""],"av_990i_taux_1":[0.2,""],"av_990i_taux_2":[0.3125,""],"av_abattement_annuel_couple":[9200.0,""],"av_abattement_annuel_seul":[4600.0,""],"av_credit_impot_max_couple":[690.0,""],"av_credit_impot_max_seul":[345.0,""],"av_delai_renonciation_jours":[30.0,""],"av_duree_seuil_annees":[8.0,""],"av_pfl_4_a_8_ans":[0.15,""],"av_pfl_apres_8_ans":[0.075,""],"av_pfl_moins_4_ans":[0.35,""],"av_seuil_versements":[150000.0,""],"av_seuil_versements_couple":[300000.0,""],"av_taux_pfu_ir":[0.128,""],"av_taux_reduit":[0.075,""],"cel_depot_ouverture":[300.0,""],"cel_fiscalite_ir_annee":[2018.0,"2018-01-01"],"cel_plafond":[15300.0,""],"cel_versement_min":[75.0,""],"coeff_net_vers_brut":[0.77,""],"deces_capital_forfait":[4009.0,"2026-04-01"],"decote_point_par_trimestre":[0.00625,""],"decote_trimestres_max":[20.0,""],"duree_cotisation_annees":[43.0,""],"duree_cotisation_trimestres":[172.0,""],"epargne_crds_taux":[0.005,""],"epargne_csg_deductible_taux":[0.068,"2026-01-01"],"epargne_csg_taux":[0.106,"2026-01-01"],"epargne_dispense_acompte_rfr_couple":[50000.0,"2026-01-01"],"epargne_dispense_acompte_rfr_seul":[25000.0,"2026-01-01"],"epargne_pfu_taux_ir":[0.128,""],"epargne_prelevement_solidarite":[0.075,""],"epargne_ps_taux_assurance_vie":[0.172,""],"epargne_ps_taux_general":[0.186,"2026-01-01"],"garantie_depots_plafond":[100000.0,""],"ij_mal_carence":[3.0,"2025-04-01"],"ij_mal_coef_plafond":[1.4,"2025-04-01"],"ij_mal_diviseur":[91.25,"2025-04-01"],"ij_mal_duree_max":[360.0,"2026-01-01"],"ij_mal_montant_max":[42.97,"2026-07-01"],"ij_mal_plafond_salaire":[2613.83,"2026-07-01"],"ij_mal_taux":[0.5,"2025-04-01"],"interets_capitalisation_mois":[12.0,""],"interets_quinzaines_par_an":[24.0,""],"inv_cat3_max":[3300.94,"2026-01-01"],"inv_cat3_min":[1636.75,"2026-01-01"],"inv_mtp":[1298.44,"2026-01-01"],"inv_mtp_taux":[0.4,"2026-01-01"],"inv_pension_max_cat1":[1201.5,"2026-01-01"],"inv_pension_max_cat2":[2002.5,"2026-01-01"],"inv_pension_min":[338.31,"2026-01-01"],"inv_sam_annees":[10.0,"2026-01-01"],"inv_taux_cat1":[0.3,"2026-01-01"],"inv_taux_cat2":[0.5,"2026-01-01"],"ldds_depot_ouverture":[15.0,""],"ldds_plafond":[12000.0,""],"lep_depot_ouverture":[30.0,""],"lep_plafond":[10000.0,""],"lep_taux_formule":[0.019,"2026-08-01"],"livret_a_amende_seuil_min":[50.0,""],"livret_a_amende_taux":[0.02,""],"livret_a_depot_ouverture":[1.5,""],"livret_a_plafond":[22950.0,"2013-01-01"],"livret_a_taux_precedent":[0.015,"2026-02-01"],"livret_jeune_age_max":[25.0,""],"livret_jeune_age_min":[12.0,""],"livret_jeune_depot_ouverture":[10.0,""],"livret_jeune_plafond":[1600.0,""],"livret_jeune_taux_plancher":[0.017,"2026-08-01"],"mens_anciennete_min":[1.0,"1978-01-19"],"mens_annees_par_palier":[5.0,"2026-01-01"],"mens_bonus_jours_par_palier":[10.0,"2026-01-01"],"mens_carence_atmp":[0.0,"1978-01-19"],"mens_carence_maladie":[7.0,"2008-06-25"],"mens_duree_max_periode":[90.0,"2026-01-01"],"mens_duree_periode1":[30.0,"2026-01-01"],"mens_duree_periode2":[30.0,"2026-01-01"],"mens_taux1":[0.9,"1978-01-19"],"mens_taux2":[0.6666,"1978-01-19"],"pass":[48060.0,"2026-01-01"],"peac_age_cloture":[30.0,"2026-08-15"],"peac_age_max_souscription":[21.0,"2026-08-15"],"peac_duree_blocage_min":[5.0,"2026-08-15"],"peac_plafond":[22950.0,"2026-08-15"],"pel_duree_max_annees":[10.0,""],"pel_duree_min_annees":[4.0,""],"pel_duree_plan_max_annees":[15.0,"2011-03-01"],"pel_fiscalite_ir_annee":[2018.0,"2018-01-01"],"pel_plafond":[61200.0,""],"pel_taux_2016_2022":[0.01,"2016-08-01"],"pel_taux_2023":[0.02,"2023-01-01"],"pel_taux_2024":[0.0225,"2024-01-01"],"pel_taux_2025":[0.0175,"2025-01-01"],"pel_taux_2026":[0.02,"2026-01-01"],"pel_taux_plans_depuis_2024":[0.0225,"2026-08-15"],"pel_taux_pret_2026":[0.032,"2026-01-01"],"pel_versement_annuel_min":[540.0,""],"pel_versement_initial_min":[225.0,""],"pel_versement_mensuel_min":[45.0,""],"pel_versement_semestriel_min":[270.0,""],"pel_versement_trimestriel_min":[135.0,""],"pension_orphelin_plancher":[108.57,"2026-01-01"],"pension_orphelin_taux":[0.54,"2026-01-01"],"per_990i_abattement":[152500.0,""],"per_age_limite_deduction":[70.0,"2026-01-01"],"per_plafond_coef_pass":[8.0,""],"per_plancher_coef_pass":[0.1,""],"per_ps_rente":[0.101,""],"per_ps_rente_taux_plein":[0.091,""],"per_ps_sortie":[0.186,"2026-01-01"],"per_report_plafond_annees":[5.0,"2026-01-01"],"per_report_plafond_annees_anterieur":[3.0,""],"per_rvtg_abattement":[0.1,""],"per_rvtg_abattement_max":[4439.0,"2026-01-01"],"per_rvtg_abattement_min":[454.0,"2026-01-01"],"per_taux_deduction":[0.1,""],"per_tns_borne_sup_pass":[8.0,""],"per_tns_taux_1":[0.1,""],"per_tns_taux_2":[0.15,""],"pmss":[4005.0,"2026-01-01"],"quinzaine_1_debut":[1.0,""],"quinzaine_1_fin":[15.0,""],"quinzaine_2_debut":[16.0,""],"reversion_age_min":[55.0,"2026-01-01"],"reversion_base_age_min":[55.0,""],"reversion_base_plafond_couple":[40002.56,"2026-01-01"],"reversion_base_plafond_seul":[25001.6,"2026-01-01"],"reversion_base_taux":[0.54,""],"reversion_comp_age_min":[55.0,""],"reversion_comp_taux":[0.6,""],"reversion_plafond_couple":[40002.56,"2026-01-01"],"reversion_plafond_seul":[25001.6,"2026-01-01"],"reversion_taux":[0.54,"2026-01-01"],"rvto_abattement_50_59":[0.5,""],"rvto_abattement_60_69":[0.6,""],"rvto_abattement_70_plus":[0.7,""],"rvto_abattement_moins_50":[0.3,""],"rvto_fraction_imposable_50_59":[0.5,""],"rvto_fraction_imposable_60_69":[0.4,""],"rvto_fraction_imposable_70_plus":[0.3,""],"rvto_fraction_imposable_moins_50":[0.7,""],"rvto_ps_taux":[0.186,"2026-01-01"],"salaire_reference_point":[20.1877,"2026-01-01"],"sante_audio_br_classe1_2_20ans_plus":[400.0,"2026-07-29"],"sante_audio_br_classe1_2_moins_20ans":[1400.0,"2026-07-29"],"sante_audio_plv_classe1_20ans_plus":[950.0,"2026-07-29"],"sante_audio_plv_classe1_moins_20ans":[1400.0,"2026-07-29"],"sante_br_apc":[55.0,"2026-07-29"],"sante_br_generaliste_non_optam":[23.0,"2026-07-29"],"sante_br_generaliste_optam":[30.0,"2024-12-22"],"sante_br_generaliste_s1":[30.0,"2024-12-22"],"sante_br_psychiatre_non_optam":[42.5,"2026-01-01"],"sante_br_psychiatre_s1":[57.0,"2026-01-01"],"sante_br_seance_kine":[16.58,"2026-07-29"],"sante_br_specialiste_non_optam":[23.0,"2026-07-29"],"sante_br_specialiste_optam":[31.5,"2026-01-01"],"sante_br_specialiste_s1":[31.5,"2026-01-01"],"sante_br_teleconsultation":[25.0,"2026-07-29"],"sante_dentaire_br_couronne":[120.0,"2026-07-29"],"sante_dentaire_plv_couronne_ceramo_metallique":[515.0,"2026-07-29"],"sante_dentaire_plv_couronne_metallique":[299.0,"2026-07-29"],"sante_dentaire_plv_couronne_zircone":[453.0,"2026-07-29"],"sante_dentaire_prix_moyen_avant_reforme":[550.0,"2026-07-29"],"sante_dentaire_rac_moyen_avant_reforme":[195.0,"2026-07-29"],"sante_forfait_journalier_hospitalier":[23.0,"2026-03-01"],"sante_forfait_journalier_hospitalier_psy":[17.0,"2026-03-01"],"sante_forfait_patient_urgences":[23.0,"2026-03-01"],"sante_fpu_minore":[9.96,"2026-03-01"],"sante_franchise_acte_paramedical":[1.0,"2024-03-31"],"sante_franchise_medicament":[1.0,"2024-03-31"],"sante_franchise_plafond_annuel":[70.0,"2026-10-01"],"sante_franchise_plafond_jour_paramedical":[4.0,"2026-07-29"],"sante_franchise_plafond_jour_transport":[8.0,"2026-07-29"],"sante_franchise_transport":[4.0,"2024-03-31"],"sante_honoraire_ex_generaliste_non_optam":[40.0,"2026-07-29"],"sante_honoraire_ex_generaliste_optam":[35.0,"2026-07-29"],"sante_honoraire_ex_generaliste_s3":[50.0,"2026-07-29"],"sante_honoraire_ex_specialiste_non_optam":[75.0,"2026-07-29"],"sante_honoraire_ex_specialiste_optam":[55.0,"2026-07-29"],"sante_honoraire_ex_specialiste_s3":[90.0,"2026-07-29"],"sante_hors_parcours_majoration_points":[0.4,"2006-01-01"],"sante_majoration_tm_hors_parcours":[10.6,"2013-11-01"],"sante_optique_br_monture":[0.05,"2026-07-29"],"sante_optique_br_monture_100_sante":[9.0,"2020-01-01"],"sante_optique_br_verre_simple_100_sante":[12.75,"2020-01-01"],"sante_optique_br_verre_simple_foyer":[2.29,"2026-07-29"],"sante_optique_plv_equipement_complexe_max":[370.0,"2026-07-29"],"sante_optique_plv_equipement_complexe_min":[180.0,"2026-07-29"],"sante_optique_plv_equipement_simple_max":[265.0,"2026-07-29"],"sante_optique_plv_equipement_simple_min":[95.0,"2026-07-29"],"sante_optique_plv_monture_100_sante":[30.0,"2026-07-29"],"sante_participation_actes_lourds":[32.0,"2026-04-01"],"sante_participation_forfaitaire":[2.0,"2024-05-15"],"sante_pf_plafond_annuel":[70.0,"2026-10-01"],"sante_pf_plafond_jour":[8.0,"2024-05-15"],"sante_psychiatrie_acces_direct_age_max":[25.0,"2006-01-01"],"sante_psychiatrie_acces_direct_age_min":[16.0,"2006-01-01"],"sante_seuil_actes_lourds":[120.0,"2026-07-29"],"sante_tarif_autorite_generaliste":[0.61,"2026-07-29"],"sante_tarif_autorite_specialiste":[1.22,"2026-07-29"],"sante_taux_aide_auditive":[0.6,"2026-07-29"],"sante_taux_analyses_labo":[0.6,"2026-07-29"],"sante_taux_auxiliaires_medicaux":[0.6,"2026-07-29"],"sante_taux_consultation_hors_parcours_non_optam":[0.3,"2006-01-01"],"sante_taux_consultation_parcours":[0.7,"2026-07-29"],"sante_taux_dentaire":[0.6,"2023-10-15"],"sante_taux_hospitalisation_actes_lourds":[1.0,"2026-07-29"],"sante_taux_hospitalisation_sejour":[0.8,"2026-07-29"],"sante_taux_medicament_irremplacable":[1.0,"2026-07-29"],"sante_taux_medicament_smr_faible":[0.15,"2026-07-29"],"sante_taux_medicament_smr_majeur":[0.65,"2026-07-29"],"sante_taux_medicament_smr_modere":[0.3,"2026-07-29"],"sante_taux_optique_appareillage":[0.6,"2026-07-29"],"sante_taux_transport":[0.65,"2026-07-29"],"sante_valeur_lettre_cle_amk":[2.21,"2026-07-29"],"smic_horaire":[12.51,"2026-12-01"],"smic_horaire_1er_janvier":[12.02,"2026-01-01"],"smic_mensuel":[1897.35,"2026-12-01"],"smic_mensuel_brut":[1897.35,""],"surcote_taux_par_trimestre":[0.0125,""],"taux_plancher_base":[0.375,""],"taux_plein_base":[0.5,""],"valeur_point_agirc_arrco":[1.4587,"2026-11-01"],"veuvage_age_max":[55.0,"2026-01-01"],"veuvage_duree_max":[24.0,"2026-01-01"],"veuvage_montant":[719.58,"2026-01-01"],"veuvage_plafond":[899.48,"2026-01-01"]};
var SECOURS_DATE = "2026-12-06";

var P = {}, D = {};
Object.keys(SECOURS).forEach(function(k){ P[k] = SECOURS[k][0]; D[k] = SECOURS[k][1]; });

function nb(v, dec){
  return Number(v).toLocaleString("fr-FR",{minimumFractionDigits:dec,maximumFractionDigits:dec}).replace(/ /g," ");
}
function decs(v){ var s = String(Math.round(v*1e6)/1e6); var i = s.indexOf("."); return i<0 ? 0 : s.length-i-1; }
var FMT = {
  eur:  function(v){ return (Math.abs(v - Math.round(v)) < 0.005 ? nb(v,0) : nb(v,2)) + " €"; },
  eur2: function(v){ return nb(v,2) + " €"; },
  eur0: function(v){ return nb(Math.round(v),0) + "\u00a0€"; },
  pct:  function(v){ var x = Math.round(v*100*1000)/1000; return nb(x, Math.min(decs(x),3)) + " %"; },
  nb:   function(v){ return nb(v, Math.min(decs(v),4)); },
  brut: function(v){ return String(v); },
  date: function(v,k){ var d = D[k]||""; if(!d) return ""; var p=d.split("-"); return p[2]+"/"+p[1]+"/"+p[0]; }
};
function evaluer(expr){
  try { return Function("P","Math","return (" + expr + ");")(P, Math); }
  catch(e){ console.warn("TMKP expression", expr, e); return NaN; }
}
function tpl(str){
  if(typeof str !== "string" || str.indexOf("{{") < 0) return str;
  return str.replace(/\{\{\s*(=?)([^}|]+?)\s*(?:\|\s*([a-z0-9]+)\s*)?\}\}/g, function(m, eq, cle, f){
    var v, k = cle.trim();
    if(eq){ v = evaluer(k); k = null; }
    else { if(!(k in P)){ console.warn("TMKP clé inconnue", k); return m; } v = P[k]; }
    f = f || "nb";
    if(v === null || v === undefined || (typeof v === "number" && isNaN(v))) return m;
    return (FMT[f] || FMT.nb)(v, k);
  });
}
function appliquer(o){
  if(typeof o === "string") return tpl(o);
  if(Array.isArray(o)){ for(var i=0;i<o.length;i++) o[i] = appliquer(o[i]); return o; }
  if(o && typeof o === "object"){ Object.keys(o).forEach(function(k){ o[k] = appliquer(o[k]); }); return o; }
  return o;
}
function appliquerDOM(root){
  root = root || document.body; if(!root) return;
  var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, liste = [];
  while((n = w.nextNode())) if(n.nodeValue.indexOf("{{") >= 0) liste.push(n);
  liste.forEach(function(t){ t.nodeValue = tpl(t.nodeValue); });
  root.querySelectorAll("[data-tpl]").forEach(function(e){ e.innerHTML = tpl(e.getAttribute("data-tpl")); });
  root.querySelectorAll("[value*='{{'],[placeholder*='{{'],[title*='{{']").forEach(function(e){
    ["value","placeholder","title"].forEach(function(a){ var v=e.getAttribute(a); if(v && v.indexOf("{{")>=0) e.setAttribute(a, tpl(v)); });
  });
}
var etat = { source:"secours", lues:0, plusRecente:"" };
function lireTable(t){
  var url = SB_URL + "/rest/v1/" + t + "?select=cle,valeur,date_effet&apikey=" + SB_KEY;
  return fetch(url, {cache:"no-store"}).then(function(r){ if(!r.ok) throw new Error(r.status); return r.json(); })
    .then(function(rows){ rows.forEach(function(r){ if(r.valeur !== null){ P[r.cle] = Number(r.valeur); D[r.cle] = r.date_effet || ""; etat.lues++; } }); return true; });
}
var pret = Promise.all(TABLES.map(function(t){ return lireTable(t).catch(function(){ return false; }); }))
  .then(function(ok){
    var n = ok.filter(Boolean).length;
    etat.source = n === TABLES.length ? "base" : (n ? "partiel" : "secours");
    Object.keys(D).forEach(function(k){ if(D[k] > etat.plusRecente && D[k] <= new Date().toISOString().slice(0,10)) etat.plusRecente = D[k]; });
    badge(); return P;
  });
(function(){
  var st = document.createElement("style");
  st.textContent = ".tmkp-badge{display:inline-block;font-size:10.5px;font-weight:700;letter-spacing:.4px;padding:2px 8px;border-radius:10px;margin-left:6px;vertical-align:middle}"+
    ".tmkp-ok{background:#E6F2EA;color:#1F6B3A;border:1px solid #B9DCC5}.tmkp-ko{background:#FBEFE2;color:#9A5B13;border:1px solid #EBCBA4}";
  (document.head||document.documentElement).appendChild(st);
})();
function badge(){
  document.querySelectorAll(".tmkp-badge").forEach(function(b){
    if(etat.source === "base"){ b.textContent = "Paramètres à jour (base TMK)"; b.className = "tmkp-badge tmkp-ok"; }
    else if(etat.source === "partiel"){ b.textContent = "Paramètres partiellement à jour"; b.className = "tmkp-badge tmkp-ko"; }
    else { b.textContent = "Valeurs de secours du " + SECOURS_DATE.split("-").reverse().join("/"); b.className = "tmkp-badge tmkp-ko"; }
  });
}
function f(cle, fmt){ return (FMT[fmt||"nb"])(P[cle], cle); }
window.TMKP = { P:P, D:D, pret:pret, tpl:tpl, appliquer:appliquer, appliquerDOM:appliquerDOM, f:f, fmt:FMT, etat:etat, badge:badge };
})();
