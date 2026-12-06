#!/usr/bin/env python3
"""
TMK Performances — Documents stagiaires du bloc « Assurance de personne »

Produit, pour chaque document à remettre, une version Word (.docx) et une
version PDF, en reportant les valeurs réglementaires lues dans la base
(tables parametres_* du projet Supabase). Quand un taux, un plafond ou un
montant change en base, il suffit de relancer ce script : les documents
sont refaits, sans retoucher les fichiers à la main.

    python3 generer_documents_stagiaires.py            # tous les documents
    python3 generer_documents_stagiaires.py --verifier # montre seulement ce qui change

Sources figées : _outils/sources_pdf/*.pdf (version validée des documents).
Sorties       : Conso_des_acquis/documents_a_remettre/ et Pratique_pro/documents_a_remettre/
Dépendances   : pip install pdf2docx python-docx ; LibreOffice (soffice) pour le PDF.
"""
import json, os, re, shutil, subprocess, sys, tempfile, urllib.request, logging, warnings
warnings.filterwarnings("ignore"); logging.disable(logging.CRITICAL)

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(RACINE, "_outils", "sources_pdf")
SB_URL = "https://ibkvyjlglwufxvzxnysa.supabase.co"
SB_KEY = "sb_publishable_xUfZHSOHf4TnBRRyzU_qJA_TcXIMSKX"
TABLES = ["parametres_prevoyance", "parametres_sante", "parametres_epargne", "parametres_parcours"]

MODULE = {  # document -> dossier du portail
    **{n: "Conso_des_acquis" for n in [
        "Cas1_Camille_stagiaire", "Cas1_Delcourt_stagiaire", "Cas1_Karine_stagiaire", "Cas1_Nadia_stagiaire",
        "Cas2_Delcourt_stagiaire", "Cas2_Fabien_stagiaire", "Cas2_Invalidite_stagiaire", "Cas2_Thierry_stagiaire",
        "Cas3_Delcourt_stagiaire", "Cas3_Gerard_stagiaire", "Cas3_Michel_stagiaire", "Cas3_Parent_age_stagiaire",
        "Fiche_note_au_dossier_Conso4", "Fiche_traduction_client", "Fiche_traduction_client_Conso2",
        "Fiche_traduction_client_Conso3"]},
}

# ---------------------------------------------------------------- paramètres
def lire_parametres():
    P = {}
    for t in TABLES:
        url = f"{SB_URL}/rest/v1/{t}?select=cle,valeur&apikey={SB_KEY}"
        with urllib.request.urlopen(url, timeout=30) as r:
            for row in json.load(r):
                if row["valeur"] is not None:
                    P[row["cle"]] = float(row["valeur"])
    return P

def r2(x): return round(x + 1e-9, 2)
def nb(v, d):
    s = f"{v:,.{d}f}".replace(",", " ").replace(".", ",")
    return s.replace(" ", " ")
def eur(v):  return (nb(v, 0) if abs(v - round(v)) < 0.005 else nb(v, 2)) + " €"
def eur2(v): return nb(v, 2) + " €"
def eur0(v): return nb(round(v), 0) + " €"
def pct(v):
    x = round(v * 100, 3)
    d = 0 if x == int(x) else (1 if round(x, 1) == x else 2)
    return nb(x, d) + " %"
def pct2(v): return nb(round(v * 100, 2), 2) + " %"
def ent(v):  return str(int(round(v)))

# ---------------------------------------------------------------- règles
# Chaque règle : (texte exact dans le document source, fonction P -> nouveau texte)
# Les règles d'un document s'appliquent dans l'ordre ; un texte remplacé n'est plus repris.
def regles(P):
    la, ldds = P["arbitrage_taux_livret_a"], P["arbitrage_taux_ldds"]
    pfu, ps_av, ps_gen = P["av_taux_pfu_ir"], P["epargne_ps_taux_assurance_vie"], P["epargne_ps_taux_general"]
    red, ab1, ab2 = P["av_taux_reduit"], P["av_abattement_annuel_seul"], P["av_abattement_annuel_couple"]
    pl_la, pl_ldds = P["livret_a_plafond"], P["ldds_plafond"]
    # PP2 · scénario E2 : 12 000 € un an, LDDS contre livret bancaire à 2,20 %
    net_opale = r2(12000 * 0.022 * (1 - (pfu + ps_gen)))
    # PP2 · rachat de 10 000 € sur 46 000 € dont 6 000 € de gains
    gains = r2(10000 * 6000 / 46000); imp = r2(gains * pfu); ps = r2(gains * ps_av)
    # PP1 · consultation chez un dermatologue de secteur 1, hors parcours
    br = P["sante_br_specialiste_s1"]
    am = r2(br * P["sante_taux_consultation_parcours"] - P["sante_majoration_tm_hors_parcours"] - P["sante_participation_forfaitaire"])
    tm = r2(br * (1 - P["sante_taux_consultation_parcours"]))
    reste = r2(br - am - tm)
    # PP1 · optique : monture + deux verres unifocaux, garantie Opale de 150 € au total
    am_opt = r2((P["sante_optique_br_monture"] + 2 * P["sante_optique_br_verre_simple_foyer"]) * P["sante_taux_optique_appareillage"])
    # PP1 · arrêt maladie, 2 200 € brut
    sjb = 2200 * 3 / P["ij_mal_diviseur"]
    ij = min(r2(sjb * P["ij_mal_taux"]), P["ij_mal_montant_max"])
    car = P["ij_mal_carence"]

    taux_ep = [("17,2 %", lambda: pct(ps_av)), ("18,6 %", lambda: pct(ps_gen)), ("12,8 %", lambda: pct(pfu)),
               ("31,4 %", lambda: pct(pfu + ps_gen)), ("7,5 %", lambda: pct(red))]
    return {
        "TMK_PP2_Fiches_conseiller": [
            ("22 950 € / 12 000 €", lambda: f"{eur(pl_la)} / {eur(pl_ldds)}"),
            ("LDDS : 12 000 €", lambda: f"LDDS : {eur(pl_ldds)}"),
            ("22 950 €", lambda: eur(pl_la)),
            ("1,70 %", lambda: pct2(la)),
            ("204,00 €", lambda: eur2(r2(12000 * ldds))),
            ("181,10 €", lambda: eur2(net_opale)),
            ("1,51 %", lambda: pct2(net_opale / 12000)),
            ("166,96 €", lambda: eur2(imp)), ("224,35 €", lambda: eur2(ps)),
            ("391,31 €", lambda: eur2(r2(imp + ps))), ("9 608,69 €", lambda: eur2(r2(10000 - imp - ps))),
            ("1 536 €", lambda: eur0(12000 * pfu)), ("555 €", lambda: eur0((12000 - ab1) * red)),
            ("2 064 €", lambda: eur0(12000 * ps_av)), ("17,90 €", lambda: eur2(r2((4838.71 - ab1) * red))),
            ("(12 000 − 4 600)", lambda: f"(12 000 − {nb(ab1, 0)})"), ("4 838,71 € − 4 600 €", lambda: f"4 838,71 € − {eur(ab1)}"),
            ("4 600 €", lambda: eur(ab1)), ("9 200 €", lambda: eur(ab2)),
        ] + taux_ep,
        "TMK_PP2_Fiches_client": [("1,70 %", lambda: pct2(la))],
        "TMK_PP3_Fiches_conseiller": [("22 950 €", lambda: eur(pl_la))],
        "TMK_PP4_Dossiers_conseiller": [("livret A : 22 950 €", lambda: f"livret A : {eur(pl_la)}"),
                                        ("livret A 22 950 €", lambda: f"livret A {eur(pl_la)}"),
                                        ("LDDS : 12 000 €", lambda: f"LDDS : {eur(pl_ldds)}")],
        "TMK_PP4_Dossiers_client": [("Mon livret A, 22 950 €", lambda: f"Mon livret A, {eur(pl_la)}")],
        "TMK_PP1_Fiches_conseiller": [
            ("ROW:Consultation dermatologue", lambda: eur2(br)), ("ROW:Base de remboursement", lambda: eur2(br)),
            ("ROW:Versé par l'Assurance maladie", lambda: eur2(am)), ("ROW:Versé par Opale", lambda: eur2(tm)),
            ("ROW:Reste à la charge du client", lambda: eur2(reste)),
            ("taux de 70 %", lambda: "taux de " + pct(P["sante_taux_consultation_parcours"])),
            ("10,60€", lambda: eur2(P["sante_majoration_tm_hors_parcours"])),
            ("participation forfaitaire de 2 €", lambda: "participation forfaitaire de " + eur(P["sante_participation_forfaitaire"])),
            ("60 % de bases très faibles", lambda: pct(P["sante_taux_optique_appareillage"]) + " de bases très faibles"),
            ("ROW:Remboursement Assurance maladie", lambda: eur2(am_opt)),
            ("ROW:Remboursement Opale", lambda: eur2(r2(150 - am_opt))),
            ("÷ 91,25", lambda: "÷ " + nb(P["ij_mal_diviseur"], 2)),
            ("ROW:Salaire journalier de base", lambda: eur2(r2(sjb))),
            ("Indemnité journalière : 50 %", lambda: "Indemnité journalière : " + pct(P["ij_mal_taux"])),
            ("36,16 €", lambda: eur2(ij)),
            ("3 jours — versement àpartir du 4e jour", lambda: f"{ent(car)} jours — versement à partir du {ent(car + 1)}e jour"),
            ("après 7 jours de carence", lambda: f"après {ent(P['mens_carence_maladie'])} jours de carence"),
            ("Pension de 2e catégorie : 50 %", lambda: "Pension de 2e catégorie : " + pct(P["inv_taux_cat2"])),
        ],
        "TMK_PP1_Fiches_client": [
            ("était à 31,50 €", lambda: "était à " + eur2(br)),
            ("il vous reste 12,60 €", lambda: "il vous reste " + eur2(reste)),
        ],
        "TMK_PP4_Cartes_evenement": [
            ("après 3 jours de carence (50 %", lambda: f"après {ent(car)} jours de carence ({pct(P['ij_mal_taux'])}"),
            ("plafonné à 42,97 €", lambda: "plafonné à " + eur2(P["ij_mal_montant_max"])),
            ("après 7 jours pour un an", lambda: f"après {ent(P['mens_carence_maladie'])} jours pour un an"),
            ("12,8 % d'impôt et 17,2 %", lambda: f"{pct(pfu)} d'impôt et {pct(ps_av)}"),
        ],
        "Fiche_traduction_client_Conso2": [
            ("17,2 % de PS", lambda: pct(ps_av) + " de PS"),
            ("9 200 €", lambda: eur(ab2)),
            ("150 000 €", lambda: eur(P["av_seuil_versements"])),
        ],
    }

# ---------------------------------------------------------------- docx
def tous_paragraphes(doc):
    def depuis(conteneur):
        for p in conteneur.paragraphs: yield p
        for t in conteneur.tables:
            for r in t.rows:
                for c in r.cells: yield from depuis(c)
    yield from depuis(doc)
    for s in doc.sections:
        for part in (s.header, s.footer):
            yield from depuis(part)

def remplacer_dans_paragraphe(p, ancien, nouveau):
    """Remplace un texte, même s'il est découpé en plusieurs morceaux de mise en forme."""
    n = 0
    while True:
        texte = "".join(r.text for r in p.runs)
        i = texte.find(ancien)
        if i < 0: return n
        pos, debut, fin = 0, None, None
        for k, r in enumerate(p.runs):
            a, b = pos, pos + len(r.text)
            if debut is None and a <= i < b: debut = (k, i - a)
            if a < i + len(ancien) <= b: fin = (k, i + len(ancien) - a); break
            pos = b
        (k1, o1), (k2, o2) = debut, fin
        runs = p.runs
        if k1 == k2:
            runs[k1].text = runs[k1].text[:o1] + nouveau + runs[k1].text[o2:]
        else:
            runs[k1].text = runs[k1].text[:o1] + nouveau
            for k in range(k1 + 1, k2): runs[k].text = ""
            runs[k2].text = runs[k2].text[o2:]
        n += 1

def appliquer(doc, liste):
    journal = []
    marques = {}
    for j, (ancien, f) in enumerate(liste):
        val = f()
        if ancien.startswith("ROW:"):
            lib = ancien[4:]
            for t in doc.tables:
                for r in t.rows:
                    if r.cells and r.cells[0].text.strip().startswith(lib):
                        cel = r.cells[-1]
                        avant = cel.text.strip()
                        if avant != val:
                            for p in cel.paragraphs[1:]: p.text = ""
                            p0 = cel.paragraphs[0]
                            if p0.runs:
                                p0.runs[0].text = val
                                for rr in p0.runs[1:]: rr.text = ""
                            else: p0.text = val
                        journal.append((lib, avant, val))
            continue
        marque = f"⟦{j}⟧"; marques[marque] = val
        trouve = 0
        for p in tous_paragraphes(doc):
            trouve += remplacer_dans_paragraphe(p, ancien, marque)
        if trouve: journal.append((ancien, ancien, val))
        else: journal.append((ancien, "INTROUVABLE", val))
    for p in tous_paragraphes(doc):
        for m, v in marques.items(): remplacer_dans_paragraphe(p, m, v)
    return journal

PIED = "TMK Performances - N° Siret : 49841924100027 - Code NAF : 8559A"

def nettoyer(doc):
    """Remet en forme ce que pdf2docx a figé pour reproduire le PDF.
    - Le pied de page (paragraphe ou tableau poussé en bas de page par un grand
      espacement) sort du corps et va dans le vrai pied de page Word, centré.
    - Les grands espacements, qui tenaient la place des lignes d'écriture du PDF,
      deviennent des cadres de réponse où le stagiaire écrit dans Word.
    - Hauteurs de ligne et de tableau rendues extensibles : rien n'est rogné."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt, RGBColor
    body = doc.element.body
    texte = lambda el: "".join(t.text or "" for t in el.iter(qn("w:t")))
    def avant(el):
        sp = el.find(".//" + qn("w:spacing"))
        return int(sp.get(qn("w:before")) or 0) if sp is not None and sp.get(qn("w:before")) else 0
    def cadre(hauteur):
        tbl = OxmlElement("w:tbl")
        tp = OxmlElement("w:tblPr")
        w = OxmlElement("w:tblW"); w.set(qn("w:w"), "5000"); w.set(qn("w:type"), "pct"); tp.append(w)
        b = OxmlElement("w:tblBorders")
        for cote in ("top", "left", "bottom", "right"):
            e = OxmlElement("w:" + cote); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); e.set(qn("w:color"), "C77BAA"); b.append(e)
        tp.append(b); tbl.append(tp)
        g = OxmlElement("w:tblGrid"); gc = OxmlElement("w:gridCol"); gc.set(qn("w:w"), "9600"); g.append(gc); tbl.append(g)
        tr = OxmlElement("w:tr"); trp = OxmlElement("w:trPr"); trp.append(OxmlElement("w:cantSplit")); h = OxmlElement("w:trHeight")
        h.set(qn("w:val"), str(hauteur)); h.set(qn("w:hRule"), "atLeast"); trp.append(h); tr.append(trp)
        tc = OxmlElement("w:tc"); tcp = OxmlElement("w:tcPr"); sh = OxmlElement("w:shd")
        sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), "FCFAFB"); tcp.append(sh); tc.append(tcp)
        p = OxmlElement("w:p"); r = OxmlElement("w:r"); rp = OxmlElement("w:rPr")
        c = OxmlElement("w:color"); c.set(qn("w:val"), "8A7A85"); rp.append(c)
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "17"); rp.append(sz); i_ = OxmlElement("w:i"); rp.append(i_)
        r.append(rp); t = OxmlElement("w:t"); t.text = "Votre réponse :"; r.append(t); p.append(r); tc.append(p); tr.append(tc); tbl.append(tr)
        return tbl
    elements = list(body)
    question_ouverte = False
    for el in elements:
        tag = el.tag.split("}")[1]
        if tag not in ("p", "tbl"): continue
        t = texte(el).strip()
        est_pied = t.startswith("TMK Performances - N° Siret")
        est_question = t.upper().startswith("QUESTION ")
        b = avant(el)
        if question_ouverte and (est_question or est_pied or b > 1500):
            el.addprevious(cadre(max(1400, min(b if b > 1500 else 2600, 6400) - 500)))
            question_ouverte = False
        if est_question:
            question_ouverte = True
            # la question reste collée à sa consigne et à son cadre de réponse
            suiv = el
            for _ in range(2):
                if suiv is None or suiv.tag.split("}")[1] != "p": break
                ppr = suiv.find(qn("w:pPr"))
                if ppr is None: ppr = OxmlElement("w:pPr"); suiv.insert(0, ppr)
                if ppr.find(qn("w:keepNext")) is None: ppr.insert(0, OxmlElement("w:keepNext"))
                suiv = suiv.getnext()
        if est_pied:
            body.remove(el); continue
        if b > 600:
            sp = el.find(".//" + qn("w:spacing")); sp.set(qn("w:before"), "200")
    for el in body.iter(qn("w:trHeight")):
        el.set(qn("w:hRule"), "atLeast")
    # pdf2docx écrit des colonnes de largeur égale dans la grille du tableau alors que
    # chaque cellule porte sa vraie largeur : on reconstruit la grille à partir des cellules.
    for tbl in body.iter(qn("w:tbl")):
        grille = tbl.find(qn("w:tblGrid"))
        if grille is None: continue
        meilleur = None
        for tr in tbl.findall(qn("w:tr")):
            larg = []
            for tc in tr.findall(qn("w:tc")):
                w = tc.find(qn("w:tcPr") + "/" + qn("w:tcW"))
                span = tc.find(qn("w:tcPr") + "/" + qn("w:gridSpan"))
                if w is None or (span is not None and int(span.get(qn("w:val"))) > 1): larg = None; break
                larg.append(w.get(qn("w:w")))
            if larg and (meilleur is None or len(larg) > len(meilleur)): meilleur = larg
        cols = grille.findall(qn("w:gridCol"))
        if meilleur and len(meilleur) == len(cols):
            for c, w in zip(cols, meilleur): c.set(qn("w:w"), w)
    for s in doc.sections:
        s.footer.is_linked_to_previous = False
        fp = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        fp.text = ""
        run = fp.add_run(PIED); run.font.size = Pt(7.5); run.font.color.rgb = RGBColor(0x8A, 0x7A, 0x85)
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ---------------------------------------------------------------- programme
def main():
    verifier = "--verifier" in sys.argv
    from pdf2docx import Converter
    import docx
    P = lire_parametres()
    R = regles(P)
    tmp = tempfile.mkdtemp()
    bilan = []
    for nom_pdf in sorted(os.listdir(SOURCES)):
        if not nom_pdf.endswith(".pdf"): continue
        nom = nom_pdf[:-4]
        module = MODULE.get(nom, "Pratique_pro")
        sortie = os.path.join(RACINE, module, "documents_a_remettre")
        brut = os.path.join(tmp, nom + ".docx")
        c = Converter(os.path.join(SOURCES, nom_pdf)); c.convert(brut); c.close()
        doc = docx.Document(brut)
        nettoyer(doc)
        journal = appliquer(doc, R.get(nom, []))
        manquants = [j for j in journal if j[1] == "INTROUVABLE"]
        bilan.append((nom, len(journal), manquants))
        if verifier:
            for a, b, v in journal: print(f"  {nom}: {a!r} -> {v!r}" + ("   [INTROUVABLE]" if b == "INTROUVABLE" else ""))
            continue
        os.makedirs(sortie, exist_ok=True)
        cible = os.path.join(sortie, nom + ".docx")
        doc.save(cible)
        pdf_cible = os.path.join(sortie, nom + ".pdf")
        if R.get(nom):   # document qui porte des valeurs réglementaires : PDF refait à partir du Word
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, cible],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            shutil.copy(os.path.join(tmp, nom + ".pdf"), pdf_cible)
        else:            # aucune valeur réglementaire : on garde le PDF d'origine, plus net
            shutil.copy(os.path.join(SOURCES, nom_pdf), pdf_cible)
    print("Documents traités :", len(bilan))
    for nom, n, manquants in bilan:
        if n or manquants:
            print(f"  {nom} : {n} valeur(s) reportée(s)" + (f" — INTROUVABLES : {[m[0] for m in manquants]}" if manquants else ""))
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
