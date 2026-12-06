/* ─────────────────────────────────────────────────────────────────────────
   TMK Performances — page « Corrigés à jour »
   Compare les montants écrits dans les books formateur (relevés une fois)
   avec les montants recalculés à partir de la base de paramètres.

   Deux sortes de valeurs à jour :
   - celles des cas qui ont un corrigé en ligne : la page charge ce corrigé
     en arrière-plan et reprend SES calculs (mêmes formules, aucune copie) ;
   - les autres : petite formule écrite ici, sur les paramètres de la base.

   Utilisation dans la page :
     TMK_CAJ.lancer({ sources:{ nom:{url, mode:"calculs"|"tmkp"} }, docs:[...] })
   Chaque ligne : { ou, d, b, f, v:function(S){ return nombre } }
     b = valeur écrite dans le book ; f = format d'affichage ;
     S.P = paramètres de la base, S.<nom> = calculs du corrigé en ligne.
   ───────────────────────────────────────────────────────────────────────── */
(function(){
"use strict";
var NB = " ";
function nb(v, d){
  return Number(v).toLocaleString("fr-FR",{minimumFractionDigits:d,maximumFractionDigits:d})
    .replace(/[   ]/g, NB);
}
var F = {
  e:  function(v){ return (Math.abs(v - Math.round(v)) < 0.005 ? nb(v,0) : nb(v,2)) + NB + "€"; },
  e2: function(v){ return nb(v,2) + NB + "€"; },
  e0: function(v){ return nb(Math.round(v),0) + NB + "€"; },
  p0: function(v){ return nb(v*100,0) + NB + "%"; },
  p1: function(v){ return nb(v*100,1) + NB + "%"; },
  p2: function(v){ return nb(v*100,2) + NB + "%"; },
  j:  function(v){ return nb(v,0) + NB + (Math.abs(v) > 1 ? "jours" : "jour"); },
  o:  function(v){ return nb(v,0) + "e" + NB + "jour"; },
  m:  function(v){ return nb(v,0) + NB + "mois"; },
  a:  function(v){ return nb(v,0) + NB + "ans"; }
};
function r2(x){ return Math.round(x*100)/100; }
var SB_URL = "https://ibkvyjlglwufxvzxnysa.supabase.co";
var SB_KEY = "sb_publishable_xUfZHSOHf4TnBRRyzU_qJA_TcXIMSKX";

/* Valeurs « dans le document » enregistrées par l'administrateur après correction
   d'un book (table public.books_valeurs). Sans ligne en base, la valeur relevée
   dans le book et écrite dans la page fait foi. */
function lireValeursBooks(module){
  return fetch(SB_URL + "/rest/v1/books_valeurs?select=cle,valeur,maj_le,maj_par&module=eq." +
               encodeURIComponent(module) + "&apikey=" + SB_KEY)
    .then(function(r){ return r.ok ? r.json() : []; })
    .catch(function(){ return []; });
}

function esc(s){ return String(s).replace(/[&<>"]/g, function(c){
  return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); }

/* Charge un corrigé en ligne dans un cadre invisible et récupère ses calculs */
function chargerSource(src){
  return new Promise(function(resoudre){
    var f = document.createElement("iframe");
    f.setAttribute("aria-hidden", "true"); f.tabIndex = -1;
    f.style.cssText = "position:absolute;width:10px;height:10px;left:-9999px;top:0;border:0;visibility:hidden";
    var fini = false;
    function fin(r){ if(fini) return; fini = true; clearTimeout(t); resoudre(r); }
    var t = setTimeout(function(){ fin(null); }, 20000);
    f.onload = function(){
      var w = f.contentWindow;
      try{
        if(src.mode === "tmkp"){
          w.TMKP.pret.then(function(){
            setTimeout(function(){
              var r = Object.assign({}, w.TMKP.P);
              r.__base = w.TMKP.etat.source === "base";
              fin(r);
            }, 50);
          }, function(){ fin(null); });
        } else {
          Promise.resolve(w.chargerParametres()).then(function(){
            var r = w.calculs();
            var b = w.document.getElementById("src-badge");
            r.__base = !!(b && /live/.test(b.className));
            fin(r);
          }, function(){ fin(null); });
        }
      }catch(e){ fin(null); }
    };
    f.src = src.url;
    document.body.appendChild(f);
  });
}

function lancer(cfg){
  var noms = Object.keys(cfg.sources || {});
  var zone = document.getElementById("caj");
  var S = {};
  var lignes = [];
  /* première passe : tableau affiché tout de suite, valeurs en attente */
  cfg.docs.forEach(function(doc){
    doc.lignes.forEach(function(l){
      l.doc = doc; l.b0 = l.b;
      l.cle = cfg.module + "|" + doc.lien + "|" + l.ou + "|" + l.d;
      lignes.push(l);
    });
  });
  dessiner(cfg, lignes, null);
  var fini;
  TMK_CAJ.resultat = new Promise(function(res){ fini = res; });
  lireValeursBooks(cfg.module).then(function(rows){
    var parCle = {};
    rows.forEach(function(r){ parCle[r.cle] = r; });
    lignes.forEach(function(l){
      var r = parCle[l.cle];
      if(r && r.valeur !== null){ l.b = Number(r.valeur); l.majLe = r.maj_le; l.majPar = r.maj_par; }
    });
    return TMKP.pret;
  }).then(function(){
    TMKP.badge();
    S.P = TMKP.P;
    return Promise.all(noms.map(function(n){
      return chargerSource(cfg.sources[n]).then(function(r){ S[n] = r; });
    }));
  }).then(function(){
    lignes.forEach(function(l){
      try{ var v = l.v(S); l.val = (typeof v === "number" && isFinite(v)) ? v : null; }
      catch(e){ l.val = null; }
    });
    var secours = noms.filter(function(n){ return S[n] && !S[n].__base; })
                      .concat(TMKP.etat.source === "base" ? [] : ["P"]);
    dessiner(cfg, lignes, {secours: secours.length > 0});
    fini({
      module: cfg.module, titre: cfg.titre || document.title,
      secours: secours.length > 0,
      lignes: lignes.map(function(l){
        var f = F[l.f] || F.e;
        return { cle: l.cle, document: l.doc.titre, lien: l.doc.lien, ou: l.ou, donnee: l.d,
                 etat: etat(l), valeurDocument: l.b, valeurAJour: l.val,
                 texteDocument: f(l.b), texteAJour: l.val === null ? null : f(l.val),
                 majLe: l.majLe || null, majPar: l.majPar || null };
      })
    });
  });
}

function etat(l){
  if(l.val === undefined) return "attente";
  if(l.val === null) return "indispo";
  var f = F[l.f] || F.e;
  return f(l.val) === f(l.b) ? "ok" : "ecart";
}

function dessiner(cfg, lignes, info){
  var zone = document.getElementById("caj");
  var nEcart = 0, nOk = 0, nInd = 0;
  lignes.forEach(function(l){
    var e = etat(l);
    if(e === "ecart") nEcart++; else if(e === "ok") nOk++; else if(e === "indispo") nInd++;
  });
  var bilan = document.getElementById("bilan");
  if(!info){
    bilan.className = "bilan attente";
    bilan.innerHTML = "<b>Calcul en cours&hellip;</b> La page lit la base de param&egrave;tres et les corrig&eacute;s en ligne.";
  } else if(nEcart){
    bilan.className = "bilan ecart";
    bilan.innerHTML = "<b>" + nEcart + (nEcart > 1 ? " montants ont chang&eacute;" : " montant a chang&eacute;") +
      "</b> depuis la r&eacute;daction des documents. Annoncez la valeur &agrave; jour, pas celle du document." +
      "<span class='compte'>" + lignes.length + " montants v&eacute;rifi&eacute;s</span>";
  } else {
    bilan.className = "bilan ok";
    bilan.innerHTML = "<b>Aucun &eacute;cart.</b> Les montants des documents correspondent aux param&egrave;tres en vigueur." +
      "<span class='compte'>" + lignes.length + " montants v&eacute;rifi&eacute;s</span>";
  }
  if(info && nInd){
    bilan.innerHTML += "<div class='sous'>" + nInd + " valeur(s) n'ont pas pu &ecirc;tre recalcul&eacute;es : rechargez la page.</div>";
  }
  if(info && info.secours){
    bilan.innerHTML += "<div class='sous'>La base n'a pas r&eacute;pondu enti&egrave;rement : certaines valeurs &agrave; jour viennent de la copie de secours.</div>";
  }

  var seulEcarts = document.getElementById("seul-ecarts").checked;
  var html = "";
  cfg.docs.forEach(function(doc){
    var rows = "", ouPrec = null, nDoc = 0;
    doc.lignes.forEach(function(l){
      var e = etat(l);
      if(seulEcarts && e !== "ecart") return;
      nDoc++;
      var f = F[l.f] || F.e;
      var aj = e === "attente" ? "<span class='att'>&hellip;</span>" : (e === "indispo" ? "<span class='att'>indisponible</span>" : esc(f(l.val)));
      var st = {attente:"", indispo:"", ok:"<span class='st ok'>&#10003; identique</span>",
                ecart:"<span class='st ecart'>&#9888; &agrave; corriger</span>"}[e];
      var ou = l.ou === ouPrec ? "" : esc(l.ou); ouPrec = l.ou;
      rows += "<tr class='" + e + "'><td class='ou'>" + ou + "</td><td>" + esc(l.d) +
              "</td><td class='num'>" + esc(f(l.b)) + "</td><td class='num maj'>" + aj +
              "</td><td class='etat'>" + st + "</td></tr>";
    });
    if(!nDoc) return;
    html += "<section class='doc'><div class='doc-tete'><h2>" + esc(doc.titre) + "</h2>" +
      (doc.lien ? "<a class='ouvrir' data-lien href='" + doc.lien + "'>Ouvrir le document</a>" : "") +
      "</div>" + (doc.note ? "<p class='doc-note'>" + doc.note + "</p>" : "") +
      "<table><thead><tr><th>Endroit</th><th>Donn&eacute;e</th><th class='num'>Dans le document</th>" +
      "<th class='num'>&Agrave; jour</th><th></th></tr></thead><tbody>" + rows + "</tbody></table></section>";
  });
  if(!html) html = "<p class='vide'>Aucun &eacute;cart &agrave; afficher.</p>";
  zone.innerHTML = html;
  zone.querySelectorAll("[data-lien]").forEach(function(a){
    a.setAttribute("href", a.getAttribute("href") + location.search);
  });
  dessiner.dernier = [cfg, lignes, info];
}

document.addEventListener("change", function(e){
  if(e.target && e.target.id === "seul-ecarts" && dessiner.dernier) dessiner.apply(null, dessiner.dernier);
});

var TMK_CAJ = window.TMK_CAJ = { lancer: lancer, F: F, r2: r2, resultat: null };
})();
