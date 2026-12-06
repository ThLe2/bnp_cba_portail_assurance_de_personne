/* ==========================================================================
   TMK Performances — Moteur de calcul de l'arrêt de travail
   Utilisé par les calculateurs des Conso des acquis. Toutes les valeurs
   réglementaires viennent de l'objet P (paramètres de la base, voir
   tmk_parametres.js). Le calcul se fait jour par jour, puis regroupe les
   jours qui ont les mêmes montants.

   Règles appliquées
   - Maladie : IJ = taux × (salaire × 3 ÷ diviseur), plafonnée au maximum
     journalier (1,4 SMIC), à partir du lendemain de la carence.
   - AT/MP et accident de trajet : salaire journalier de référence =
     salaire ÷ diviseur, plafonné ; 60 % jusqu'au 28e jour, 80 % ensuite,
     jamais plus que le gain journalier net ; pas de carence Sécurité sociale.
     Deux plafonds selon la date de l'accident (réforme au 01/11/2026).
   - Maintien de salaire (loi de mensualisation) : ancienneté minimale,
     deux périodes (90 % puis 66,66 %), allongées de 10 jours par période
     entière de 5 ans d'ancienneté au-delà de la première année, dans la
     limite de 90 jours ; carence de 7 jours sauf AT/MP (accident de trajet :
     carence maintenue).
   - Prévoyance collective facultative : à partir du jour de relais, total
     porté au niveau garanti, sous déduction des IJ et du maintien.
   ========================================================================== */
(function(){
"use strict";
function r2(x){ return Math.round(x * 100) / 100; }

function calculer(P, e){
  var sal = +e.sal || 0, jours = Math.max(0, Math.round(+e.jours || 0)), anc = +e.anc || 0;
  var nature = e.nature || "mal";
  var pro = nature === "atmp" || nature === "trajet";
  var reforme = e.reforme !== false;
  var R = { nature: nature, pro: pro, reforme: reforme, sal: sal, jours: jours, anc: anc, plafonnee: false };

  /* ---------- Sécurité sociale ---------- */
  if(pro){
    var plafSJR = reforme ? P.at_sjr_plafond_reforme : P.at_sjr_plafond;
    var max1 = reforme ? P.at_ij_max_1_28_reforme : P.at_ij_max_1_28;
    var max2 = reforme ? P.at_ij_max_29_reforme : P.at_ij_max_29;
    R.sjrBrut = r2(sal / P.at_diviseur_sjr);
    R.sjr = plafSJR > 0 ? Math.min(R.sjrBrut, plafSJR) : R.sjrBrut;
    R.sjrPlafonne = R.sjr < R.sjrBrut;
    R.gainNet = r2(R.sjr * P.at_coef_gain_net);
    R.ij1 = r2(R.sjr * P.at_taux1); R.ij2 = r2(R.sjr * P.at_taux2);
    if(max1 > 0 && R.ij1 > max1){ R.ij1 = max1; R.plafonnee = true; }
    if(max2 > 0 && R.ij2 > max2){ R.ij2 = max2; R.plafonnee = true; }
    R.ij2NetLimite = R.ij2 > R.gainNet; if(R.ij2NetLimite) R.ij2 = R.gainNet;
    R.ij1NetLimite = R.ij1 > R.gainNet; if(R.ij1NetLimite) R.ij1 = R.gainNet;
    R.carenceSecu = P.at_carence; R.bascule = P.at_jours_periode1;
    R.plafSJR = plafSJR;
  } else {
    R.sjb = r2(sal * 3 / P.ij_mal_diviseur);
    R.ijBrute = r2(R.sjb * P.ij_mal_taux);
    R.ij1 = R.ijBrute;
    if(P.ij_mal_montant_max > 0 && R.ij1 > P.ij_mal_montant_max){ R.ij1 = P.ij_mal_montant_max; R.plafonnee = true; }
    R.ij2 = R.ij1; R.carenceSecu = P.ij_mal_carence; R.bascule = Infinity;
  }

  /* ---------- Maintien de salaire ---------- */
  R.eligible = anc >= P.mens_anciennete_min;
  var paliers = R.eligible ? Math.floor((anc - P.mens_anciennete_min) / P.mens_annees_par_palier) : 0;
  R.p1 = Math.min(P.mens_duree_max_periode, P.mens_duree_periode1 + paliers * P.mens_bonus_jours_par_palier);
  R.p2 = Math.min(P.mens_duree_max_periode, P.mens_duree_periode2 + paliers * P.mens_bonus_jours_par_palier);
  R.carenceEmp = nature === "atmp" ? P.mens_carence_atmp : P.mens_carence_maladie;
  R.salJour = r2(sal / 30);
  R.g1 = r2(R.salJour * P.mens_taux1); R.g2 = r2(R.salJour * P.mens_taux2);
  R.finMaintien = R.eligible ? R.carenceEmp + R.p1 + R.p2 : 0;

  /* ---------- Prévoyance ---------- */
  var relais = Math.round(+e.relais || 0), prevTaux = +e.prevTaux || 0;
  R.relais = relais; R.prevTaux = prevTaux; R.cible = r2(R.salJour * prevTaux);

  /* ---------- Jour par jour ---------- */
  var segs = [], tot = { secu:0, emp:0, prev:0 };
  for(var d = 1; d <= jours; d++){
    var ij = d > R.carenceSecu ? (d <= R.bascule ? R.ij1 : R.ij2) : 0;
    var emp = 0, per = 0, k = d - R.carenceEmp;
    if(R.eligible && k >= 1){
      if(k <= R.p1){ emp = Math.max(0, r2(R.g1 - ij)); per = 1; }
      else if(k <= R.p1 + R.p2){ emp = Math.max(0, r2(R.g2 - ij)); per = 2; }
    }
    var prev = (relais > 0 && prevTaux > 0 && d >= relais) ? Math.max(0, r2(R.cible - ij - emp)) : 0;
    tot.secu += ij; tot.emp += emp; tot.prev += prev;
    var last = segs[segs.length - 1];
    if(last && last.ij === ij && last.emp === emp && last.prev === prev && last.per === per) last.fin = d;
    else segs.push({ debut:d, fin:d, ij:ij, emp:emp, prev:prev, per:per });
  }
  segs.forEach(function(s){ s.n = s.fin - s.debut + 1; });
  R.segs = segs;
  R.secu = r2(tot.secu); R.emp = r2(tot.emp); R.prev = r2(tot.prev);
  R.jSecu = Math.max(0, jours - R.carenceSecu);
  R.total = r2(R.secu + R.emp + R.prev);
  R.habituel = r2(sal * jours / 30);
  R.perte = r2(R.habituel - R.total);
  R.tauxPerte = R.habituel > 0 ? Math.round(R.perte / R.habituel * 1000) / 10 : 0;
  return R;
}

function lignes(R, P, eur, pct){
  var nb = function(x){ return String(x).replace(".", ","); };
  var plage = function(s){ return s.n === 1 ? "Jour " + s.debut : "Jours " + s.debut + " à " + s.fin; };
  var rows = [["--", "Ce que verse la Sécurité sociale"]];
  if(R.pro){
    rows.push(["Salaire journalier de référence : " + eur(R.sal) + " ÷ " + nb(P.at_diviseur_sjr), eur(R.sjrBrut)]);
    if(R.sjrPlafonne) rows.push(["Plafonné à " + eur(R.plafSJR) + " (" + (R.reforme ? "accident survenu depuis le 01/11/2026" : "accident survenu avant le 01/11/2026") + ")", eur(R.sjr)]);
    rows.push(["Du 1er au " + R.bascule + "e jour : " + pct(P.at_taux1), eur(R.ij1) + " / jour"]);
    rows.push(["À partir du " + (R.bascule + 1) + "e jour : " + pct(P.at_taux2) + (R.ij2NetLimite ? " (limité au gain journalier net)" : ""), eur(R.ij2) + " / jour"]);
    rows.push(["Jours indemnisés (pas de carence)", R.jSecu + " jours"]);
  } else {
    rows.push(["Salaire journalier de base : " + eur(R.sal) + " × 3 ÷ " + nb(P.ij_mal_diviseur), eur(R.sjb)]);
    rows.push(["Indemnité journalière : " + eur(R.sjb) + " × " + pct(P.ij_mal_taux) + (R.plafonnee ? " = " + eur(R.ijBrute) + ", ramenée au maximum" : ""), eur(R.ij1)]);
    rows.push(["Jours indemnisés : " + R.jours + " − " + R.carenceSecu + " de carence", R.jSecu + " jours"]);
  }
  rows.push(["Total Sécurité sociale", eur(R.secu), true]);

  rows.push(["--", "Ce que verse l'employeur (maintien de salaire)"]);
  if(!R.eligible){
    rows.push(["Ancienneté de " + nb(R.anc) + " an(s) — minimum requis : " + P.mens_anciennete_min, "aucun complément"]);
  } else {
    rows.push(["Salaire journalier de référence : " + eur(R.sal) + " ÷ 30", eur(R.salJour)]);
    rows.push(["Carence employeur, puis deux périodes (ancienneté " + nb(R.anc) + " an(s))", R.carenceEmp + " j, puis " + R.p1 + " j + " + R.p2 + " j"]);
    R.segs.filter(function(s){ return s.per; }).forEach(function(s){
      var g = s.per === 1 ? R.g1 : R.g2, t = s.per === 1 ? P.mens_taux1 : P.mens_taux2;
      rows.push([plage(s) + " : " + pct(t) + " = " + eur(g) + " − IJ " + eur(s.ij) + " = " + eur(s.emp) + " × " + s.n, eur(r2(s.emp * s.n))]);
    });
  }
  rows.push(["Total employeur", eur(R.emp), true]);

  if(R.relais > 0 && R.prevTaux > 0){
    rows.push(["--", "Ce que verse la prévoyance collective"]);
    var sp = R.segs.filter(function(s){ return s.debut >= R.relais || s.fin >= R.relais; });
    if(R.jours >= R.relais){
      rows.push(["Niveau garanti à partir du jour " + R.relais + " : " + eur(R.salJour) + " × " + pct(R.prevTaux), eur(R.cible)]);
      sp.forEach(function(s){ if(s.prev) rows.push([plage(s) + " : " + eur(s.prev) + " × " + s.n, eur(r2(s.prev * s.n))]); });
      rows.push(["Total prévoyance", eur(R.prev), true]);
    } else rows.push(["Arrêt plus court que le délai de relais (jour " + R.relais + ")", "rien"]);
  }
  rows.push(["--", "Le résultat"]);
  rows.push(["Total perçu sur " + R.jours + " jours", eur(R.total), true]);
  rows.push(["Salaire habituel sur la même période", eur(R.habituel)]);
  rows.push(["Perte de revenu", eur(R.perte) + "  (" + nb(R.tauxPerte) + " %)", true]);
  return rows;
}

function alertes(R){
  var h = "";
  if(R.plafonnee) h += '<div class="flag"><b>Indemnité plafonnée.</b> Le calcul brut dépassait le maximum journalier ; c\'est ce plafond qui est retenu.</div>';
  if(R.pro && R.sjrPlafonne) h += '<div class="flag"><b>Salaire de référence plafonné.</b> ' + (R.reforme ? "Pour un accident survenu depuis le 1er novembre 2026, le plafond a été fortement abaissé : c'est le point à vérifier en premier." : "Accident survenu avant le 1er novembre 2026 : ancien plafond.") + '</div>';
  if(R.nature === "trajet") h += '<div class="flag"><b>Accident de trajet.</b> Indemnisé comme un accident du travail par la Sécurité sociale, mais la carence employeur s\'applique.</div>';
  if(R.eligible && R.jours > R.finMaintien) h += '<div class="flag"><b>Fin du maintien de salaire au jour ' + R.finMaintien + '.</b> Au-delà, seules les indemnités journalières' + (R.relais > 0 && R.prevTaux > 0 ? ', puis la prévoyance à partir du jour ' + R.relais + ',' : '') + ' sont versées.</div>';
  if(!R.eligible) h += '<div class="flag ko"><b>Pas de maintien de salaire.</b> L\'ancienneté est insuffisante. Vérifier la convention collective : elle peut être plus favorable que la loi.</div>';
  return h;
}

/* Clés de la table parametres_prevoyance dont le moteur a besoin */
var CLES = ["ij_mal_taux","ij_mal_diviseur","ij_mal_carence","ij_mal_montant_max","at_taux1","at_taux2","at_diviseur_sjr",
  "at_carence","at_jours_periode1","at_coef_gain_net","at_sjr_plafond","at_ij_max_1_28","at_ij_max_29","at_sjr_plafond_reforme",
  "at_ij_max_1_28_reforme","at_ij_max_29_reforme","mens_taux1","mens_taux2","mens_carence_maladie","mens_carence_atmp",
  "mens_anciennete_min","mens_duree_periode1","mens_duree_periode2","mens_annees_par_palier","mens_bonus_jours_par_palier","mens_duree_max_periode"];

window.TMK_AT = { calculer: calculer, lignes: lignes, alertes: alertes, cles: CLES };
})();
